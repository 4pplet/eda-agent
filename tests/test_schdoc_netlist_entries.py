"""The skill's netlist reader: sheet entries on every edge, hidden pins, and what it can't read."""
import importlib.util
import pathlib

import pytest

pytest.importorskip("olefile")
PATH = pathlib.Path(__file__).resolve().parents[1] / "skills" / "altium-bridge" / "tools" / "schdoc_netlist.py"
spec = importlib.util.spec_from_file_location("schdoc_netlist", PATH)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)


def part(at, ref, num, x, y, **more):
    """A one-pin part whose pin ends at (x, y); `at` is the index of its first record."""
    return [{"RECORD": "1", "CurrentPartId": "1"},
            {"RECORD": "34", "OwnerIndex": str(at), "Name": "Designator", "Text": ref},
            {"RECORD": "2", "OwnerIndex": str(at), "OwnerPartId": "1", "Designator": num, "Name": "D", "PinConglomerate": "0",
             "PinLength": "0", "Location.X": str(x), "Location.Y": str(y), **more}]


def wire(*points):
    out = {"RECORD": "27", "LocationCount": str(len(points))}
    for k, (x, y) in enumerate(points, 1):
        out |= {f"X{k}": str(x), f"Y{k}": str(y)}
    return out


# the symbol: left 100, right 300, top 500, bottom 400
SPOT = {("0", "3", None): (100, 470), ("1", "3", None): (300, 470), ("2", "3", None): (130, 500),
        ("3", "3", None): (130, 400), ("2", "3", "500000"): (135, 500), ("0", "3", "500000"): (100, 465)}


@pytest.mark.parametrize("side, distance, half", SPOT)
def test_an_entry_joins_the_wire_at_its_own_edge(monkeypatch, side, distance, half):
    x, y = SPOT[side, distance, half]
    entry = {"RECORD": "16", "OwnerIndex": "0", "Name": "CLK", "Side": side, "DistanceFromTop": distance}
    if half:
        entry["DistanceFromTop_Frac1"] = half
    top = [{"RECORD": "15", "Location.X": "100", "Location.Y": "500", "XSize": "200", "YSize": "100"},
           {"RECORD": "33", "OwnerIndex": "0", "Text": "child.SchDoc"}, entry] + part(3, "U1", "1", x, y)
    child = part(0, "U2", "1", 10, 10) + [{"RECORD": "18", "Name": "CLK", "Width": "50", "Location.X": "10", "Location.Y": "10"}]
    sheets = {"top.SchDoc": top, "child.SchDoc": child}
    monkeypatch.setattr(reader, "records", lambda path: sheets[path])
    _, ident = reader.netlist(list(sheets), roots=True)
    assert ident["U1", "1"] == ident["U2", "1"]


def test_a_hidden_pin_joins_the_net_of_its_name(monkeypatch):
    rows = part(0, "Y1", "2", 0, 0, Name="GND", PinConglomerate="4") + part(3, "R1", "1", 90, 90) + [
        {"RECORD": "17", "Text": "GND", "Location.X": "90", "Location.Y": "90"}]
    monkeypatch.setattr(reader, "records", lambda path: rows)
    assert reader.netlist(["a.SchDoc"]) == {("Y1", "2"): "GND", ("R1", "1"): "GND"}


def test_hidden_pins_of_one_name_on_two_wired_supplies_stay_apart(monkeypatch):
    rows = part(0, "U1", "5", 0, 0, Name="VCC", PinConglomerate="4") + part(3, "U2", "5", 0, 100, Name="VCC", PinConglomerate="4")
    rows += [wire((0, 0), (50, 0)), wire((0, 100), (50, 100)), {"RECORD": "17", "Text": "3V3", "Location.X": "50", "Location.Y": "0"},
             {"RECORD": "17", "Text": "5V", "Location.X": "50", "Location.Y": "100"}]
    monkeypatch.setattr(reader, "records", lambda path: rows)
    assert reader.netlist(["a.SchDoc"]) == {("U1", "5"): "3V3", ("U2", "5"): "5V"}


@pytest.mark.parametrize("row, extra, kind", [
    ({"RECORD": "26"}, b"", "bus"),
    ({"RECORD": "32", "Text": "Repeat(CH,1,4)"}, b"", "repeated sheet"),
    ({"RECORD": "13"}, b"|RECORD=215|XSize=80|", "signal harness")])
def test_what_it_cannot_read_is_said_and_fails_the_run(monkeypatch, capsys, row, extra, kind):
    class Ole:
        def __init__(self, path): pass
        def exists(self, name): return bool(extra)
        def openstream(self, name): return __import__("io").BytesIO(extra)
    monkeypatch.setattr(reader.olefile, "OleFileIO", Ole)
    monkeypatch.setattr(reader, "records", lambda path: [row])
    monkeypatch.setattr(reader.sys, "argv", ["x", "a.SchDoc"])
    assert reader.main() == 1
    assert kind in capsys.readouterr().err
