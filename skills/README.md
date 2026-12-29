# Skills

Client skill files that ship with eda-agent. `.claude/` is gitignored (it
holds local client state), so the canonical source lives here and you copy
what you need into your client.

## altium-bridge (this fork; not sent upstream)

Working on a live Altium project through upstream's server: [SKILL.md](altium-bridge/SKILL.md) (connect, who does what,
libraries, sheets, checks), [LAYOUT.md](altium-bridge/LAYOUT.md) (boards; its routing part is a workflow to test) and
[TRAPS.md](altium-bridge/TRAPS.md) (by tool). Used for the ten sheets and the board of one project.

`altium-bridge/tools/schdoc_netlist.py` reads the netlist out of a saved `.SchDoc` without Altium, compares it with a wanted
one, or writes a Protel netlist. It needs `olefile`.

`altium-bridge/tools/build_trial.py` makes a side-by-side build of the server from a clean checkout and compares every installed file with it. It does not
touch Altium or an `.mcp.json`; it prints the steps for the operator.

Install it once per machine as a link, so every session has it and an edit here is live (keep `main` checked out):

```
Windows:  New-Item -ItemType Junction -Path $env:USERPROFILE\.claude\skills\altium-bridge -Target <clone>\skills\altium-bridge
macOS:    ln -s <clone>/skills/altium-bridge ~/.claude/skills/altium-bridge
```

`tests/test_skill_names_real_tools.py` compares with the tools of this fork's own older source and fails for this skill.
Run it in a checkout of the server build in use to check the tool names (last done 2026-12-22: all exist).

## pcb-review (this fork; not sent upstream)

An independent review of a schematic, a placement or routing draft, or a board before it is ordered:
[pcb-review/SKILL.md](pcb-review/SKILL.md). Needs no running Altium. Installed the same way, as a link.

## pcb-order (this fork; not sent upstream)

From a routed board to an order that is placed and recorded: freeze, output files, parts and stock, order form, preview, what to keep.
[pcb-order/SKILL.md](pcb-order/SKILL.md). The scripts it names are in the private hardware repository; one command runs them for any board. Installed the same way, as a link.

## autodesign

Drives an autonomous spec-to-board PCB design run with the eda-agent MCP
server. See [autodesign/SKILL.md](autodesign/SKILL.md).

**Claude Code**: copy it into your project (or user) skills directory:

```bash
mkdir -p .claude/skills/autodesign
cp skills/autodesign/SKILL.md .claude/skills/autodesign/SKILL.md
```

Then `/autodesign` is available in that project.

**Other clients**: the same protocol is available without any skill file:
call the `design_autonomy_guide` tool, or invoke the `autonomous_design` MCP
prompt. Both need the design harness, which the Altium and EasyEDA backends
register and the KiCad backend does not.
See [../docs/AUTONOMOUS_DESIGN.md](../docs/AUTONOMOUS_DESIGN.md).
