# TODO

The open work, kept short. Order and phases: [ROADMAP.md](ROADMAP.md).
Everything before 2026-11-25 is in
[TODO-history-2026-11-25.md](TODO-history-2026-11-25.md): evidence and
reasoning, not a task list. An item moves here only when it is still open.

Tick an item with the date and where the proof is. Add a defect the day it is
found.

## Now

What is in flight and the next step. Updated before every compact; after one, start here. How it came to this:
[TODO-history-2026-12-22.md](TODO-history-2026-12-22.md).

- **Direction (Stefan, 2026-11-25):** in line with upstream, and contributing there. Findings become fixes with tests and pull
  requests. One Altium, one bridge, one session. No new work on our restricted bridge until the trial is judged.
- **Who has Altium (Stefan, 2026-12-22):** the pilot first, on the latest build. It is about to route its board. A second project
  that will draw its schematic gets the latest build once that is solid: versions match, one board update with the expected pad
  counts, one save and reopen, a day's work with no script crash. No bridge call from here without Stefan's word.
- **All fourteen (595 to 601, 604 to 610) are in upstream's release 0.8.9** (2026-12-24, script `2026.12.26.3`); some widened by the maintainer.
- **Build `upstream-trial-q`** (0.8.9 plus five fixes) is loaded in Altium and passed our check on the scratch board on 2026-12-27: layer stack, a path across a pour, hidden names, the empty
  pour and its warning, the origin after a reopen. The pilot works on it: its first day had no script stop and the expected
  pad counts. The older builds are deleted (Stefan, 2026-12-29).

**Next, no Altium needed**

- [x] **646 to 672 are on upstream's main** (2027-01-02, script `2027.01.02.4`, six combined commits `f793a86d` to `0b15e4ba`); in no release yet.
- [ ] **Left of ours**, both moved to that main on 2027-01-02: `fix/template-touching-old-wiring` (Python only; sent as 673) and
      `fix/clearance-table-is-read` (passed in Altium on `-u`, but the script file changed a lot since: run row 4 of the checklist again on a build from the
      new main, then send).
- [ ] **A second project starts as a pilot, in turns with the first** (Stefan, 2027-01-02): one Altium, never both at once, on one build. Build `-v` from the new main
      plus the two fixes is made (`92685095`, 2027-01-02). Both wait for its Altium test (eight rows, local checklist): on `-v` if it passes, else on `-u`.
- [ ] **Look at in the new main** before the next build: reads of a part of the board and `pcb_check_window` (644), the symbol swap's parameter list and the
      EasyEDA import (645), the busy/halted check, and upstream's live checks for our fixes. Not run by us in Altium.

