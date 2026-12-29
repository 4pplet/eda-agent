"""Read the netlist out of saved Altium .SchDoc files, without Altium.

    py -3 -I schdoc_netlist.py SHEET.SchDoc [...]                 list the nets
    py -3 -I schdoc_netlist.py SHEET.SchDoc [...] --net OUT.net   write a Protel netlist, as Altium exports it
    py -3 -I schdoc_netlist.py SHEET.SchDoc --diff WANT.json [--prove]

Give all sheets of a project at once: a hierarchy is joined through its sheet entries only when both ends are read.
Needs `olefile`. Reads files; writes only the file named after --net. Exit 1 on a difference, and on a sheet with something
it cannot read (bus, signal harness, repeated sheet).

It reads the SAVED file, so it cannot be fooled by an old compile, and it does not see unsaved edits.

Rules (Altium's, "Creating Circuit Connectivity"):
- wire corners, pin ends, net labels, power ports, port ends and junctions connect where they coincide;
- a point on a wire connects to it; two wires that merely cross do not;
- a net label, a port and a power port of one name are three nets unless a wire joins them;
- power ports are global. With any sheet symbol present, labels and ports are local to their sheet and join through the
  sheet entries; without one, each kind joins its own name across sheets;
- a hidden pin joins the net it names, or the net of its own name if no wire touches it.

--diff takes {"parts": [{"ref": "U1", "pins": [["1", "NAME", "NET" or null], ...]}, ...]} and compares twice: the name on
every pin, then which pins are really joined. Two separate nets that share a name pass the first and fail the second.
--prove splits one pin off in memory: the run must then report a difference.

Not read: buses, harnesses, device sheets, repeated channels, and "Allow Ports to Name Nets" style options. A design that
uses them needs this checked against a board or an Altium export first.

Checked 2026-12-22 on nine finished sheets of one project: 1157 pins, 0 differences, and a planted fault found on each.
Checked 2026-12-29 on five sheets of another, with ports sized to their text: 525 pins, the same groups as Altium's own netlist.
Before that day the end of such a port was read up to one unit short, and its wire came out as not connected.
Compared the same day with the boards of 22 projects, by which pins are joined: 11 agree to the last pin; the rest differ
where sheet and board really do, or use harnesses. It found three faults, fixed that day: sheet entries on the top or bottom
edge were read as if on the left (joining nets that are not joined), half steps along an edge were dropped, and hidden pins
were left open.
"""
import json
import pathlib
import re
import sys
from collections import defaultdict

import olefile

DIRS = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


def records(path):
    raw = olefile.OleFileIO(path).openstream("FileHeader").read()
    out, i = [], 0
    while i + 4 <= len(raw):
        n = int.from_bytes(raw[i:i + 3], "little")
        out.append(dict(re.findall(r"\|([A-Za-z_%0-9.]+)=([^|\x00]*)",
                                   raw[i + 4:i + 4 + n].decode("latin1"))))
        i += 4 + n
    return out[1:]  # record 0 is the file header; OwnerIndex counts from here


def coord(r, axis, key="Location."):
    whole = int(r.get(f"{key}{axis}", 0) or 0)
    frac = int(r.get(f"{key}{axis}_Frac", 0) or 0)
    return round(whole + frac / 100000, 3)


class DSU:
    def __init__(self):
        self.p = {}

    def find(self, a):
        self.p.setdefault(a, a)
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        self.p[self.find(a)] = self.find(b)


def on_segment(pt, a, b):
    (x, y), (x1, y1), (x2, y2) = pt, a, b
    if (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1) != 0:
        return False
    return min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2)


