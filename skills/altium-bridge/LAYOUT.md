# Laying out a board through the bridge

**First version, 2026-12-22.** Read [SKILL.md](SKILL.md) sections 1 to 4 first: who does what, how to connect, the rules for
every call, and what saves by itself. They hold here too.

Where each part comes from, so you know how far to trust it:

| Mark | Meaning |
|---|---|
| **(board)** | done through this server on one real board (4 layers, about 345 parts, Altium 23.3), checked in the saved file |
| **(hand)** | learned on another board that a person routed by hand to zero open connections, each save measured by the agent. It was read through an **older, different bridge**: it holds for Altium and for boards, and says nothing about this server's tools |
| **(read)** | read in the server's source or text, not run |
| **(practice)** | general board practice, not tested through this server |

Set-up, placement and pours have been done. **The routing part (section 5) is a workflow to test, not a proven one.**

## 1. The four ideas that carried the work

1. **Plan outside Altium, move once.** Positions, areas and rules live in data files in the repo. A variant costs seconds
   there. Then one transfer, read back, and a diff of the saved file: only what was meant to change has changed. **(board)**
2. **The whole board before any group.** Placing one group at a time was tried first: every group passed its own checks,
   and parts still had to move because of a cable nobody had drawn. **(board)**
3. **"0 problems" means the checker's own questions were answered.** Several checkers passed real faults, because the
   agent that wrote the check shared its blind spot. With every zero, say what was not checked. Every checker has a few known
   faults it must catch, kept with it and run when it changes. **(board)**
4. **One fault found means the whole class is searched.** An outline on the wrong side of the pins was fixed on one
   connector; two more had it. **(board)**

What the agent is good at: measuring, repeating, comparing, keeping records. What it is not: knowing how the product is held,
plugged in, soldered and repaired. Bring the operator in where that decides, with a picture that shows neighbours, cables,
hands and heights, not a table of distances.

## 2. Gates

Do not start a phase with an open question that can undo it. Ask, or work only on what the question cannot move.

| Before | These are settled |
|---|---|
| Placement | board outline and fixed parts; the enclosure, or measurements of it; every connector's drawing (which side the cable enters, height); stack-up; netlist checked |
| Routing | every part that a cable, a case or an antenna fixes is in its final place; hand-soldering and test access checked; impedance widths from the fabricator's calculator; classes, pairs and rules read back; the schematic reviewed by a fresh reader ([pcb-review](../pcb-review/SKILL.md)): a finding that adds a part is cheap now and costs a drawn group later **(board)** |
| Ordering | a rule check with every rule in it, on fresh pours; outputs read as files; bill of materials against stock |

The operator approves each gate. Change the server build between phases, not inside one, unless something blocks the work.

## 3. Set-up

1. **Outline, stack, layers.** `pcb_set_board_shape`, `pcb_make_layer_stack` (dry run first), `pcb_set_mech_layers`. Read
   each back and compare with the source. **(board)**
2. **Coordinates.** Most board tools take and return **absolute** positions, also after the origin is moved
   (`pcb_place_via`, `obj_query`, `pcb_move_components`, `pcb_place_polygon` measured). Moving the origin with
   `pcb_board_options` changes what the operator sees. Test one position per tool before a batch. **(board)**
3. **Net classes and pairs come from the schematic**, by directive: `sch_add_directive` on a wire of each net with
   `{"ClassName": "..."}`, and for a pair `{"DifferentialPair": "True", "ClassName": "..."}` on both wires (names end in `_P`
   and `_N`). Those made only on the board are deleted by the next update from the schematic: five were lost that way, and
   nobody saw it for three days. **(board)**
4. **Update from the schematic** (`proj_sync_pcb`): board saved and committed, the operator says yes and sets Dialogs to
   Automatic. Afterwards compare parts, nets, classes and pairs with the expected lists, then the saved file against the
   schematic offline. **(board)**
5. **Rules** from a file, each with its source. `pcb_create_design_rule` leaves things to finish with
   `pcb_set_rule_properties`: a clearance has its second scope on All, a pair rule starts at 15 mil width with a wide gap range,
   and priority follows the order of creation. **(board)**
6. **Prove every rule bites.** `pcb_check_rule_scope` with one object that must match and one that must not, straight
   after the create: a scope with a misspelt or invented function is stored without complaint and raises a dialog per object
   later. Then `pcb_find_dominant_rule` on one net of each class. **(board)**

## 4. Placement

1. **Footprints with a direction against their drawings** first: connectors, card holders, modules, antennas. Outline, 3D
   body and courtyard can all exist and all be on the wrong side. **(board)**
2. **Access map.** For every connector and everything a person touches: direction, room, height, from the maker's drawing.
   What is assumed is marked and asked. The operator reviews one picture. **(board)**
3. **Datasheet layout advice as distances, before parts are placed. Required.** For every IC and module, each piece of advice
   becomes a distance between two pads (which part and net, to which pin) with document and page; a script measures the draft
   and the board, and fails when an IC has no entry. A part that cannot meet its limit is shown to the owner with the reason; the
   limit is not quietly raised. On a board with "0 problems" the first such list, 91 distances, found a buck's output capacitor 11 mm
   from the chip's ground pin. Where the datasheet is silent: the maker's
   application notes and evaluation board, then a comparable part, then your own number, marked as yours. "As close as
   possible" has no number, so a pass is not the maker's approval. **(board)**
