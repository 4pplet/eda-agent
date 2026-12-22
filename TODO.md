# TODO

The open work, kept short. Order and phases: [ROADMAP.md](ROADMAP.md).
Everything before 2026-11-25 is in
[TODO-history-2026-11-25.md](TODO-history-2026-11-25.md): evidence and
reasoning, not a task list. An item moves here only when it is still open.

Tick an item with the date and where the proof is. Add a defect the day it is
found.

## Now

What is in flight and the next step. Updated before every compact; after one, start here.

- **Direction (Stefan, 2026-11-25):** be in line with upstream and contribute there; findings become fixes
  and pull requests, not reports. A pilot in another repo draws its sheet through upstream's own server
  (0.8.3, installed side by side): [docs/TRIAL-2026-11-25-upstream-as-it-is.md](docs/TRIAL-2026-11-25-upstream-as-it-is.md).
  One Altium, one bridge, one session: no call to either bridge from here while that session works.
- **Taken by upstream 2026-11-26:** pull requests 454, 455, 456, 457, 459, 460 and 461 are all in
  upstream's main (closed with "Merged as <commit>"; the maintainer applies them himself). Main is now
  `57bc73e`, script `2026.11.26.1`.
- **Taken upstream 2026-11-27:** 465, 466, 468, 469, 470 and 471 ("Merged as" `6771d3f3`, `f3d899ee`,
  `93fc8b2e`, `cf12c2e7`, `3685e011`, `9bf09e39`, `48dba71f`, `1c0cf3ca`; all on upstream main, seen
  2026-12-03). 471 was taken in the form sent (two lands that meet). **467 was declined:** the missing-entry
  case is real, but upstream keeps every project file read and write inside Altium and will not edit the
  `.PrjPcb` from Python; a route through Altium would be welcome. Nothing of ours is open upstream.
  Upstream main is `1a597a6`, script `2026.12.02.1`, 42 commits past the environments (`57bc73e`).