- [x] **Test day in Altium 23.3.1** (2027-01-01, scratch project, build `-t`): no script stop. Passed, and sent the same day as 664 to 668: `LineStyle` (a line, a polyline, a
      blanket, and `Transparent` on a rectangle all answer; only a rectangle's `LineStyle` is missing), pair length, stitching, annotate, net scope. The
      OutJob board (649), the stack-up template (662) and the pour order on creation hold too.
- [x] **One pin on two nets: changed, passed in Altium 2027-01-01, sent as 670** (`fix/one-pin-on-two-nets-is-said`, 2ebddffd; in build `-u`). A dual op-amp whose shared supply pin is wired on one part only is reported as a conflict with that
      pin's own automatic net (`NetU1_4`). Such a net, holding only that pin, now counts as no net.
- [ ] **Found on the test day, fixes written the same day:** a clearance rule's table per object kind is obeyed by Altium and read by none of our rule reads, rule changes or the
      offline check; `pcb_set_rule_properties(enabled=false)` has no effect and says it has; `pcb_run_drc` opens a blocking dialog when a pour is modified
      and not repoured; `design_audit_schematic` audits a symbol library as a sheet.
      Branches: `fix/clearance-table-is-read` (on top of 668, sent after it), `fix/rule-enabled-is-the-rules-box`, `fix/drc-before-a-modified-pour`; these
      three change the script and passed in Altium the same evening (`GetState_CopperPourInvalid` answers on 23.3.1). `fix/audit-leaves-libraries-out` is Python only and open upstream as 669.
- [x] **Short test in Altium of build `upstream-trial-u`: all five steps passed, no script stop** (2027-01-01, `a7b9240c`: `-t` plus these four and the two-nets change; full suite 12966
      passed, one failure known on this PC; lint clean; files compared). Steps and results: `docs/handoffs/ALTIUM-BREAK-CHECKLIST.md` (local), top.
      Sent: two nets 670, rule on/off 671, modified pour 672. **Next:** the pilot moves to `-u` (note left 2027-01-01, taken).
- [ ] **Audit of upstream's tools** (2026-12-29, at `88058420`): 52 findings, each attacked by a second agent; none wrong, 40 confirmed, 12 in part, one more
      unchecked. The ranked list is local: `docs/handoffs/outbound/audit-2026-12-29/LIST.md`; read the `*-verdicts.md` beside it before fixing anything.
      25 fixes, each read by a second agent and corrected, one branch each. 18 went upstream as 646 to 663 (2027-01-01, Stefan's yes): Python only.
      Left to send: a template touching old wiring (see above). Six change the script
      and were tested in Altium on 2027-01-01, see above. Left: the list's lower groups.
- [x] **Build `upstream-trial-t`** (2027-01-01): upstream's main `4c31f8ec` plus all 25 fixes, script `2026.12.30.1`. Full suite 12947 passed, one failure
      known on this PC; lint clean; files compared. Loaded for the test day of 2027-01-01. It replaces `-s` (21 of them), never loaded either.
- [x] **Our own tools tested harder** (2026-12-29): netlist reader against the boards of 22 projects (three faults fixed); order check against 15 planted faults
      (8 slipped through, all caught since `fab_vs_board.py` in `hw-repo`).
- [x] **632 to 637 are on upstream's main** (2026-12-29, script `2026.12.29.1`), out with the next release. Nothing of ours is open there.
- [ ] **Pour order** (the pilot, 2026-12-27): a replaced pour gets the highest index and fills last; no tool changes the index of an existing pour.
      `PCB.pas` writes it when `pcb_apply_geometry_map` creates a polygon. Proven on 23.3.1 (2027-01-01): written and kept through a repour. Next: a fix for `obj_modify`.
- [ ] **Build `upstream-trial-r`** made 2026-12-29 from upstream's main `88058420` (script `2026.12.29.1`), nothing of ours added; files compared, never
      loaded. Overtaken by `-t`, which holds all of it and more. The second project's note still names `-r`: tell it when the change-over is decided.
- [x] **The pilot's board review** is closed: all fixes are on its board (its answer of 2026-12-27) but one, which goes with the order.

**Next, in Altium, in a break of the pilot** (Stefan, 2026-12-29: queued for another day; the order is in the local `docs/handoffs/ALTIUM-BREAK-CHECKLIST.md`)

- [ ] Why the compiled project does not take up new sheets, ports and sheet symbols until it is closed and reopened (ERC zeros,
      "Project must be compiled first").
- [ ] `proj_get_declared_design_objects` lists no net classes from directives or blankets that do reach the board.
- [ ] `obj_delete` of a primitive type reaches into placed parts.
- [ ] A route to the project's Comparator options: names have to be probed, and a wrong one halts the script. Low: the pilot defines
      its classes by directive.

**Asked for, not started:** options on Update From Libraries (graphics only, named types) and its wizard's grid; removing one alternate
footprint from placed parts; a new differential-pairs rule starting at 15 mil widths; a second-source route for a part whose datasheet
has no land pattern (agree with the maintainer first).

**Skills** (ours, kept in this repo, not sent upstream: Stefan, 2026-12-22; [skills/README.md](skills/README.md)). All three are linked into the
user's skills folder, so what is checked out here is what sessions load: keep `main`.

- [ ] `altium-bridge`: the routing part of `LAYOUT.md` is a workflow to test; the pilot is asked. Its placement method waits on the
      pilot's verdict.
- [ ] `pcb-review`: written 2026-12-22, run as a whole the same night on the pilot's board; seven findings, answered item by item. Open: a second board.
- [ ] `pcb-order`: written 2026-12-27 from four orders. Since 2026-12-29 one command checks any board from its files (`order_check.py --config`, hw-repo),
      tried on an existing output set. Open: carry one board through it, and compare `proj_export_jlc_assembly` with Altium's own placement file.
- [x] A script that builds and checks a test environment: `skills/altium-bridge/tools/build_trial.py` (2026-12-27; proven on a good build and a wrong one).

**Waiting on Stefan:** the trial's verdict and with it [ROADMAP.md](ROADMAP.md); which AD licence, and 26 beside 23.3.1; how much of the restricted layer is kept.

Machine-local state (side checkouts, notes to other repos): `docs/handoffs/LOCAL-TODO.md`.

## Found by the pilot, to fix upstream (added 2026-11-25, after its report)

- [x] `proj_remove_document` could not remove a project entry whose file is missing. Measured in Altium
      23.3.1 on a scratch project, 2026-11-26: no call reaches such an entry (not a logical document, not a
      source document, `DM_RemoveSourceDocument` by path or name does nothing), yet Altium writes it back on
      every save. Fix: project closed, section taken out of the file, project opened and saved. Pull
      request 467, run in Altium (single call and a list). It edits the project file, which upstream's
      `prjpcb` module forbids itself; the edit is in a module of its own and the text says why.
- [x] The `kinds` filter of `lib_get_footprint_primitives` returning empty lists silently: pull request 466
      (2026-11-26).
- [x] The drawing check could not place the body, the legs of a cut corner, or a keep-out distance: pull
      request 465 (2026-11-26). `BODY`, `{pad, edge, mm, axis}`, and `{mm, not_built}` in `drawing_numbers`.
      The last one loosens a check the maintainer made strict on purpose; the text says it can be dropped.
- [ ] The mechanical-layer check of `lib_create_footprint_from_package` runs after the footprint is created
      when the library is not in front, and the footprint is then removed again (library marked changed,
      focus moved). Read 2026-11-26: **the order is deliberate.** `Lib_GetMechLayers` opens and focuses the
      library it is given (`WorkspaceManager:OpenObject`), and a library focused first shows its last
      footprint. A fix needs a layer read that does not focus, which is a script change to design and try
      in Altium. Not started. Until then: name both layers on the first call.
- [x] `sch_draw_template` answering `ok: true`, and saving, while `footprint_issues` lists a footprint
      it could not choose: pull request 469 (2026-11-26). The draw stops at the placement, before any wire
      and any save. Server side only, not run in Altium.
- [ ] The same, earlier: refuse in the preview, before anything is placed. Needs each symbol's footprint
      model names beside its pins (`library.get_pin_list`), a script change to try in Altium. Offered in
      469's text.
- [x] `app_ping` named the wrong cure when the server was the older side ("STALE SCRIPT CACHE ... reopen
      the script project"): pull request 468 (2026-11-26). Not run in Altium; a message only.
- [ ] `script_location_match: false` warns on every ping when the script project is opened from a folder
      of its own beside the venv (our environments), although the stamps and the version agree. Raised in
      468's text, not changed.
- [ ] A lookup after a delete (the pilot's scratch test, `2026.11.26.1`): after `lib_delete_component`,
      `lib_get_components` no longer lists the symbol and `lib_get_component_details` by name still
      returns it whole. Read 2026-11-26: the lookup resolves the live symbol by name
      (`ResolveLibComponent`) and that still answers. A fix needs a look in Altium. Not started.
- [ ] The `is_current` flags of a symbol with four footprints read all true on `2026.11.25.1` and true on
      one only on `2026.11.26.1`, the saved file unchanged (all four set). Either Altium keeps one current
      per type on load or the read changed. To measure on a scratch library, with a save. Not started.
- [ ] A chamfered land given as an outline coming out as the full square pad plus a region (assumed by
      the pilot, not verified in the editor). Needs Altium.
- [x] `footprint_check_3d_model` read pads given in mils as millimetres (the pilot, 2026-11-26, script
      `2026.11.26.1`). Reproduced in upstream's source 2026-11-26, same numbers: the plain call converts
      correctly; a list argument sent as JSON text (clients often do) is turned into a list by the
      server's argument check AFTER the lengths were converted, so it reaches the tool as given while
      the reply is converted back. Every tool with a list of lengths is affected, and a number sent as
      text the same way. Pull request 470 (2026-11-26): the text is read into its value before the
      conversion, for the tool, inside `tool_invoke` and for a family member. Until it is in an
      environment: send lists as real values, not text.
- [x] Two custom lands of different numbers whose edges touch are refused as overlapping (the pilot,
      2026-11-26): a centre land shared by two pins cannot be built as the datasheet draws it. Read:
      `builder.py` `_check_overlaps` refuses a gap of zero or less; hand-placed lands are not trimmed.
      Pull request 471 (2026-11-26): hand-placed lands that meet along an edge are built, with a
      warning that both pins must be on one net; overlapping and a corner touch still refused. The
      maintainer is asked whether he prefers one pad with two numbers. Not run in Altium.
- [x] A printed hole diameter cannot be placed in `drawing_dims` (the pilot, 2026-11-26): the forms
      measure a land's size, not its hole, so a through-hole drawing that prints only drills cannot
      pass. `{pad, mm, hole: true}` (drill, a slot's width) and `hole: "length"` added to pull request
      465 as a further commit (2026-11-26).
- [ ] The pilot's count of stops for the operator on upstream: 18, of which the check toggles (6), the 3D
      look and one pane click were avoidable. Pull requests 454, 459, 460 and 465 remove some; the
      layer-role check after a create is still to fix.
- Qualification rows from the pilot: W30a, W27, W39 passed. W28, W18, W9, W11, W10, W19, W21, W31 were not
  run: the pilot left the restricted bridge first. They stay open with that bridge.

## Done 2026-11-25 (phase 0)

- [x] `libsymbol` pins at the origin: read-modify-write in `SchEditLibPin`, and
      the pin's position read back before it goes on the symbol (2026-11-25,
      scripts `2026.11.25.1`, source only).
- [x] The same bug in upstream's `Lib_AddPin` (`Library.pas`).
- [x] Lint rule `record-property-field-write`, with a test.
- [x] Brackets in footprint names (`0402[1005]`): client check in hw-repo
      `shared_server.py`, with a test.
- [x] Runtime `selected-edits-20261125a` built 2026-11-25 with Altium closed (24 files,
      integrity check and tool list pass; nothing run in Altium).
- [x] Runtime started 2026-11-25; the pilot session's reads and the L1 apply ran on it.
- [x] W27 pin positions on `2026.11.25.1`: the library saved 2026-11-25 09:49 matches the plan, 5 of 5 symbols,
      60 pins, by position, length, side and name (hw-repo `schlib_check.py` on the saved file, and its drawing
      looked at). Still owed from the pilot session: the look in Altium's editor, and W39 (bracketed footprint link).
- [x] Reply note left in the sending repo (2026-11-25).
- [x] Committed: this repo `e9c2af2`, hw-repo `75556c7` (2026-11-25, not pushed).
- [x] The `Lib_AddPin` fix and lint rule sent upstream: salitronic/eda-agent pull request 452.
- [x] Upstream reviewed to 2026-11-23 (hw-repo `tools/eda-agent/UPSTREAM-REVIEW-2026-11-25.md`): one port
      candidate, rule priorities kept and settable in `setup` (upstream `da31d29`), after phase 1.
- [x] Read how upstream reloads scripts: closing and reopening the script project recompiles, an Altium
      restart alone may not (2026-11-25, [design note](docs/DESIGN-development-runtime.md)).
- [ ] Prove D1-D5 of that note on a scratch project (one sitting, before phase 2 builds on it).

## Next (phase 1: qualify, no new ops)

The list is hw-repo `tools/eda-agent/QUALIFY-TODO.md`. In this order:

- [ ] Refusal paths never run live: V5, V9, P9, W8, W30, W31.
- [ ] Part A leftovers on the board: W13, W7, W3 / W17, W4 / W16.
- [ ] Part B: W5, W12, W14, W15, W9-W11, W18-W26, W33-W37.
- [ ] Part C: W27 (failed 2026-11-25 on `2026.11.23.10`, see above), W28, W29.
- [ ] R2 (failed 2026-11-18): find out what failed, fix or record.
- [ ] Older open rows: setup S4-S8, U6, dialog press D1-D3, placement T2-T13 / T15.
- [ ] Mark the runtime qualified in `provenance.json`; move the pointer.

## Next build: read-only additions (after phase 1; no new write op)

Found 2026-11-25 while drawing boards from reads (hw-repo `board_render.py`). The drawing is ready for each;
the reads do not carry them yet. Each is a field on an existing read, with its validator and one live check.

- [ ] **Pad shape** in `pcb.get_component_pads` and in the free pads of `pcb.get_free_graphics`: `shape`
      (round / oval / rect / roundrect / octagon), `corner_radius_pct`, and the size per side where top and
      bottom differ. Today a pad is its top size only, so every pad draws as a rectangle and a pad-to-track gap
      near a limit cannot be computed (the 2026-10-14 limitation, BRIDGE.md section 4). Upstream reads pad
      geometry in its library tools; check its property names before ours.
- [ ] **Board cutouts**: a region's kind in the free-region read (`cutout` true for a board cutout, and the
      keep-out and mask kinds), and the holes of the board outline. Upstream's object read returns
      `Region.Kind = eRegionKind_BoardCutout`; check that the free-region read includes cutout regions at all.
- [ ] Holes of a free region (today only their count), and the arc centres already present in polygon
      outlines drawn as arcs in the client.

- [x] On branch `next-build` (scripts `2026.11.25.2`, not built, 2026-11-25): pad `shape` in the pads read, a
      region's `kind` in the free-graphics read, and a per-unit stamp in ten script units reported by the ping as
      `unit_stamps` (hw-repo `script_stamps.py` is the client half).
- [x] On the same branch (2026-11-25, native half only): two options on the existing `libsymbol` writer, asked
      for by the pilot because its library's symbols have filled bodies and hide the labels of two-pin parts.
      `librect` text `fill/border` (colour integers; empty = not filled, as before) and a fourth `libpin` text
      field (`n` hides the name, `d` the designator); each is read back before the primitive goes on the symbol.
      Options on a built op, not a new op. Row W40.
- [x] Their client half (2026-11-25, hw-repo branch `next-build`, a separate checkout so the running clients are
      untouched): `body_fill` with the two colours, `pin_labels` on the symbol, `show_name` /
      `show_designator` per pin, validation and tests. A plan without the options gives the same items as before.
- [x] `schlib_check.py` compares fill and label visibility in the saved file when the plan asks for them
      (2026-11-25, same branch). Which flag bit is the name and which the designator comes from the published
      file layout; row W40 confirms it in Altium.
- [x] The client half for the build (2026-11-25, hw-repo branch `next-build`, 861 tests pass): the generator
      stamps the units before it hashes them and refuses sources without stamps, `status` names a stale or
      unstamped unit, the validators require pad `shape` and region `kind`, the client pin is `2026.11.25.2`.
      A trial runtime built from the two branches into a scratch folder: 25 files, ten units stamped, stamps
      match the files. Not loaded in Altium.
- [x] Built 2026-11-25 (go: Stefan): the pilot paused, Altium closed, both branches merged, runtime
      `selected-edits-20261125b` built side by side.
- [ ] Run in Altium: `status` (version, units), rows W40, W41, W42, the reload checks D1-D5.

## Written for the build after next (branch `next-build` in both repos, scripts `2026.11.25.3`, source only)

Not on `main`: the clients on `main` are pinned to the runtime in use.

- [x] **16 calls of `.Clear` on a string list** in the polygon and shape branches of the free-object writer
      (2026-11-25). Upstream's lint says the call is not declared in Altium's script engine, and those
      branches have never run in Altium, so the first `addpoly`, `setpoly` or shape op would have stopped
      the bridge with a script error. Replaced by a Delete loop, the form upstream uses. Lint: 0 errors,
      0 warnings. Proof is the first run of those ops (rows W5, V5 and the shape rows).
- [x] **Rule priorities** (2026-11-25, ported from upstream `da31d29`): a rule in a setup spec may carry
      `priority` (its place within its kind, 1 = first). Without it nothing changes. Both halves, tests pass.
      **The two Altium calls it uses are measured upstream on a newer Altium only**: row W43 proves them on
      a scratch board first.
- [ ] Merge and build only when no session uses the current runtime.

## Upstream, 2026-11-25

- [x] Our pull request 452 (library pin position) is on upstream's main as `3f9b1eb`, with us as author,
      and was checked live there. The pull request itself was closed, not merged.
- [ ] New upstream commit `2961fa2`: reads and writes a Clearance rule's table by object kind. That is the
      cause of our open defect "Board Outline Clearance reads as 0" (the value is in the object matrix).
      Review it for a port of the read half.

## Direction (Stefan, 2026-11-25): in line with upstream, and contributing there

- [x] Upstream's server installed side by side for a trial (version 0.8.3, commit `9b741b5`; offline health
      check passes; nothing has talked to Altium). `AGENTS.md` has the limits of the trial.
- [x] First session 2026-11-25: connected, reads without any focused window, a symbol copy and delete.
      Usable. Snags recorded in the trial document; three to report upstream.
- [ ] Decided (Stefan, 2026-11-25): continue with upstream and improve as snags are hit. The pilot's session
      continues its sheet through upstream (handoff note left), default settings, the agent does not save.
- **Fixes to send upstream** (Stefan, 2026-11-25: fix and open pull requests, not issue reports). Found in
  the trial on Altium 23.3.1 with upstream 0.8.3. Python-only ones first: they can be written and tested
  while the pilot has Altium.
  - [x] The `--toolset` / `--backend` flags restart the server, which drops a stdio connection on Windows:
        upstream pull request 455 (2026-11-25; unit tests, not run end to end with a client).
  - [x] The server exits with code 0 and no message whatever ends its main loop: upstream pull request 456.
  - [x] The symbol-against-pin-table check does not expand a range (`36-53`) or join the wrapped lines of one
        table row, so a module's ground and no-connect pins are reported missing: upstream pull request 454
        (2026-11-25; the datasheet page that was refused now reads 39 of 39 pins).
  - [ ] The template preview answers ok without a picture when the picture library is missing. Not sent: the
        reply already names the cause, and whether it should be a failure is the maintainer's design choice.
        To raise with him, not to patch.
  - [ ] The version check compares the bundled script, not the script project Altium has open. Not sent: the
        reply already warns in plain words when the two locations differ. To raise, not to patch.
  - [x] The IC symbol tool has no pin length, fill or border arguments (a created symbol does not match the
        library it goes into): upstream pull request 457 (not run in Altium).
  - [ ] Needs Altium (after the pilot): a library reads as saved after a symbol copy (their closed issue 251,
        back on Altium 23); after a delete the lookup by name still returns the symbol.
  - [ ] **Check how a 3D model sits on its footprint** (asked by Stefan through the pilot, 2026-11-25). After
        linking a STEP model the agent can read its box and height but not which way round it sits, so the
        operator had to open the 3D view and look. Wanted: a picture of the footprint with its body from top,
        bottom and at an angle, and a check of the model's bottom faces against the pads and the courtyard.
        Upstream has a 3D render module and writes STEP with CadQuery; neither is installed in the trial
        environment. Stefan, 2026-11-25: build it and send a pull request. Feasibility measured the same day
        with FreeCAD (CadQuery is blocked on this workstation by Windows Smart App Control): a module's STEP
        model read in 7 s gives 61 flat faces on its underside, the same count as the footprint's 61 pads, in
        four sizes. So the model's terminals can be matched to the pads, and that tells which way round it
        sits. Plan: read the STEP's box and underside faces; place them with the body's rotation and offset;
        match each face to a pad; try the four rotations and say which fits; draw pads, faces and body outline
        from above. An offline tool taking the pads and the placement as arguments.
        **Built 2026-11-25** on a branch of our fork (`feat/check-3d-model-fit`, tool
        `footprint_check_3d_model`, 11 tests): on the real module it passes the right way round, names
        the move when the model sits at its own origin, and fails a half turn because the body leaves
        the courtyard. Not yet a pull request: upstream's full test run first.
  - [ ] Custom footprint from a drawing (module with a printed body), four findings from one build: the layer
        check runs after the footprint was created and leaves the library marked modified and focus moved;
        the courtyard came from the lands only and missed the body's overhang; lands default to rounded
        corners where the drawing has square ones; the silkscreen has no pin-1 mark.
  - [ ] The footprint-against-drawing check cannot place a body dimension or a chamfer leg, so any module
        drawing with a body outline needs the check switched off.
  - [ ] A linked 3D body lands on Mechanical 1 at the model's own origin, not on the library's 3D layer.
  - [ ] `lib_get_footprint_primitives` with an unknown `kinds` word returns empty lists and no error.
  - [ ] **Tools that save without being asked** (pilot, 2026-11-25; the first read in the source, the second
        seen): the template draw tool says "does not save" and ends by saving, closing and reopening the
        sheet; the sheet-size tool does the same; creating a document also saves the project. Upstream has an
        operator switch that holds saves back, and the save these tools use does not ask it. The fix to send:
        that save honours the switch, the reopen becomes an option, the descriptions say what happens. It
        touches the Altium script, so it is tested in Altium before it is sent. Stefan, 2026-11-25: fix it
        and send a pull request. This is the one finding so far
        that goes against "the operator saves". Decided for the trial (Stefan, 2026-11-25): such a tool may
        be used on a new sheet, files committed first, the save said before the call.
  - [ ] Footprint link: refused with a sheet in front although its description says it brings the library
        forward; several footprints linked to one symbol all read as the current one and no tool sets it; a
        description write on a library symbol through the generic modify reports a match and changes nothing.
  - [ ] Feature asked for (Stefan: "critical that it's correct"): a check that pad N sits where the datasheet's
        pin-layout figure puts pin N. Today nothing ties a pad's number to its position; a footprint numbered
        the wrong way round passes every check. The pilot did it by hand from the figure's labels (53 of 53).
        **Built 2026-11-25**: tool `footprint_compare_pinout` on our fork, branch
        `feat/pad-number-against-pin-layout`, 8 tests, 1415 of upstream's related tests pass. On the real
        figure: 53 of 53 as built; a wrong view, eleven pins numbered the other way and a mirrored
        footprint are each refused. The pull request could not be opened (GitHub answered with a server
        error four times; its status page showed a minor outage): open it when GitHub is back, the text is
        ready.
  - [ ] Feature: compare a built footprint with another footprint (another library, a KiCad file) pad by pad,
        holes and slots with their rotation included.
  - [ ] To raise, not a fix: the server's instructions tell the agent to drive menus and dialogs without
        asking; the long "datasheet first" block in every reply.
- [ ] The trial: one sheet through upstream as it is, compared with the restricted pilot:
      [docs/TRIAL-2026-11-25-upstream-as-it-is.md](docs/TRIAL-2026-11-25-upstream-as-it-is.md). After the
      current pilot; one Altium, one bridge.
- [ ] Then decide how much of the restricted layer is rebased, offered upstream or retired.

## Plans

- [docs/PLAN-2026-11-25-move-clients-into-this-repo.md](docs/PLAN-2026-11-25-move-clients-into-this-repo.md):
  roadmap phase 2, plan only, with four decisions for Stefan.

## Private names already in this public repository (found 2026-11-25)

Guard: `tests/test_no_private_words.py` (the word list is outside the repository; without a list it skips).

- [x] The private sibling repository's name and one vendor's name: reworded in 29 tracked files on 2026-12-22 (Stefan's decision of
      2026-12-12; git history left). The sibling is `hw-repo` in these documents.
- [x] The board and project names in old documents: reworded on 2026-12-22 as `board-a` to `board-d` (Stefan, the same day: they count
      as private). The names stay in git history.

## Defects and questions found in the pilot

- [x] W27 (pin positions) and W39 (bracketed footprint name) passed in Altium on `2026.11.25.1` (2026-11-25;
      hw-repo `QUALIFY-TODO.md`).
- [x] **A tick that no apply used had no end.** A tick made in the morning was still standing hours later.
      Decided (Stefan, 2026-11-25): a ten-minute limit, and the preview prints the tick's age. The limit is on
      `next-build` for both grants (source only, row W41); the status form names it.
- [x] The tick's age in the preview (2026-11-25, both `next-build` branches): the ping carries `grant_age_s`
      outside the selection object, and every preview prints "granted (ticked N ago; ...)". Row W41.
- [ ] **Limitations logged by the pilot (2026-11-25), for phase 3 (the library loop).** New write ops, so
      none is built during the phase 1 freeze; the two that cost the operator most are first.
      Design for copy, delete, open, activate and close, with rows L1-L12:
      [docs/PROPOSAL-2026-11-25-library-loop-copy-delete-documents.md](docs/PROPOSAL-2026-11-25-library-loop-copy-delete-documents.md).
  - [ ] Copy a symbol from another library or from a placed part into the project library (create-only, same
        tick). Upstream has `Lib_CopyComponent`; read it before writing ours. Also covers "no lines or arcs in
        a drawn symbol", since a copied symbol keeps its drawing. Approved (Stefan, 2026-11-25, directly).
  - [ ] Remove a library symbol, limited to one this bridge session created and the library has not been saved
        with. Upstream has `Lib_DeleteComponent`. Today a rejected symbol costs a close and a restore from git.
        Approved in this narrow form "for now" (Stefan, 2026-11-25). Built in the library phase, not before.
  - [x] Which documents are open and which is focused could not be read, so the operator was asked five times
        in one day. Read only, so not held by the freeze: the freshness read now names the project's open
        documents and the focused one when it is a project member (both `next-build` branches, row W42).
  - [ ] Open a project member document; make a named open document the active one (the earlier ask); close
        a document only when it is not modified. Three new ops that act on the editor, not on design data.
        The second touches the rule "never follow focused tabs" (it sets focus, it does not follow it); the
        third must refuse a modified document. Approved for the library phase (Stefan, 2026-11-25); the
        rule text in `AGENTS.md` has the line that setting focus is not following it.
  - [ ] `libsymbol` creates single-unit symbols only: a unit number per pin and one body per unit would
        cover multi-part symbols. Read in the source, not hit on a run; no sheet needs it today. Related:
        pin edits refuse a pin number found on more than one unit.
  - [ ] Lines, polylines and arcs in `libsymbol` (after the copy op; may not be needed then).
  - [ ] `libfootprint` refuses a repeated pad number, which an exposed pad split in several pads needs.
  - [ ] `docparam` cannot create a parameter that does not exist on a new sheet (`Title`).
  - [ ] Footprint names in `footprint` / `liblink` are not checked against the footprint library.
  - [ ] `part` places from a `.SchLib` file only, not from an installed integrated library.
  - [x] An offline tool that imports a sibling failed under `python -I`: fixed in hw-repo `schlib_check.py`.
  - For the skill, not the bridge: Altium's Make Schematic Library adds its output to the project, and a
    later project save writes it into the project file; remove it before saving.
  - Also for the skill: the bridge command needs PowerShell, not Git Bash; a pin type other than
    `passive` draws Altium's direction arrows; every library run costs a save and a reopen to check.

## Tasks kept out of this file

This repository is public, so a task that names another repo is in `docs/handoffs/LOCAL-TODO.md`
(git-ignored, on the machine). One line each here:

- [x] ~~Audit of an agent guide for Altium work in another repo~~ (2026-11-25: there is no such guide; the
      guide meant is the skill below, which now carries the Altium and board-design practice).
- [x] Skill draft written 2026-11-25: [skills/altium-bridge/SKILL.md](skills/altium-bridge/SKILL.md), with
      `PILOT:` gaps. Not installed, not yet used for a job.
- [ ] A skill for working in Altium through the bridge: finished here after a pilot in another repo reports
      what worked, generic, kept with the clients; that repo tests it on its next sheet (2026-11-25).

## Open defects

| Found | Defect | State |
|---|---|---|
| 2026-11-24 | `allpads` stops on a USB-C connector with "Invalid pad row" (client check of `pcb.get_component_pads`) | the row is now in the message; needs one live read to see the field |
| 2026-11-23 | `rules` reads Board Outline Clearance as 0 (the value is in an object matrix) | workaround `pcb_rules_offline.py`; fix in phase 4 reads |
| 2026-11-18 | connection lines stale after `moves apply` | `ViewManager_FullUpdate` added in `2026.11.18.5`, not confirmed |
| 2026-11-18 | `movevia` leaves the tracks behind | phase 4 |
| 2026-11-18 | bounding rectangle stale after a board-shape write until reopen | open |
| 2026-11-18 | Altium shows an `EFOpenError` modal on a caught exception (script debugger) and blocks the bridge | 40 ms wait added; not seen since |
| 2026-11-18 | `tracelengths` differs from the sum of the tracks by up to 0.06 mm | unexplained |
| 2026-11-25 | no op makes a named library the active document | phase 3 |
| 2026-09-24 | `Library.pas` calls `Application.ProcessMessages` inside handlers (can defer keys during a library command) | open |
| 2026-09 | cancellation and deadlines undefined end to end | phase 6 |
| 2026-11-25 | the upstream test suite does not start in the runtime venv (no pytest-asyncio); no dev environment is defined | phase 2 |
| 2026-11-26 | `tests/test_skill_names_real_tools.py` fails on `skills/altium-bridge/SKILL.md` (2 tests): the skill names tools of upstream's current server, and this fork's `src/` is older and does not register them | goes away when the fork's main is brought level with upstream; failed before the skill's second revision too |

## Docs that say something untrue today

- [ ] AGENTS.md "Current access policy": read-only, writes not authorized. Stefan's text to change. Its first block now says which
      bridge the policy is about.
- [ ] docs/CURRENT-STATE.md below its first block: a history of the restricted bridge; rewrite when the trial is judged.

## Waiting on Stefan

See "Decisions that are Stefan's" in [ROADMAP.md](ROADMAP.md).
