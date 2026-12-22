# TODO history: section Now, 2026-11-25 to 2026-12-22

Moved out of [TODO.md](TODO.md) on 2026-12-22, unchanged. Evidence, not a task list: what was found, fixed and sent upstream, build by
build. The older history is in [TODO-history-2026-11-25.md](TODO-history-2026-11-25.md).

## The section as it stood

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

