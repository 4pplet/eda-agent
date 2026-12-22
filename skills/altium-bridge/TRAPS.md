# Traps, by tool

What surprised us when tools of this server were used on real libraries, sheets and boards. Look up the tool before its first
use in a session. Seen on Altium 23.3 and builds from `2026.12.09.2` to `2026.12.21.1`; faults tied to one build are in
[SKILL.md](SKILL.md) section 8, board tools in [LAYOUT.md](LAYOUT.md) section 8.

## Saving, closing, deleting

- `proj_force_recompile` saves: it saved every open sheet of the project. Commit first. The others are in SKILL.md section 4.
- `app_close_document` with `discard_changes` can answer `discarded: false` while the project still holds the edit: the next
  draw found the old parts "already on the sheet" though the file was empty.
- **`obj_delete` of a primitive type also deletes it inside placed parts.** Lines of a symbol went with the free lines. Give a
  filter, and compare the count with what you placed. To clear a sheet for a redraw: per type, `scope: doc:<path>`,
  `confirm_delete_all: true`.
- An empty filter is refused without `confirm_delete_all`.

## Queries and filters

- `a|b` in a filter is AND, not OR. One object: `Location.X=..|Location.Y=..`. Not-equal is `!=`.
- A sheet entry's `Location` read back stale after its sheet symbol was resized; the picture had it right.
- `ComponentKind` takes `standard`, `standard_no_bom`, `mechanical`, `graphical`, `net_tie_bom`, `net_tie_no_bom`, `jumper`.

## Compile and ERC

- **After structural edits (ports, sheet symbols, entries) the compiled project can stay as it was**, through every kind of
  recompile, until the project is closed and reopened. Until then ERC, `proj_get_hierarchy`, `proj_get_nets` and
  `proj_get_messages` answer empty or old. Not explained yet.
- A stale ERC shows in the suppressed count: know how many a clean run gives, and distrust a run that differs.
- After the reopen, `proj_get_nets` with no filter and a high limit is the best check of the whole design: compare with the
  intended netlist by which pins are joined, not only by net name.
- `proj_get_declared_design_objects` misses net classes from directives and blankets that do reach the board.

## Templates and drawing

- `sch_preview_template` is worth running every time: it caught a wire lying on a wire that our own check could not see.
- `sch_place_components` takes no `value`; set the comment with `sch_set_components_parameters`.
- `sch_place_port`: x, y is the left end, the width runs right, and only the axis is kept.
- `sch_place_sheet_entry` takes `distance_from_top` in mil.
- `sch_relink_components` needs the sheet open.
- `ShowNetName=False` on a power port hides a ground text that falls on the next row's wire.

## Symbols

- `lib_create_ic_symbol` can misread a pin table printed inside a drawing, and has nothing to check for a part whose drawing
  has none (a connector, a buzzer). The operator switches the check off for that one build.
- `lib_create_passive_symbol`: diode, zener and TVS drawings have the cathode bar at pin 2. Renumber when the footprint has
  the cathode at pad 1. A transistor takes a `pin_map` with one pin per terminal; add the rest as pins stacked on the same end.
- The same pinout as a proven part: `lib_copy_component`, check the pins against the new datasheet, replace the footprint
  model. It keeps the house style, and opens libraries that are not open.
- Redrawing a body in place: in a `lib_component:NAME` scope the polygon type is `sch_polygon`. `grid: 0` for points off the
  grid, after `lib_set_current_component`.
- Dropping an alternate display mode: `lib_set_symbol_parts` with `display_mode_count: 1`. Check first that no placed part
  shows it, and read the remaining pins afterwards.
- A generic symbol must not carry one part's order data: a placed part that is never stamped keeps it, and the order gets
  the wrong part.

## Footprints

- **The unit first:** SKILL.md section 3 rule 6.
- The id from `footprint_compare_drawing` goes inside `package`, as `compared`.
- Custom lands come out as rounded rectangles unless each pad carries `shape: "rect"`. A slotted hole is `hole` plus
  `hole_length`, `shape: "oval"`.
- In the dimensions: a number that is not built is `{mm, not_built: "<what it measures>"}`; a pin with several lands is
  `11#1`, `11#2`; from the body's edge to a pin is `{from: BODY, from_edge: far, to_edge: centre}`.
- No land pattern in the datasheet: look twice (the maker may publish it in a separate package document), then give the IPC
  package family with min, nominal and max from the outline and let it calculate. Never a terminal plus a guess.
- **A check switched off for one part is still off the next day.** Read `unchecked` in every build's reply; what was built with a
  check off by accident is built again.

## 3D bodies

- `lib_create_3d_model` needs a solid with the role `body` or `ceramic` that spans the package, or the size check measures the
  leads. It needs `drawing.height`, `[0, max]` when only a maximum is printed. A bore is a `cylinder` with `role: "cut"` and
  `cut_from`. Parts below the board take a negative `z0`.
- Bodies land on Mechanical 1: move them with `lib_move_bodies_to_layer`.
- `lib_set_3d_body` with no change given is a read. Read what a footprint carries before adding: one had another maker's part.

## Dialogs

- Update From Libraries starts on "fully replace" with every type ticked, which would replace parameters and models of every
  part. Graphics only: "Replace selected attributes", and only the redrawn types. It also moves the designator and comment
  of every updated part to the default place: read hand-placed ones first and put them back.
- `app_drive_dialogs` can report finished while the same dialog is about to come again. Look once more before the next call.
