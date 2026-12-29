---
name: pcb-order
description: Take a finished PCB from "routed" to ordered and recorded - freeze the design, generate and read the fabrication files, make the assembler's parts list and placement file, check stock, fill in the order form, read the assembler's preview, check the production files, and record what was ordered. Use when a board is about to be ordered or re-ordered, when fabrication outputs (Gerber, drill, BOM, pick-and-place) are made or checked, when parts for a production run are checked against stock, or when an earlier order must be reproduced. Written for JLCPCB with assembly and Altium; most of it holds for others.
---

# Ordering a board

**First version, 2026-12-27**, collected from the records of three prototype orders and one production order. Marks: **(order)** happened or was
used on a real order; **(run)** the script was run for this skill on an existing set of outputs; **(read)** taken from a tool's own
description, not yet used for an order. No mark: practice. The skill as a whole has not yet carried a board from start to end.

**The idea.** The fabricator does not get your design. It gets a set of files made from it, and a form filled in by hand. The CAD checks
have been run for weeks by now; the files and the form are new, and nobody has looked at them. So: check the files, not the editor.

**Who does what.** The agent prepares, checks and writes down. **The operator uploads, chooses in the form, approves the preview and pays.**
Do not log in, upload or order for them, and do not send design data to any site: a stock query with order numbers is the most that leaves.

## 1. The gates

| Gate | Passed when |
|---|---|
| 1 Ready | review closed, bench questions answered, parts obtainable (section 2) |
| 2 Frozen | saved, checked, committed; nothing changes after this without starting again here (section 3) |
| 3 Files | generated from the frozen board, and read as files (sections 4 and 5) |
| 4 Parts | parts list equals the schematic, and stock covers the quantity today (section 6) |
| 5 Form and preview | every choice matches the design; every direction checked by eye (sections 7 and 8) |
| 6 After | pack, commit and choices recorded; production files read (section 9) |

Tell the operator early which gates need them, and which need Altium. Only 2 and 3 do.

## 2. Ready? The things that take days

**Start with parts, weeks before.** Stock is what delays an order, not the board.
- Of the parts on a working prototype, four were gone, or down to one, at both the assembler and its parts shop six weeks later. Buying in through the
  assembler was quoted at about a week **(order)**; its general sourcing terms allow up to a month. Check stock when the schematic is done, again at placement, and on the day.
- Scarce part: the operator can buy it ahead into their own stock at the assembler. Do that before routing ends.
- A substitute is checked like a new part: land, pins, ratings, *and what the firmware needs*. A "same" controller had half the memory. **(order)**
- Keep a table of checked alternates in the project, so the choice is not made at the order form.

**What only a bench can decide.** List every assumption that a wrong guess would turn into scrap: pinouts of cables and connectors, contact
side, direction, sequence. A strap or a value can be repaired by hand; **a pinout cannot**. Measure those before ordering, with a meter on
a real cable or a board that works. **(order)** What cannot be known before boards exist goes on the bring-up list, not on the worry list.

**Review.** Before a first order: skill `pcb-review`, whole board, findings decided. Every open one is fixed or accepted by name.

**Tidy the documents.** Notes that disagree with the board mislead whoever builds or programs it: pin tables, straps, connector direction.

## 3. Freeze

1. Pours repoured, then the schematic against the board: Altium's update proposes nothing, and an offline netlist comparison says 0 differences.
   **The parts list is often made from the board, not the schematic.** One still named a replaced part four days after the change, and every
   check passed, since each compared the list with itself. **(order)**
2. The full rule check, *after* the last change, with every rule in it. Read which rules ran: pair routing, via style, layers and component clearance
   have been silently out of it because their batch box was off. **(order)** `pcb_run_drc` lists them in `not_checked` and `not_in_batch`; quote
   its verdict, not only the count.