- **Environments, built 2026-12-03** from upstream main `1a597a6` (script `2026.12.02.1`), side by side:
  `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-e` for the pilot (it has the move note; the moment is
  Stefan's) and `upstream-trial-f` for this repo (`.mcp.json` points at it). The older `upstream-trial-d`
  (the pilot's until it has moved, then its way back) and `upstream-trial-c` (ours, `57bc73e` plus the
  declined fix of 467) stay for now. The folder `upstream-trial` holds only the workspace all of them share.
  Not run in Altium yet.
- **467 through Altium: sent 2026-12-03 as pull request 518** (branch
  `fix/remove-a-missing-project-entry-through-altium`, `425d5dd`). An empty placeholder at the missing path,
  the project closed and opened through Altium, and the entry is an ordinary document the existing removal
  takes out; Python never opens the project file. 17 tests; full suite 11542 passed (one failure not ours: a
  generated bundle file absent from a fresh checkout). Run in Altium through the tool (AD 23.3.1, script
  `2026.12.02.1`, scratch project): a mistyped path refused with the project left open; one dead entry; a
  list of dead, real and unknown; the refusal for an unsaved sheet. Waiting for the maintainer.
- **Three pilot findings fixed and sent 2026-12-03** (all run in Altium on a combined build, AD 23.3.1, script
  `2026.12.02.1` plus the changes; full suite 11549 passed, the one failure is the generated bundle file):
  - **524, work lost by an export or a removal.** Reading what the saved project file lists loads a copy as a
    hidden project; closing that copy closed the open project's documents and dropped unsaved edits
    (`ProjectFileDocumentList` in `Project.pas`). Every `proj_remove_document` did it, and
    `proj_export_image` with `document_path` did it through its temporary OutJob. Shown by a probe a step at
    a time. Fix: the hidden project lets go of its documents before it is closed. After it: export, add,
    removal with save and rewrite all kept an unsaved sheet in front with its edits.
  - **525, a directive's parameter texts at the sheet origin.** Now 250 mil right of the directive and 50 mil
    up, further shown ones a row above each (`NewParamSet`, `NewParamSetFrom` in `Generic.pas`). Read back
    and seen in a print. `sch_add_directive` uses the same routines; not run on a wire.
  - **526, a tilde in a text frame.** Altium's own save writes it doubled and its own load gives none back
    (four frames measured). `sch_place_text_frame` now says so in its reply. Not checked: a tilde typed by
    hand in the editor.
- **Build with all four fixes** (518, 524, 525, 526 on upstream `1a597a6`): `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-g`,
  script project in its `scripts-3` folder (`scripts` and `scripts-2` are earlier probe states). Local branch
  `probe/combined` in the side checkout; `probe/snags` holds the probe command, never sent. This repo's
  `.mcp.json` points at `-g`. Whether the pilot works on `-g` or on plain `-e` is Stefan's call.
- **Taken upstream 2026-12-05 and 2026-12-06:** 518, 524, 525 and 526, all with our authorship (`248c525`,
  `0a64984`, `eb604b8`, `66d1da4`). The maintainer added to 518 a save of the project file before the close
  (an image export left it modified and Altium asked), and to 526 that AD 26.12 keeps the tilde where
  AD 23.3.1 drops it. Nothing of ours is open upstream.
- **Environment built 2026-12-10** from upstream main `a397864` (script `2026.12.09.2`, package `0.8.6.dev0`):
  `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-h`, one for this repo and the pilot both (`.mcp.json` here
  points at it; the pilot has a move note). Not run in Altium yet: the first ping is the next step. It
  replaces `-g` and `-e`; those and `-c`, `-d`, `-f` can go when Stefan says. New on that main beside our
  four: fab outputs and the hole check (issues 519, 520), a refusal of an item key the object tools do not
  read, every pad of a pin bound to its net, board fan-out and routing tools, and `proj_close` with save,
  `proj_save` and `proj_delete_variant` now saving every edited document. Open issues there still worth a
  look, not started: 523 (the loop dies silently after a long modal: our idle-outs), 367 (reads from saved
  files).
- **Pilot moved to `upstream-trial-h` 2026-12-11** (its ping: both sides `2026.12.09.2`). Upstream main is
  `2026.12.10.1` since (EasyEDA and rigid-flex bend lines only): no rebuild. Two findings from its third sheet:
  - **No route for a part whose datasheet prints no land pattern** (read in upstream main, not run): custom
    lands need `compared`, `drawing_numbers` and `drawing_dims` from a land-pattern page. Upstream's check is
    deliberate; the route is the operator's switch and an `unchecked` report, now in the skill. A second-source
    route would be a feature to agree with the maintainer first; not started.
  - **A refusal without a pointer** (read): `{mm, not_built}` put in `drawing_dims` is refused with "a drawing
    dimension needs from and to", with no word that it belongs in `drawing_numbers`. Sent 2026-12-11 as pull request 554 (Python only, 4 tests,
    full suite 11861 passed with the one known failure). Waiting for the maintainer.
- **2026-12-14:** 554 is in upstream main (`47198ed`). Upstream main is script `2026.12.12.1` (a late answer
  to a cancelled request is dropped, shorter tool listings, a paged catalog, DbLib variants, board renders):
  no rebuild yet, the build in use is still `upstream-trial-h` (`2026.12.09.2`). Two more pilot findings looked
  at with Altium, neither reproduced:
  - **ERC that did not see a floating net label and did not honour No-ERC markers.** On a one-sheet scratch
    project a floating label (on and off the sheet) and a marker were each reported by the next
    `proj_run_erc`, unsaved. On the pilot's own sheet, three days later, the same two warnings read
    `suppressed: true`. So the result in its session was stale; why is not found. `proj_force_recompile`
    saving a sheet with no edits (only pin unique ids changed in the file): read, not reproduced, open.
  - **`footprint_check_3d_model` reading mil as mm with real lists.** Not reproduced in-process on
    `2026.12.09.2` or on main (1 to 100 pads, courtyard and offsets, direct and through `tool_invoke`).
    The pilot is asked for the call exactly as sent.
