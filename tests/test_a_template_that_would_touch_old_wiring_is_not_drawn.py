# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 George Saliba <george.saliba@salitronic.com>
"""sch_draw_template read only the pins already on the sheet. A new wire
that ended on a wire, label or port left there joined the two nets, and the
reply still said ok."""

from __future__ import annotations

import asyncio

import pytest

from eda_agent.design.sch_template import place_symbol_pins

PASSIVE = [
    {"designator": "1", "name": "1", "x": -100, "y": 0, "orientation": 2, "length": 100},
    {"designator": "2", "name": "2", "x": 100, "y": 0, "orientation": 0, "length": 100},
]

# R1's pins end at (800, 1000) and (1200, 1000), R2's at (800, 600) and (1200, 600).
TEMPLATE = {
    "parts": [{"designator": "R1", "lib_reference": "RES", "library_path": "L.SchLib",
               "x": 1000, "y": 1000},
              {"designator": "R2", "lib_reference": "RES", "library_path": "L.SchLib",
               "x": 1000, "y": 600}],
    "wires": [{"net": "MID", "path": ["R1.1", "R2.1"]}],
    "ports": [{"net": "VCC", "at": "R1.2"}, {"net": "GND", "at": "R2.2"}],
}


class _Bridge:
    def __init__(self, on_sheet):
        self.on_sheet = on_sheet
        self.commands: list[str] = []
        self.rows: list[dict] = []

    async def send_command_async(self, command, params=None, **kw):
        params = params or {}
        self.commands.append(command)
        if command == "library.get_pin_list":
            return {"pins": PASSIVE}
        if command == "generic.query_objects":
            return {"objects": self.on_sheet.get(params["object_type"], [])}
        if command == "generic.get_sch_doc_pins":
            return {"pins": self.rows}
        if command == "generic.place_sch_components_from_library":
            for op in params["placements"].split("~~"):
                f = dict(kv.split("=", 1) for kv in op.split(";"))
                self.rows += [
                    {"refdes": p.designator, "pin_number": p.number, "pin_name": p.name,
                     "x_mils": p.root_x, "y_mils": p.root_y,
                     "orientation": p.orientation, "pin_length_mils": 100}
                    for p in place_symbol_pins(f["designator"], PASSIVE, int(f["x"]),
                                               int(f["y"]), int(f["rotation"]))]
            return {"placed": 2}
        return {"success": True}


@pytest.fixture
def draw(monkeypatch, tmp_path):
    from eda_agent.tools import sch_template as mod
    captured = {}

    class _Capture:
        def tool(self, *a, **k):
            def deco(fn):
                captured[fn.__name__] = fn
                return fn
            return deco

    mod.register_sch_template_tools(_Capture())

    def run(on_sheet):
        bridge = _Bridge(on_sheet)
        monkeypatch.setattr(mod, "get_bridge", lambda: bridge)
        out = asyncio.run(captured["sch_draw_template"](
            TEMPLATE, "S.SchDoc", png_path=str(tmp_path / "p.png")))
        return out, bridge.commands

    return run


def _wire(vertices):
    return {"eWire": [{"Vertices": vertices}]}


def _port(style, x, y, width):
    return {"ePort": [{"Name": "OLD", "Location.X": x, "Location.Y": y,
                       "Width": width, "Style": style}]}


@pytest.mark.parametrize("on_sheet", [
    _wire("400,800;800,800"),                    # ends on the new wire
    _wire("800,700;800,900"),                    # runs along it
    _wire("400,400;400,1000;800,1000"),          # its last piece ends on a pin
    _wire("1200,1500;1200,900"),                 # passes over a pin and its port
    {"eNetLabel": [{"Text": "OLD", "Location.X": 800, "Location.Y": 800}]},
    {"ePowerObject": [{"Text": "OLD", "Location.X": 1200, "Location.Y": 1000}]},
    _port(0, 300, 800, 500),                     # its right end
    _port(4, 800, 100, 500),                     # its top end
])
def test_old_wiring_that_would_be_joined_stops_the_draw(draw, on_sheet):
    out, commands = draw(on_sheet)
    assert out["ok"] is False and out["stage"] == "sheet", out
    assert "already on the sheet" in out["errors"][0]
    assert "generic.place_sch_components_from_library" not in commands


@pytest.mark.parametrize("on_sheet,counts", [
    (_wire("3000,3000;3000,4000"), {"wires": 1}),
    (_wire("400,800;1000,800"), {"wires": 1}),   # crosses, does not connect
    (_port(0, 200, 800, 500), {"ports": 1}),
])
def test_old_wiring_that_is_only_nearby_is_counted_not_refused(draw, on_sheet, counts):
    out, _ = draw(on_sheet)
    assert out["ok"] and out["stage"] == "done", out
    assert out["already_on_sheet"] == counts
    assert any(w["check"] == "existing_wiring" for w in out["warnings"])


def test_a_fresh_sheet_says_nothing_about_old_wiring(draw):
    out, _ = draw({})
    assert out["ok"] and "already_on_sheet" not in out
    assert not any(w["check"] == "existing_wiring" for w in out["warnings"])


def test_a_wire_that_cannot_be_read_is_not_taken_for_no_wire(draw):
    out, commands = draw(_wire(""))
    assert out["ok"] is False and "could not be read" in out["errors"][0]
    assert "generic.place_sch_components_from_library" not in commands


@pytest.mark.parametrize("kind", ["eJunction", "eCrossSheetConnector"])
def test_a_junction_or_an_off_sheet_connector_on_a_new_wire_stops_it(draw, kind):
    # (800, 800) is the middle of the new MID wire.
    out, commands = draw({kind: [{"Location.X": 800, "Location.Y": 800}]})
    assert out["ok"] is False and "MID" in out["errors"][0]
    assert "generic.place_wires" not in commands


def test_the_sheet_in_front_is_read_and_a_shared_name_is_said(draw, monkeypatch):
    seen = []
    send = _Bridge.send_command_async

    async def watch(self, command, params=None, **kw):
        if command == "generic.query_objects":
            seen.append(params["scope"])
        return await send(self, command, params, **kw)

    monkeypatch.setattr(_Bridge, "send_command_async", watch)
    out, _ = draw({"eNetLabel": [{"Text": "VCC", "Location.X": 5000, "Location.Y": 5000}]})
    assert out["ok"] is True and set(seen) == {"active_doc"}
    assert any("Joined with it by name: VCC" in str(w.get("detail")) for w in out["warnings"])