3. Every remaining violation has a name and a reason. Put them in a section "accepted for this order, do not reopen".
4. What the rule check does not see: tracks thinner than their net's class; joints that only touch; labels the maker needs, such as a V-cut text;
   text on copper; revision and polarity marks; objects outside the outline; reference drawings that must not leave the house (a customer's or
   vendor's drawing on a mechanical layer).
5. Save, commit, note the commit and the time of the save. **A file made before the last save is stale,** even by eight seconds. **(order)**

## 4. Generate the files

**The set-up, before the first run.** An output job copied from another board carries that board's settings. One lacked an inner copper layer and pointed
at the old folder; another drew the outline twice and on every layer. **(order)** Check: source documents, all copper layers, output folder,
outline once, units and format, and drill files with the same origin as the Gerbers.

**Needed:** every copper layer, mask, silk and paste of each assembled side, outline, drill (round and slots), parts list, placement file. A STEP model for the case.

| Way | Notes |
|---|---|
| By hand in Altium's OutJob | used for every order so far **(order)** |
| `proj_generate_fab_package`, `proj_run_outjob` | run what the OutJob holds; `fab`, `fab_tier` and `outer_oz` refuse a board outside the maker's limits; outputs must be ticked already **(read)** |
| `proj_create_outjob` | copies an existing OutJob to this project; ask the operator which one **(read)** |
| `proj_export_jlc_assembly` | parts list and placement in JLC's form, from the live board. Refuses a part without an order number unless it is named in `not_placed`; positions are part *origins* **(read)** |

**One set, one moment.** Gerbers, drills, parts list and placement come from the same saved board, in one run, into a new dated folder. Never replace one file
in an old set. Use one source for the placement file; with the first upstream tool, compare it with Altium's own once before trusting it.

## 5. Read the files

Run these on the folder; they need no Altium and no bridge. They live in the private hardware repo (`hw-repo`, `tools/eda-agent/`; real paths in the
lab's tool overview). Drawing the pictures took most of a minute and a half; start it beside the others.

| Script | Answers |
|---|---|
| `outjob_check.py <OutJob>` | which layers are plotted; outline once? **(run)** |
| `gerber_render.py <folder> --out <dir>` | drill sizes and counts, trace widths used, outline objects, pictures of both sides **(run)** |
| `gerber_panel_check.py <folder>` | size, V-cuts that end on the outline, holes near a cut **(run)** |
| `jlc_pack.py <folder> --name --rules --out` | the zip, parts list, placement, **NOT-PLACED with reasons**, and a manifest with hashes **(order)** |
| `fab_vs_board.py <board.PcbDoc> <folder>` | the files against the board: side, rotation and place of every part, every hole, pads and copper present **(run)** |
| `pack_diff.py <last pack> <this pack>` | parts added, removed, changed, moved, turned **(run)** |

**One command runs them all, for any board:** `order_check.py --config <order.json> --folder <output folder>`. `order.json` lies in the board's own
repository and names the project, the quantity and the rules file (`--help` shows it). It adds: outputs older than a CAD save; the number of copper
layers; **the files against the saved board**; the parts list against the saved schematic; pin names against nets; stock and the part audit. No Altium. **(run)** On a board it did not know, under two
minutes. Read `SUMMARY.md`: `FAIL` stops the order, `FLAG` is a question to answer, and **"Not checked" is the list you still owe**, first the rule check.
`gerber_render.py` and `gerber_panel_check.py` need a Python with `gerbonara`.

**Compare with the board, not only file with file.** Of 15 faults planted in a finished order, eight passed every check until the board itself was read: a part
on the wrong side, turned, or moved; a drill file missing; holes shifted; an empty copper layer. **(run)** Two inner layers alike is a question: right for two
solid ground layers, a fault otherwise.

**The file decides, not the set-up.** On the set used for this skill the OutJob read clean while the outline file held every line twice. **(run)**

Then with your own eyes and against the design:
- **Count the layers** against the stack-up, and look at each. Inner planes: whole, right net, no slot across a fast line.
- **Drill sizes** against the maker's price steps: a handful of small vias can move the whole board up one. Keep them on purpose or not at all.
- **Smallest track, gap and ring** against the limits for *this* copper weight, layer count and mask colour, read on the maker's page today.
- **Copper to the edge.** Pours drawn on the outline with an edge rule of zero ran to the rout on four layers. **(order)**
- **Mask:** which vias are open, and are they meant to be? Silk: readable, not on pads, nothing stray.
- **Not placed:** read the list line by line. Each is there on purpose, and nothing is missing from it.
- **Against the last order:** every line of the difference has a reason you can name. Anything else is a question.

## 6. Parts and stock

1. **Parts list against the schematic, per designator** (`bom_vs_schematic.py`; the one command does it from the saved sheets). Not list against list.
2. **Each number against the part it names** (`bom_audit.py`): value, package against footprint, voltage margin, dielectric, tolerance; groups
   that should be equal; parts not to be fitted carry no order number.
3. **Stock at the assembler, not at its parts shop.** They are two numbers. The shop's showed 3185 and 60 of two parts whose assembly stock was
   zero. **(order)** `jlc_stock.py <parts list> --min <n>`, with n = boards × parts per board, plus loss for small parts.
4. **The operator's own stock is invisible to the script.** Ask before calling a part missing: 59 pieces of a "0 in stock" controller lay there. **(order)**
5. Consigned or bought-in parts: does the *whole* quantity cover boards and loss, and is it there before assembly starts?
6. Look again right before paying. If the form swaps a part, stop: check it as in section 2, and write down what was chosen.

## 7. The order form

**Fill in this table before the operator opens the form,** with the reason beside each. A choice the form asks for and the design does not answer is
a gap in the design.

| Choice | Decide from |
|---|---|
| Layers, thickness, copper weight | the stack-up the widths were computed for |
| Stack-up and impedance control | **name the stack-up.** Left open, the maker may use another: the same pair went from about 100 to about 75 ohm by calculation. **(order)** Whether it costs extra has differed; read the quote |
| Surface finish | flat (ENIG) for ball grids and fine pitch |
| Via covering | must agree with the mask files. Vias near balls or inside pads: plugged or filled; see what the chosen drill size includes |
| Assembly type and sides | pitch, sides, layer count, size, quantity; the cheaper type has limits on each |
| Panel, rails, V-cut | V-cut needs a minimum size (70 × 70 mm when last read); below it the maker adds rails. Who adds rails and fiducials, and where may they not go? |
| Quantity: boards and assembled | spare bare boards are cheap; two assembled was the usual prototype |
| Order number printed on the board | say where, or none |
| Remarks | cut lines, consigned parts, anything drawn that may be misread |

Limits and prices change: read the maker's page on the day, and note the date. Do not quote them from this file.

## 8. The preview, before paying

- **The maker's own file check:** read each message; answer or accept by name.
- **Every part with a direction,** one by one, on the picture: ICs, ball grids (A1), diodes and LEDs, polarised capacitors, connectors, arrays. Compare
  with the *datasheet's* pin 1 and the board's mark. Two-pad parts do not matter unless polarised.
- A part turned wrongly in the preview is corrected by an offset, not by turning it on the board. Write the offset in the project's file per
  footprint, make the pack again, and it is right for every later order.
- Bottom side separately. Parts standing off their pads: the footprint's origin is not its centre.
- Count: placed parts in the form = placed in the manifest.

## 9. After the order

**The same evening.** Commit the pack (zip, lists, manifest) and tag the commit `<board>-<rev>-ordered`: that tag is the board on the bench in a month. Write one record:
date, revision, commit, pack folder, quantities, each choice in the form, parts swapped by the maker, what was accepted, what comes next.

**When the maker's production files are ready** (often the next day) the operator downloads them. Compare with the pack: **(order)**
- the input files byte for byte; layers, thickness, finish, via covering and impedance as ordered. One order's archive held no impedance record at all;
- outline, rails and cuts; every drill matched by position, nothing added inside the board;
- widths grown evenly (about 0.03 mm for etching is normal), rings of small vias enlarged: does the gap to the next pad still hold?

**A mistake found after paying.** Say at once what stopping costs. While production has not started, a change usually means cancel and order again. Three ways, and
the operator picks: cancel; build and repair by hand (put the parts in the bench order the same day); accept and list for the next revision.

**While waiting:** bench parts, bring-up plan with first power-on and limits, firmware pin map from the *ordered* files, list for the next revision.

**A second order is a new order.** Same board, new stock, new form. The offsets, the alternates and the form table make it quick; the gates stay.

## 10. Stop and ask when

- a file is older than the saved board, or the board changed after gate 2;
- a rule did not run, or a difference from the last order has no reason;
- a part is short, swapped, or missing from both the placed and the not-placed list;
- the form offers something the design did not decide;
- a check passed because it had nothing to compare. Say "not checked", never "clean".

## 11. The report before the operator uploads

```
<board> <rev>, <quantity>: READY / NOT READY
Board saved <time>, commit <hash>, files made <time>. Rule check: <verdict>, <n> rules ran, not run: <list>.
Pack: <full path>. Placed <n>, part numbers <n>, not placed <n>: <list>.
Changed since the last order: <list with reasons>, or first order.
Stock at <n> boards, checked <time>: short <list>; relies on the operator's own stock <list>.
Accepted: <list>. Not checked: <list>.
Form: <the table of section 7>.
Look at in the preview: <every part with a direction>.
```