- **Sent 2026-12-14, pull request 568: a deleted library symbol is no longer found.** The oldest open check.
  Reproduced on `2026.12.09.2`: only the symbol made last in a session came back after a delete, because the
  script kept its reference (`LastCreatedLibComponent`) and the drawing commands were handed it too. Fix: every
  removal for good forgets it first (`ForgetLibComponent` in `Main.pas`). Five source tests, lint clean, run in
  Altium on `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-i` (upstream main `2026.12.12.1` plus this fix).
  Also run there: `sch_add_directive` on a wire places its texts beside the directive (the open point of 525).
  The old environments `-c` to `-g` are deleted; `-h` (plain `2026.12.09.2`) and `-i` remain. Still not run:
  the `is_current` read, a layer read without focusing the library, the footprint check before placing, a
  chamfered land, touching pads of one net; they need a scratch footprint library.
- **Sent 2026-12-14 from the pilot's notes of that day** (all Python, none needing Altium to reproduce):
  - **569, lengths under the minimal toolset.** With `EDA_AGENT_TOOLSET=minimal` the server could not see the
    tools it does not list, so a call through `tool_invoke` had its arguments passed unconverted while the
    reply was converted. Seen as `footprint_check_3d_model` reading mil as mm; our 470 had fixed a second,
    smaller cause. Harmless for Altium tools in a mil session; `length_units: "mm"` on a mil tool would have
    sent mm as mils. Also skipped by the same cause: the refusal of an unknown argument, the out-of-reach check.
    Reproduced in-process with the pilot's exact call. Our own first test missed it by running the full toolset.
  - **570, a template part whose symbol has no pins** (fiducials) is previewed and drawn.
  - **571, a `drawing_dims` end written as an object** is refused naming `from_edge` / `to_edge`.
  - **572, a template's footprint is looked for on the symbol before anything is placed** (the preview passed
    it and the draw refused after placing 72 parts). Not run in Altium; the text says so.
  Looked at and not a defect: `app_close_document` with discard answering `discarded: false` for a schematic of
  an open project is what its description says (the project may hold the edit). Open, need Altium: an ERC that
  answers all zeros (the pilot's readings: Altium's own violation count -1), and what the pilot found behind
  it: Altium's compiled project did not take up sheets, ports and sheet symbols made through the bridge until
  the project was closed and opened (first item of the next Altium session, on a scratch hierarchy); `obj_delete`
  of a primitive type without a filter also deletes the primitives inside placed parts. Not started: the cathode's pin
  number in `lib_create_passive_symbol`; a pin table printed in a drawing's title area.
- **2026-12-17:** 554 and 568 are in upstream main; 569 to 572 open, no comment, merge cleanly. Main is script
  `2026.12.16.1`, 0.8.6 tagged: no rebuild until 569 is in. Fifteen more pilot findings taken. To fix, in order:
  - `sch_place_wires` and `sch_place_port` draw into a library symbol when a library is in front: the routines
    take the current document and do not check that it is a sheet (read; the pilot's library was saved with
    two wires and two ports in a symbol). Script change, needs Altium to test.
  - Wrong names answered without a hint: an unknown key in a `lib_add_pins` pin (`orientation` for `rotation`),
    an unknown filter operator (`<>`, answers 0 objects), an unknown component type name.
  - `sch_relink_components`: `all_sheets` fails on sheets without the parts, `dry_run` hides the new footprint.
  - `footprint_compare_drawing` draws ovals as rectangles and no holes; `lib_add_symbol_polygon` refuses the
    vertex form `obj_query` returns; `ePolygon` in a library scope; a template netlist that counts the pins of
    every display mode.
  - Needs Altium: which changes need the project reopened (new sheet, sheet symbol, ERC levels), with the ERC
    zeros. Features to agree first: the ERC connection matrix, several pins per terminal in `pin_map`.
- **Sent 2026-12-17, five Python-only fixes from that list:** 577 (a pin key `lib_add_pins` does not read), 578
  (a filter written with `<>` or `==`), 579 (polygon vertices as a query returns them, units converted too),
  580 (ovals, drills and slots in the drawing comparison), 581 (relink: dry run shows the new link, closed
  sheets named). Full suite on all open fixes together: 12068 passed.