def sheet_objects(path, tag):
    recs = records(path)
    comps = {i: r for i, r in enumerate(recs) if r.get("RECORD") == "1"}
    des = {int(r["OwnerIndex"]): r.get("Text", "?") for r in recs
           if r.get("RECORD") == "34" and r.get("Name") == "Designator"}
    pins, wires, points, names, power, entries, hidden = [], [], [], [], [], [], []
    files = {int(r["OwnerIndex"]): r.get("Text", "") for r in recs if r.get("RECORD") == "33"}
    symbols = {i: r for i, r in enumerate(recs) if r.get("RECORD") == "15"}
    for r in recs:
        t = r.get("RECORD")
        if t == "2":
            owner = int(r["OwnerIndex"])
            c = comps.get(owner)
            if c is None or r.get("OwnerPartId", "1") != c.get("CurrentPartId", "1"):
                continue  # pin of another part of a multi-part symbol
            if r.get("OwnerPartDisplayMode", "0") != c.get("DisplayMode", "0"):
                continue
            conglom = int(r.get("PinConglomerate", 0))
            dx, dy = DIRS[conglom & 3]
            length = int(r.get("PinLength", 0)) + int(r.get("PinLength_Frac", 0) or 0) / 100000
            x, y = coord(r, "X"), coord(r, "Y")
            end = (round(x + dx * length, 3), round(y + dy * length, 3))
            ref = des.get(owner, f"?{owner}")
            pins.append((ref, r.get("Designator", "?"), r.get("Name", ""), end))
            if conglom & 4:  # hidden: joined by name, which nothing on the sheet shows (see netlist)
                hidden.append((r.get("HiddenNetName", ""), r.get("Name", ""), end))
        elif t == "27":
            n = int(r.get("LocationCount", 0))
            pts = [(coord(r, "", f"X{k}"), coord(r, "", f"Y{k}")) for k in range(1, n + 1)]
            wires.append(pts)
        elif t == "25":  # net label
            names.append(("N", r.get("Text", ""), (coord(r, "X"), coord(r, "Y"))))
        elif t == "17":  # power port: always global
            power.append((r.get("Text", ""), (coord(r, "X"), coord(r, "Y"))))
        elif t == "18":  # port: both ends
            x, y, w = coord(r, "X"), coord(r, "Y"), coord(r, "Width", "")  # a port sized to its text is off the grid
            vertical = r.get("Style", "0") in ("4", "5", "6", "7")
            other = (x, round(y + w, 3)) if vertical else (round(x + w, 3), y)
            names.append(("PORT", r.get("Name", ""), (x, y)))
            names.append(("PORT", r.get("Name", ""), other))
        elif t == "16":  # sheet entry on a sheet symbol (hierarchical designs)
            sym = symbols.get(int(r["OwnerIndex"]))
            if sym:
                # Side 0 left, 1 right, 2 top, 3 bottom; the distance is in tens of units from the left or the top corner
                x0, y0 = coord(sym, "X"), coord(sym, "Y")
                d = 10 * int(r.get("DistanceFromTop", 0) or 0) + int(r.get("DistanceFromTop_Frac1", 0) or 0) / 100000
                xs, ys = coord(sym, "XSize", ""), coord(sym, "YSize", "")
                at = {"0": (x0, y0 - d), "1": (x0 + xs, y0 - d), "2": (x0 + d, y0), "3": (x0 + d, y0 - ys)}
                x, y = at[r.get("Side", "0")]
                entries.append((files.get(int(r["OwnerIndex"]), ""), r.get("Name", ""), (round(x, 3), round(y, 3))))
        elif t == "29":
            points.append((coord(r, "X"), coord(r, "Y")))
    # A hidden pin joins the net it names, or the net of its own name. Drawn onto a wire it is an ordinary pin: two pins VCC
    # on two supplies would join the supplies.
    for net, name, end in hidden:
        if net or not any(on_segment(end, a, b) for pts in wires for a, b in zip(pts, pts[1:])):
            power.append((net or name, end))
    return pins, wires, points, names, power, entries


def unread(paths):
    """What the sheets hold that carries nets and is not read here: with any of it, no answer below is the whole netlist."""
    found = []
    for path in paths:
        ole = olefile.OleFileIO(path)
        extra = ole.openstream("Additional").read() if ole.exists("Additional") else b""
        kinds = [r.get("RECORD") for r in records(path)]
        what = {"signal harness": re.search(rb"\|RECORD=21[5-8]\|", extra) or {"215", "216", "217", "218"} & set(kinds),
                "bus": "26" in kinds,
                "repeated sheet": any(r.get("RECORD") == "32" and r.get("Text", "").upper().startswith("REPEAT(")
                                      for r in records(path))}
        found += [f"{pathlib.Path(path).name}: {k}" for k, v in what.items() if v]
    return found


