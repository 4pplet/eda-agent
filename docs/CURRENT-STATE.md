# What runs today

Updated 2027-01-01. Only what is deployed and loaded; tasks are in [TODO.md](../TODO.md), order in [ROADMAP.md](../ROADMAP.md).
How to work with it: the skill [altium-bridge](../skills/altium-bridge/SKILL.md).

## Loaded in Altium

Upstream's own server, not our restricted bridge. One Altium (AD 23.3.1), one bridge, one session at a time. The pilot has it next, and moves to `-u` (note left 2027-01-01).

| What | Where |
|---|---|
| Build, loaded 2027-01-01 | `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial-u`: upstream's main `4c31f8ec`, script `2026.12.30.1`, plus 29 of our fixes |
| The build before it | `upstream-trial-q`: upstream's release 0.8.9, script `2026.12.26.3`, plus five of our fixes. The pilot's `.mcp.json` names it until the pilot moves |
| Script project | `scripts\Altium_API.PrjScr` in that folder, procedure `StartMCPServer` |
| Workspace (logs, requests, crash records) | `%LOCALAPPDATA%\PLT\eda-agent\upstream-trial\workspace`, shared by all builds |
| Used by | this repository and the pilot, through `.mcp.json` in each (git-ignored) |

**Known fault on `-q`, fixed in `-u`:** asking a rectangle for `LineStyle` stops the script; `sch_audit` and the group box tool ask by themselves. Leave them out
on `-q`.

## Loaded for the test day, and built

`upstream-trial-t`: upstream's main `4c31f8ec`, script `2026.12.30.1`, plus our 25 fixes, the one for `LineStyle` among them. Files compared, full suite
run. Loaded in Altium on 2027-01-01 for the test day, on a scratch project: no script stop ([TODO.md](../TODO.md), Now). One of its fixes, one pin on
two nets, over-reports; it is changed in `-u`. Plain upstream carries the same script version, so tell it by the folder and its `BUILD.json`.

`upstream-trial-v` (2027-01-02, not loaded yet): upstream's main `7b967ec1`, script `2027.01.02.4`, plus our two fixes left. Files compared, full suite run.
To be tested in Altium before both pilots start; if it fails they start on `-u`.

`upstream-trial-u` (2027-01-01, loaded that evening on the scratch project, its five tests passed): `-t` plus the two-nets change and four fixes for faults found on the test day. Files compared, full suite
run. Same script version, `2026.12.30.1`.

`upstream-trial-s`: `-t` with 21 of the fixes. Replaced by `-t`.

`upstream-trial-r`: upstream's main `88058420`, script `2026.12.29.1`, nothing of ours added. Files compared. It has the same `LineStyle` fault.
The builds before `-q` are deleted.

## Paused

Our restricted bridge: `scripts/altium/SelectedProject.pas`, the clients in hw-repo `tools/eda-agent`, and the runtimes under
`%LOCALAPPDATA%\PLT\eda-agent\shared`. Not used since 2026-11-25; what becomes of it waits on the trial's verdict. Its state, versions and
qualification log: [CURRENT-STATE-history-2026-12-29.md](CURRENT-STATE-history-2026-12-29.md). To start it again, read hw-repo `tools/eda-agent/BRIDGE.md` first.

## Four things that are not the same

The source here, an installed package, a build's folder, and the scripts Altium has loaded. Committing changes the first only. A build is never edited in
place: a new one gets a new folder.