- **2026-12-18: all nine open pull requests are in upstream main** (569 to 572, 577 to 581, "Merged into main
  with your authorship kept"), script `2026.12.18.1`. The minimal-toolset length fault is fixed from that
  version on.
- **2026-12-21: four more sent, all run in Altium 23.3.1 on a combined build** (upstream main `2026.12.21.1`
  plus the four; full suite 12171 passed, one failure the generated bundle file, one a key list the fourth
  branch extends):
  - **595, a layer's weight read only from Altium 24 on.** `pcb.layer_stack_manager` halted the script at
    `GetState_Weight` on 23.3.1, after `pcb_make_layer_stack` had written the stack. Below 24 the layer now
    says `weight_read: false`. Measured: the weight is the only member missing on 23.3.1; a four-layer stack
    builds and reads back in step.
  - **596, a sheet placement refused when a schematic library is in front.**
  - **597, only the pins of the display mode a placed part shows** (sheet pin read, pin map, shared pin
    test). `sch_draw_template` itself not run on a two-mode part.
  - **598, `lib_add_pins` takes `display_mode` per pin.** Found while building the test part: an alternate
    mode could get no pins through the bridge.
- **2026-12-21, later: three more sent.** 599 and 600 run in Altium 23.3.1 on the combined build of all six
  script changes (full suite 12187 passed, the one failure is the generated bundle file); 601 is Python only.
  - **599, the board origin in `pcb_board_options`** (`origin_x`, `origin_y`, absolute; read, set, read back;
    a library refused). Measured: Altium takes the write from a script, and a mm session converts. Also
    measured: most board tools take absolute positions and do not follow the origin (`pcb_place_via`,
    `obj_query`). Not checked: the origin after a save and reopen.
  - **600, `sch_place_components` names a library with unsaved edits** (`libraries_unsaved`): on 23.3.1 the
    part placed is the symbol as last saved.
  - **601, an unmapped menu path points to the click** (an item Altium builds at run time, such as one that
    names the project, is in no menu file).
- **Environments 2026-12-21:** `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-n` (main `2026.12.21.1` plus 595
  to 600) is loaded in Altium and this repo's `.mcp.json` points at it; the pilot is asked to move to it
  (Stefan, 2026-12-21). `-j`, `-k`, `-l`, `-m` deleted the same day with his yes. `-h` and `-i` go when the
  pilot has moved, on his word.
- **Pilot notes of 2026-12-17 and 2026-12-18, read:** board layout starts next. Asked for and not there
  upstream: options on Update From Libraries (graphics only, named types); removing an alternate footprint
  from placed parts (`lib_remove_model` does the library symbol). Not reproduced or read yet: "Project must
  be compiled first" from Update From Libraries after `proj_compile`; "Undeclared identifier: FileExists"
  seen when Altium closed after the loop had died (the name is used about 150 times in the scripts, so the
  line itself is unlikely). The two merged fixes that never ran in Altium (572, 581) are left to the pilot's
  next real use.
- **Pilot notes of 2026-12-21 (it runs on `-n`; first reads good: versions match, the layer stack manager
  reads its board in step, no crash):**
  - **After-sync pad check reports pins "without pad" that have pads.** Read in upstream main: `_after_sync`
    (`tools/project.py`) reads the board's pads with `pcb.get_pad_properties` and no arguments, and that read
    stops at 500 pads; every pin past the cap is listed as missing. Real, not fixed yet.
  - **A board update removes net classes made on the board, and the reply does not say so.** Read: the reply
    already carries `diff_pairs_removed`; nothing for net classes. Not fixed yet.
  - **No tool reads or sets the project's Comparator options** (find or ignore per difference kind). A new
    tool; upstream keeps project-file edits inside Altium, so the route has to be found first. Read
    2026-12-21: the class generation options go through `Project.DM_GetProjectClassGenerationOptions`, held
    in a Variant because the interface is not named in the script engine; nothing in upstream's scripts or
    our reference names a member for the difference levels. Finding one means probing names in Altium, where
    a wrong name halts the script. Not started.
  The first two are written: branches `fix/the-after-sync-pad-check-reads-every-pad` and, stacked on it,
  `fix/a-board-update-says-which-net-classes-it-removed`. Run on the pilot's board 2026-12-21 (below).
- **Environment 2026-12-21, night:** `upstream-trial-o` (main `2026.12.21.1` plus 595 to 601 and these two) is
  loaded in Altium and used by both repos; it replaces `-n`. `-h`, `-i` and `-n` can go on Stefan's word.
- **Pilot notes of 2026-12-22 (build `-o`; it now lays out its board):**
  - **Both sync fixes ran in Altium** on its board, two updates: 1184 pads read for 1169 pins, none "without
    pad"; no class removed and none reported. An update that does remove a class is covered by tests only.
  - Fixed, Python only, not run in Altium: a failed `lib_create_3d_model` deleted the old `.step`
    (`fix/a-failed-3d-model-keeps-the-old-file`); its text said mm where the session's unit is read, and the
    refusal of a misplaced `length_units` did not say where it goes (`fix/say-which-unit-a-drawn-model-is-in`);
    a footprint refresh did not repeat that parameters are lost
    (`fix/a-footprint-refresh-says-the-parameters-are-gone`); every unused pin was reported as a pad an update
    left without a net (`fix/an-unused-pin-is-not-an-unfinished-update`); a rule scope with a function Altium
    does not have was accepted and later blocked the bridge (`fix/a-rule-scope-names-a-function-altium-has`).
  - **Sent 2026-12-22 as 604 to 610:** 604 every pad read after a board update, 605 net classes removed are
    named (stacked on 604), 606 the old 3D model kept, 607 the drawn model's unit, 608 parameters lost by a
    footprint refresh, 609 unused pins, 610 the scope function. Full suite on all thirteen changes together:
    12224 passed, the one failure is the generated bundle file. 604 and 605 ran in Altium, the rest did not.
  - **Environment 2026-12-22:** `upstream-trial-p` (main `2026.12.22.1` plus 595 to 601 and 604 to 610) is built
    and not loaded yet; the pilot stays on `-o` until Stefan moves it. Not run in Altium.
  - Two more notes the same evening, not fixed yet: `pcb_set_text_visibility` hides names in the data while
    Altium keeps drawing them (`PCB_SetTextVisibility` writes `NameOn` and `CommentOn` without `BeginModify`:
    read, needs Altium; the only routine of its kind found in `PCB.pas` for part names);
    `pcb_place_polygon` with `pour: false` pours on 23.3.1 after the reply said it did not, and two of nine
    pours came out empty until a repour with `clean_first`.
  - Skill rule 6 was wrong from `2026.12.18.1` on (it said the package tools take mm; they read the session's
    unit) and is corrected. The tool texts of `package` and `spec_json` upstream need the same look as 607.
  - Open: `app_drive_dialogs` says finished while the same dialog is about to come again;
    `proj_get_declared_design_objects` lists no net classes from directives or blankets that do reach the
    board, and pairs with empty names; a new differential-pairs rule starts with 15 mil widths. The Comparator
    tool is no longer needed by the pilot (it defines its classes with directives): low priority.
- **Altium's own MCP server** (read 2026-12-17 in Altium's docs): early access, needs 26.5 and a paid add-on,
  schematic only, editing experimental and off by default. No replacement for this on 23.3.1.