def netlist(paths, roots=False):
    """(ref, pin) -> net name; with roots=True also (ref, pin) -> connected-net identity (two nets can share
    a name, e.g. one per sheet when a sheet entry is missing)."""
    dsu = DSU()
    allpins, labels = [], defaultdict(set)
    objs = {p: sheet_objects(p, p) for p in paths}
    hier = any(o[5] for o in objs.values())  # any sheet symbol -> hierarchical
    by_file = {pathlib.Path(p).name.lower(): p for p in paths}
    for path in paths:
        tag = path
        pins, wires, junctions, names, power, entries = objs[path]
        segs = []
        for wi, pts in enumerate(wires):
            node = ("W", tag, wi)
            for a, b in zip(pts, pts[1:]):
                segs.append((a, b, node))
            for p in pts:
                dsu.union(("P", tag, p), node)
        # every special point: joins whatever wire passes through it
        specials = [p for *_, p in pins] + [p for *_, p in names] + [p for _, p in power]
        specials += [p for *_, p in entries] + junctions
        specials += [p for pts in wires for p in (pts[0], pts[-1])]
        for p in specials:
            for a, b, node in segs:
                if on_segment(p, a, b):
                    dsu.union(("P", tag, p), node)
        for ref, num, name, end in pins:
            key = ("PIN", ref, num)
            dsu.union(key, ("P", tag, end))
            allpins.append((ref, num, name, key))
        for kind, text, p in names:
            # Altium: identifiers of different types never join by name (a net label GND does not join a power
            # port GND, nor a port of the same name; a wire must). Hierarchical: labels and ports local to the
            # sheet (ports reach the parent through sheet entries); flat / global: each type joins its own kind
            # across sheets (creating-circuit-connectivity, Net Label notes and Port row).
            key = ("N", tag, kind, text) if hier else ("N", kind, text)
            dsu.union(key, ("P", tag, p))
            labels[text].add(key)
        for text, p in power:
            dsu.union(("PWR", text), ("P", tag, p))
            labels[text].add(("PWR", text))
        for fname, text, p in entries:
            child = by_file.get(fname.lower())
            if child:
                dsu.union(("N", child, "PORT", text), ("P", tag, p))
    groups = defaultdict(list)
    for ref, num, name, key in allpins:
        groups[dsu.find(key)].append((ref, num, name))
    netname = {}
    for text, keys in labels.items():
        for k in keys:
            netname.setdefault(dsu.find(k), set()).add(text)
    nets, ident = {}, {}
    for root, members in groups.items():
        names = sorted(netname.get(root, []))
        if names:
            label = "/".join(names)
        elif len(members) == 1:
            label = None  # unconnected pin
        else:
            r0 = sorted(members)[0]
            label = f"Net{r0[0]}_{r0[1]}"
        for ref, num, _ in members:
            nets[(ref, num)] = label
            ident[(ref, num)] = root
    return (nets, ident) if roots else nets


def partition(m):
    g = defaultdict(set)
    for k, v in m.items():
        if v is not None:
            g[v].add(k)
    return {frozenset(s) for s in g.values() if len(s) > 1}


def write_protel(paths, nets, ident, out):
    """Parts as [ ] blocks and nets as ( ) blocks, the layout of Altium's Protel netlist export. A pin joined to nothing
    is left out, as Altium does. Nets that share a name without being joined get a suffix, so they stay apart."""
    parts = {}
    for path in paths:
        recs = records(path)
        text = defaultdict(dict)
        for r in recs:
            if r.get("RECORD") in ("34", "41") and r.get("Name") in ("Designator", "Comment"):
                text[int(r.get("OwnerIndex", -1))][r["Name"]] = r.get("Text", "")
        for i, r in enumerate(recs):
            if r.get("RECORD") == "1" and i in text:
                parts.setdefault(text[i].get("Designator", "?"), text[i].get("Comment", ""))
    groups, used = defaultdict(list), defaultdict(int)
    for k, name in nets.items():
        if name is not None:
            groups[ident[k]].append(k)
    lines = []
    for ref in sorted(parts):
        lines += ["[", ref, "", parts[ref], "", "", "", "]"]
    for root in sorted(groups, key=lambda g: (nets[groups[g][0]], sorted(groups[g]))):
        name = nets[groups[root][0]]
        used[name] += 1
        if used[name] > 1:
            print(f"  {name}: a second net of this name, not joined to the first; written as {name}#{used[name]}")
            name = f"{name}#{used[name]}"
        lines += ["(", name] + [f"{r}-{n}" for r, n in sorted(groups[root])] + [")"]
    pathlib.Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(parts)} parts, {len(groups)} nets written to {out}")
    return 0