4. **Whole-board draft, offline**, all parts at once; two or three where there is a real choice. Compare length and
   crossings of the main connections. **(board)**
   **Sketch the fast pairs through their flow-through parts** (surge arrays, common-mode chokes), pad by pad, before the placement
   is accepted. Two arrays passed "within 10 mm of the connector" and sat turned across the lines; both had to be turned and
   moved, and one no longer fitted where the lines wanted it. **(board)**
5. **Before anything moves in Altium:** pads against pads (not only outlines), room for a soldering iron and tweezers at
   hand-soldered parts, test and programming points, readable polarity.
6. **A fresh reviewer** who has not seen the reasoning: another session, given the draft and the rules, asked for faults.
   It found 14 in a draft with 0 tool problems, 3 of them serious. **(board)**
7. **The operator approves; one transfer.** Bottom parts: `pcb_flip_component` first, then `pcb_move_components`. One part,
   read back, then the rest in one call. After a timeout or a dialog read the part before repeating: a flip repeated is a
   flip undone. **(board)**
8. **The board wins over the plan.** After hand moves, read the board back into the plan and measure again.

Altium's rule check does not report component clearance while that kind's Batch box is off (Tools > Design Rule Check); from release 0.8.9 `pcb_run_drc` lists it under
`rules.not_checked`. **(board)**

## 5. Copper: a workflow to test

**5a. The plan, on paper first.** Which layer carries whole ground, where each supply runs, the voltage drop to each load
against its limit, and the lines that need unbroken ground under them. Two adjacent facts per critical net: its layer and its
reference plane. The operator approves the picture. **(board)**

**5b. Pours before signals.** Place supply areas, then ground. Then `pcb_repour_polygons` with `clean_first` for all of them,
and read the pieces: on Altium 23.3 a pour placed with `pour: false` poured anyway, and two of nine came out empty until
that repour: when they are placed, Altium starts with the last one, so a large one placed after a small one takes its area.
**A repour goes the other way, lowest pour index first, and a new pour gets the highest.** A supply area replaced later is therefore filled after
the big ground pour, and got 1.6 mm2 instead of 233. What worked: delete the ground pour on that layer and place it again, after the small one.
**(board)** `obj_modify` cannot write the index; `pcb_apply_geometry_map` takes an `order` for a polygon it creates, and it holds through a repour
(scratch board, 23.3.1); repour with `clean_first`, or a small pour can stay empty. Check in the saved file that each area has copper and each intended gap is open on every layer. **(board)**

**5c. Order of the critical nets.** One group at a time; the next starts when the last is reviewed and saved.

1. Power loops of each converter, to the maker's figure: input capacitor loop, switch node, then output. The feedback
   trace is thin and short, away from the switch node, taken from the output capacitor.
2. Supply and ground vias at the loads, enough for the current; a via beside each decoupling pad.
3. Antenna feeds: calculated width, whole ground under them, ground vias along them, no detour.
4. Fast pairs: one layer if possible, no ground gap underneath, a ground via beside every layer change.
   **The width holds only for the model it was calculated with.** Poured ground beside the pair narrows it: on one stack-up, 90 ohm at 0.15 mm
   spacing, the fabricator's calculator gave 0.247 mm with no ground beside it, 0.242 with ground at 0.4 mm and 0.213 at 0.15 mm. Decide
   before drawing: a clearance rule from the pair's class to polygons, or the narrower width from the coplanar model. **(board)**, not measured.
   Three things for the plan of a pair, all **(board)**, on four 100 ohm pairs from a 0.4 mm pitch connector:
   - **A via counts in the length match.** Altium 23.3 added 1.551 mm for one via from top to bottom of a 1.6 mm board, so a pair
     equal within 0.03 mm in its tracks read 1.52 mm apart. Count the via, and lengthen the other line. The way back up
     through a plated connector pin is not counted, though the signal travels it.
   - **List every ground pin between and next to the pairs, and give each its own track and via.** Two that the pour had
     joined lost their connection when the pairs were drawn round them.
   - **P and N in the wrong order: try the other side of the pads before planning a twist.** A pair can leave a two-row
     connector outwards or in between the rows, and that choice reverses its order. Two twists were planned, none was needed.
5. Clocks and sensitive analog lines, with their distance from the noisy ones.
6. Then the plain signals.

**5d. Who draws.** Ask the operator per group; do not assume.

- *The operator draws, the agent measures.* This finished a board. **(hand)** After each save the agent reads the copper and
  reports per net: length, width, layers, vias, narrowest gap, skew, and what moved.
- *The agent decides, the server's router lays.* **(read)** `pcb_route_brief` holds your decision per net: layers, width,
  limits, reason and source; `pcb_route_round` routes one group and writes nothing; look at its picture and answer its
  findings; `pcb_autoroute_apply` puts it on the board. Try it first on one harmless group, on a saved and committed board.