- **Upstream moved on 2026-11-25** (main `a29d132`, script `2026.11.25.3`, still called 0.8.3): it now keeps
  its own record of unsaved documents by full path (our finding of a library reading as saved), finds a
  document by its own file (issue 398) and shortened its preamble (issue 451). The trial install is still the
  published `9b741b5`. Stefan, 2026-11-25: move, between sheets. A second environment is built beside the
  first (`%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-b`, main `a29d132` as it is, same workspace); the pilot
  runs two scratch tests there (lookup after a delete; the unsaved record after a copy). Saving stays
  switched on (Stefan, 2026-11-25). **The move was started on 2026-11-25 late evening:** Stefan stopped
  Altium to open the new script project; the pilot has a do-now note. Not yet confirmed by a ping: the
  pilot's reply note (ping, open documents, two test results) is the next thing to read.
- **Corrected 2026-11-25:** "the draw's save ignores the Saving switch" was wrong. The switch refuses
  `application.save_document` in the dispatcher, already in `9b741b5`; the pilot and I had read only the save
  routine. So the fix needed no script change and went out as 461. Read from source, not run in Altium.
- **Order for the one Altium (Stefan, 2026-12-22):** the pilot first, on the latest build. A second project that
  will draw its schematic through the bridge gets the latest build once the pilot has shown it is solid.
  Until then it prepares without Altium. "Solid" is proposed as: versions match, one board update with the
  expected pad counts, one save and reopen, and a day's work with no crash of the script.