def diff(nets, path, ident=None, prove=False, whole=False):
    """Per pin, the drawn net name against the JSON netlist; then (with ident) the partition: the pins of
    each drawn net (joined by wires, labels, ports) against the pins of each JSON net. Two drawn nets that
    share a name but are not joined pass the name check and fail the partition check."""
    d = json.load(open(path, encoding="utf-8"))
    refs = {p["ref"] for p in d["parts"]}
    want = {(p["ref"], num): net for p in d["parts"] for num, _n, net in p["pins"]}
    if prove and ident is not None:
        # split one named net of >= 3 drawn pins: one pin keeps the name but loses its connection
        groups = defaultdict(list)
        for k, r in ident.items():
            if k[0] in refs and nets.get(k):
                groups[r].append(k)
        victim = sorted(min((g for g in groups.values() if len(g) >= 3), key=lambda g: (len(g), sorted(g))))[0]
        ident = dict(ident); ident[victim] = ("PROVE", victim)
        print(f"--prove: {victim[0]}.{victim[1]} split from its net {nets[victim]} (name kept)")
    bad = 0
    for k in sorted(set(want) | {k for k in nets if k[0] in refs}):
        w, g = want.get(k, "<missing>"), nets.get(k, "<not drawn>")
        if w != g:
            print(f"  {k[0]}.{k[1]}: netlist {w}  drawn {g}"); bad += 1
    for r in sorted({k[0] for k in nets} - refs) if whole else []:
        print(f"  {r}: drawn, not in the netlist"); bad += 1
    print(f"{len(want)} pins compared by name; {bad} difference(s)")
    if ident is None:
        return 1 if bad else 0
    common = [k for k in want if k in ident]
    drawn_p = partition({k: ident[k] for k in common if nets.get(k)})
    json_p = partition({k: want[k] for k in common})
    only_d, only_j = drawn_p - json_p, json_p - drawn_p
    for s_ in sorted(only_d, key=sorted):
        print(f"  drawn net {nets[next(iter(s_))]}: {' '.join(f'{r}.{n}' for r, n in sorted(s_))}")
    for s_ in sorted(only_j, key=sorted):
        print(f"  JSON net {want[next(iter(s_))]}: {' '.join(f'{r}.{n}' for r, n in sorted(s_))}")
    pbad = len(only_d) + len(only_j)
    print(f"partition: {len(drawn_p)} drawn nets, {len(json_p)} JSON nets (>= 2 pins); {pbad} difference(s)")
    return 1 if bad or pbad else 0


def main():
    args = sys.argv[1:]
    paths = [a for a in args if a.lower().endswith(".schdoc")]
    if not paths:
        print(__doc__)
        return 2
    nets, ident = netlist(paths, roots=True)
    missed = unread(paths)
    for m in missed:
        print(f"NOT READ  {m}: nets through it are missing or split below", file=sys.stderr)
    return run(args, paths, nets, ident) or (1 if missed else 0)


def run(args, paths, nets, ident):
    if "--net" in args:
        return write_protel(paths, nets, ident, args[args.index("--net") + 1])
    if "--diff" in args:
        return diff(nets, args[args.index("--diff") + 1], ident, prove="--prove" in args, whole=len(paths) == 1)
    by = defaultdict(list)
    for (ref, num), n in nets.items():
        by[n].append(f"{ref}.{num}")
    for n in sorted(by, key=str):
        print(f"{n}: {' '.join(sorted(by[n]))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