- *Either way* `pcb_route_review` measures the copper on the board against the same brief, also what a person drew. **(read)**
  So write the brief even when the operator routes: it is the acceptance test.

**When the pours are already there** (the order that worked for the first four tracks, **(board)**): commit; place the tracks of the group
in one `pcb_place_tracks`; `pcb_repour_polygons` with `clean_first`; `pcb_connected_copper` from one pad of each net;
`pcb_route_review`. It lists a net as `open` while its other pads wait: that is not a fault of the group. Through release 0.8.9
`pcb_route_path` refuses a track that crosses a pour of another net, and a list of refusals reads as succeeded: read `written` in every item. From script `2026.12.29.1` it
crosses, names the pour in `crosses_pours`, and takes pad names; **until the repour the two nets are joined**. `pcb_route_brief` wants `expect_file` for a read too.

**5e. What to check after each group**

- Unrouted connections, **and again after every repour**: with relief connections, a pad boxed in by other copper loses its
  spokes and becomes open. 11 ground pads did, on a board that had read 0. **(hand)**
- Pair skew, from `pcb_get_trace_lengths` of each half: the skew in `pcb_get_differential_pairs` is wrong through release 0.8.9 when an arc in
  the pair passes the 0 degree direction **(read)**. Look for its cause before tuning: on nine pairs all of it came from the escape under the chip, not the
  routing. Lengthen the short side near where the difference arises. Tuning bumps separate the pair, so check uncoupled
  length after. **(hand)**
- Current and drop on the narrowest stretch, with the real load current.
- Signal vias that change reference plane without a ground via beside them.
- Vias and tracks that end in nothing.
- What moved: routing by hand moves parts. Measure the datasheet distances again. **(hand)**

## 6. The rule check

- **A rule that is not in the report was not checked.** Pair routing, via style and layer rules can be missing because their
  batch box is off. **(hand)** `pcb_run_drc` lists the rules it ran in `report_rules`: compare that list with your rule file. **(read)**
- Altium stops at 500 violations, and open connections alone reach that during layout. Switch off the unrouted, silk and
  mask rules, run, and switch them on in the same step. **(board)**
- A count that falls is not a fix until you know why. Seven hits once vanished because their rules had left the run. **(hand)**
- Fabricator limits are read for the copper weight and mask colour ordered. A limit for heavier copper once produced
  97 false faults. **(hand)**

## 7. Before ordering (practice, except where marked)

The whole way from here to a placed order is the skill `pcb-order`. In short:

- All pours repoured, every rule in the check, every remaining violation explained by name.
- The schematic against the saved board, offline: 0 differences. Altium's own update dialog proposes nothing.
- **Objects off the board** and forgotten silk: a converted logo parked above the outline went into the silk file. **(hand)**
- Outputs read as files, layer by layer: a layer plotted twice shows there and not in the editor.
- Pin 1 and rotation checked on the placed part in the assembler's preview.
- Every order number against stock on the day; parts not to be fitted marked so in the data the assembler gets. **(hand)**

## 8. Traps of the tools

Those with a build number are in the table in SKILL.md section 8. These hold on every build:

- `pcb_update_footprints_from_library` keeps position, pads and nets and drops the part's parameters. Run
  `proj_sync_pcb` straight after. **(board)**
- `pcb_set_text_visibility` can hide names in the data while Altium keeps drawing them, on 23.3. `obj_modify` on the
  components with filter and set both `NameOn=false` redraws them. Look at a screenshot, not at the count. **(board)**
- A keep-out for some kinds of object: `pcb_place_region`, then `obj_modify eRegionObject` with `IsKeepout=true` and
  `IsKeepoutForCopper`, `...Track`, `...Via`. Prove it on a test region outside the board. **(board)**
- `pcb_place_stitching_vias` looks at tracks, arcs, pads and vias, not at fills, solid regions or cutouts: a ground via can land in another
  net's fixed copper. Repour and run the rule check after it. **(read)**, through release 0.8.9; fixed by pull request 666.
- A clearance rule has a net scope and a table per pair of object kinds, and Altium's check goes by the cell while the gap and the descriptor stay as
  they were. Through release 0.8.9 `pcb_get_design_rules` shows neither; `pcb_get_rule_properties` shows the table. (scratch board, 23.3.1)
- Repour before `pcb_run_drc`: with a changed pour Altium opens a dialog and the bridge waits. Deleting vias in a pour is enough. (scratch board,
  23.3.1); refused by name from pull request 672.
- `pcb_tune_length` leaves the straight track under its meander, so each bump is a closed loop: take that piece out first. **(read)**, through release 0.8.9
- A long day with many documents open ends in "Not enough quota is available" and a dead loop. Restart Altium before a long
  session and open one project. **(board)**

## 9. Keep a log, and move its lessons

One dated line per lesson: the tool, what happened, what to do instead. At each gate, go through it: what is about the
tools goes to this skill, what is about Altium or the house goes to the owner's know-how file, and the rest stays. A lesson
that stays in one project is paid for again in the next: on one board the update's change list was seen to propose deleting the
net classes, and it was written down there; two months later another board lost its own.