- **Documents still to put right:** `README.md` and `AGENTS.md` describe the restricted bridge as the way in; this file's
  section Now is over 240 lines and mostly history. Decided by Stefan on 2026-12-12 and not done here: the private
  sibling's name and one product name go out of tracked files (138 lines in 29 files), history left as it is.
- **Skill, fourth revision 2026-12-22:** the board part is written ([LAYOUT.md](skills/altium-bridge/LAYOUT.md):
  gates, set-up, placement, rule check) and replaces `BOARD-PRACTICE.md`. Its **routing section is a workflow to
  test**; the pilot is asked to. It is installed for the user by a link from `~/.claude/skills/altium-bridge` to the
  folder here, so what is on disk in this checkout is what every session on this machine loads: keep `main`
  checked out here. Done the same day: the bridge traps moved here from the owner's know-how file
  ([TRAPS.md](skills/altium-bridge/TRAPS.md)), pointers in the hardware repos, and the workspace's own repo told.
- **The skill** ([skills/altium-bridge/SKILL.md](skills/altium-bridge/SKILL.md)): third revision
  2026-12-03, from the findings of the second sheet, which was drawn from it as its acceptance test
  (15 parts, two new library parts, 60 pins, 0 differences read from the saved file). The sheet half held;
  the revision adds what was missing (ping after long hand work, a pin table that is a picture, the 3D
  body's layer, `footprint_issues` absent when empty, pair blankets, a known case for ERC). The fixes of
  `2026.12.02.1` are marked as read, not run. Still a draft; board layout is not in it.
- **Next:** the first ping on `upstream-trial-h`. With
  Altium, in a break of the pilot (ask Stefan): the lookup that still finds a deleted symbol; the
  `is_current` read; a layer read that does not focus the library; a footprint check before anything is
  placed. Checked 2026-11-26 in the pilot's run log: the lengths-as-text defect (470) touched one call
  only, the first 3D check, which was repeated in mm; every footprint was built from a package in mm and
  read back exact.
- **Our own bridge:** runtime `selected-edits-20261125b` (scripts `2026.11.25.2`) built and used; branch
  `next-build` in both repos holds `2026.11.25.3`, source only. No new work on it until the trial is judged.
- **Undecided with Stefan:** the three private board names in tracked documents and whether the private
  sibling's name is private (section below); how much of the restricted layer is kept after the trial.
- Machine-local state (side checkouts, what is blocked, notes to other repos): `docs/handoffs/LOCAL-TODO.md`.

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
- [x] Brackets in footprint names (`0402[1005]`): client check in PLT-hw
      `shared_server.py`, with a test.
- [x] Runtime `selected-edits-20261125a` built 2026-11-25 with Altium closed (24 files,
      integrity check and tool list pass; nothing run in Altium).
- [x] Runtime started 2026-11-25; the pilot session's reads and the L1 apply ran on it.
- [x] W27 pin positions on `2026.11.25.1`: the library saved 2026-11-25 09:49 matches the plan, 5 of 5 symbols,
      60 pins, by position, length, side and name (PLT-hw `schlib_check.py` on the saved file, and its drawing
      looked at). Still owed from the pilot session: the look in Altium's editor, and W39 (bracketed footprint link).
- [x] Reply note left in the sending repo (2026-11-25).
- [x] Committed: this repo `e9c2af2`, PLT-hw `75556c7` (2026-11-25, not pushed).
- [x] The `Lib_AddPin` fix and lint rule sent upstream: salitronic/eda-agent pull request 452.
- [x] Upstream reviewed to 2026-11-23 (PLT-hw `tools/eda-agent/UPSTREAM-REVIEW-2026-11-25.md`): one port
      candidate, rule priorities kept and settable in `setup` (upstream `da31d29`), after phase 1.
- [x] Read how upstream reloads scripts: closing and reopening the script project recompiles, an Altium
      restart alone may not (2026-11-25, [design note](docs/DESIGN-development-runtime.md)).
- [ ] Prove D1-D5 of that note on a scratch project (one sitting, before phase 2 builds on it).

## Next (phase 1: qualify, no new ops)

The list is PLT-hw `tools/eda-agent/QUALIFY-TODO.md`. In this order:

- [ ] Refusal paths never run live: V5, V9, P9, W8, W30, W31.
- [ ] Part A leftovers on the board: W13, W7, W3 / W17, W4 / W16.
- [ ] Part B: W5, W12, W14, W15, W9-W11, W18-W26, W33-W37.
- [ ] Part C: W27 (failed 2026-11-25 on `2026.11.23.10`, see above), W28, W29.
- [ ] R2 (failed 2026-11-18): find out what failed, fix or record.
- [ ] Older open rows: setup S4-S8, U6, dialog press D1-D3, placement T2-T13 / T15.
- [ ] Mark the runtime qualified in `provenance.json`; move the pointer.

## Next build: read-only additions (after phase 1; no new write op)

Found 2026-11-25 while drawing boards from reads (PLT-hw `board_render.py`). The drawing is ready for each;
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
      `unit_stamps` (PLT-hw `script_stamps.py` is the client half).
- [x] On the same branch (2026-11-25, native half only): two options on the existing `libsymbol` writer, asked
      for by the pilot because its library's symbols have filled bodies and hide the labels of two-pin parts.
      `librect` text `fill/border` (colour integers; empty = not filled, as before) and a fourth `libpin` text
      field (`n` hides the name, `d` the designator); each is read back before the primitive goes on the symbol.
      Options on a built op, not a new op. Row W40.
- [x] Their client half (2026-11-25, PLT-hw branch `next-build`, a separate checkout so the running clients are
      untouched): `body_fill` with the two colours, `pin_labels` on the symbol, `show_name` /
      `show_designator` per pin, validation and tests. A plan without the options gives the same items as before.
- [x] `schlib_check.py` compares fill and label visibility in the saved file when the plan asks for them
      (2026-11-25, same branch). Which flag bit is the name and which the designator comes from the published
      file layout; row W40 confirms it in Altium.
- [x] The client half for the build (2026-11-25, PLT-hw branch `next-build`, 861 tests pass): the generator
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

The new guard `tests/test_no_private_words.py` (word list outside the repository; it skips where there is no
list) fails on this machine. Counts only, the names are not repeated here:

- [ ] Three board or project names in 10 tracked documents (the old TODO history, CURRENT-STATE, six
      proposals, the shutdown guide, the README). They have been public since those files were pushed.
- [ ] The private sibling repository's name in 29 tracked files (every path of the form `../<repo>/tools/...`).
- Stefan decides: rewrite the files (the names stay in git history unless the history is rewritten too, which
  breaks every clone and the upstream pull-request branch), and whether the sibling's name counts as private.
  Until decided the guard stays red here on purpose.

## Defects and questions found in the pilot

- [x] W27 (pin positions) and W39 (bracketed footprint name) passed in Altium on `2026.11.25.1` (2026-11-25;
      PLT-hw `QUALIFY-TODO.md`).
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
  - [x] An offline tool that imports a sibling failed under `python -I`: fixed in PLT-hw `schlib_check.py`.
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

- [ ] AGENTS.md "Current access policy": read-only, writes not authorized.
      Stefan's text to change.
- [ ] docs/CURRENT-STATE.md "In progress": one paragraph for fifteen builds;
      rewrite as a table at the end of phase 1.
- [ ] PLT-hw `BRIDGE.md` and `ACTIVE-RUNTIME.txt` name a 2026-10-02 runtime on
      the other workstation.

## Waiting on Stefan

See "Decisions that are Stefan's" in [ROADMAP.md](ROADMAP.md).
