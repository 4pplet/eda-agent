"""The skill's netlist reader: a port sized to its text ends off the grid, and the wire that meets it there is joined."""
import importlib.util
import pathlib

import pytest

pytest.importorskip("olefile")
PATH = pathlib.Path(__file__).resolve().parents[1] / "skills" / "altium-bridge" / "tools" / "schdoc_netlist.py"
spec = importlib.util.spec_from_file_location("schdoc_netlist", PATH)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)


def sheet(port_width):
    """U1 pin 1, wired from x = 100 to a port that starts at x = 0."""
    return [{"RECORD": "1", "CurrentPartId": "1"},
            {"RECORD": "34", "OwnerIndex": "0", "Name": "Designator", "Text": "U1"},
            {"RECORD": "2", "OwnerIndex": "0", "OwnerPartId": "1", "Designator": "1", "Name": "D", "PinConglomerate": "2",
             "PinLength": "20", "Location.X": "120", "Location.Y": "50"},
            {"RECORD": "27", "LocationCount": "2", "X1": "78", "X1_Frac": "57100", "Y1": "50", "X2": "100", "Y2": "50"},
            {"RECORD": "18", "Name": "DATA", "Location.X": "0", "Location.Y": "50", **port_width}]


@pytest.mark.parametrize("width, net", [({"Width": "78", "Width_Frac": "57100"}, "DATA"), ({"Width": "78"}, None)])
def test_the_fraction_of_a_port_width_counts(monkeypatch, width, net):
    monkeypatch.setattr(reader, "records", lambda path: sheet(width))
    assert reader.netlist(["a.SchDoc"]) == {("U1", "1"): net}
