# Security and release verification

Read My Mind is a portable set of agent instructions and reference assets. The skill distribution contains Markdown, optional Codex YAML interface metadata, a plain-text MIT license notice, four HTML atlas interfaces with local assets, and original PNG artwork. Installing the skill consists of placing its directory in the appropriate skills location.

## Source review

- The skill package has no executable installer, package-manager manifest, or runtime dependency installation script. The MIT notice and metadata are text files.
- The four local HTML atlases use embedded scripts and local artwork. The source checks inspect them for external scripts, external resources, common network APIs, persistent browser storage, executable code evaluation, frames, and forms.
- The UI atlas has an optional, user-triggered clipboard action that copies the visible style phrase. Its examples are static interface specimens with an interactive inspector.
- The game artwork consists of original AI-generated reference images. Their C2PA provenance data is preserved. The HUD specimens and illustrated terminology diagrams are original schematic visualizations, with no external image sources at runtime.
- The agent instructions may use available tools, inspect the current project, or consult user-approved historical context according to the host's permissions. Review the instructions and the host's tool-access controls before use.

## Reproduce the static checks

Run the standard-library Python validator from the repository root. It reads the skill files and, when supplied, the release archive.

```sh
python tools/validate_release.py
python tools/validate_release.py --zip path/to/read-my-mind.zip
```

The validator checks the skill name and description, expected files, allowed file types, local Markdown references and path containment, PNG chunk integrity and art-board dimensions, obvious atlas source patterns, ZIP integrity, exact file matches and the archive SHA-256 checksum. A failed check exits with a nonzero status. The source audit uses limited, deliberately transparent checks and has the finite coverage of structural inspection and pattern matching.

## Antivirus verification

**Completed. Microsoft Defender reported no threats detected in the scanned release scope.**

| Field | Verified value |
|---|---|
| Release artifact and version | `read-my-mind.zip`, v2.2.0 |
| ZIP SHA-256 | `52a8008d428c7ae14ee631d094ef9e69fcaf9223bfad3afe0f394f43d8418cd4` |
| Scan scope | Extracted skill, downloadable ZIP and standalone HTML atlases and checksum file, repository brand/screenshot images |
| Scanner / engine version | Microsoft Defender Antivirus 4.18.26110.10, engine 1.1.26110.10 |
| Antivirus signature version | 1.467.100.0 |
| Scan completion time (UTC) | 2026-12-21 07:55:59 UTC |
| Result | Three completed custom scans, each exit code 0 and explicit output `found no threats` |

Defender was enabled with real-time protection active at scan time. The scan used the official `MpCmdRun.exe` custom-scan command and `-DisableRemediation` for the targeted verification so it would report detections without altering the release candidate. Microsoft documents that this mode scans archives and reports any detections in command output. [Command-line scan options](https://learn.microsoft.com/en-us/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)

The release [`SHA256SUMS.txt`](https://github.com/Bh0ps/read-my-mind/releases/latest/download/SHA256SUMS.txt) provides exact hashes for these downloadable artifacts:

```text
52a8008d428c7ae14ee631d094ef9e69fcaf9223bfad3afe0f394f43d8418cd4  read-my-mind.zip
63470be80cb19dfad5433031a5349951c67c99dd853c4be99c81b504d1447514  game-art-style-atlas.html
38283f9e08ea349c9427c3ff9cd141454370c9324573c657b46315d7ea3e0395  ui-style-atlas.html
ce6b47fef8a5d959ef9b09af2bd0e62c10a5ba0294db3afec6cc961a2172e884  game-hud-atlas.html
dc66cc8ed308c8b58d266d36f09373711c47a56f940ab9e9fa265b173e977211  visual-terminology-atlas.html
```

Source verification: 278 allowed skill files, 417 resolved local Markdown references, 253 PNGs (including 5 art boards preserving provenance metadata), 4 HTML atlas source checks, ZIP CRC integrity and byte-for-byte match. The local skill installation was checked against the exact release archive and passed Codex skill validation and discovery. The 19.5 MB ZIP was checked against the documented Claude custom-skill packaging size and format; live Claude runtime testing remains outstanding. The Python validator is a separate, readable, optional maintainer tool; the skill does not require running it. The antivirus scan and static checks provide point-in-time evidence for these files. Assess agent instructions, permissions and external tools directly for any task involving private or consequential data.

For a reproducible Windows check, use Microsoft Defender against the exact copy of the release archive and the corresponding extracted skill directory. Confirm that the scan completes and review findings associated with that scan's scope and time. Report the exact result, including a failed or incomplete scan if applicable. Publish only the relevant scan summary, without workstation identifiers, local account paths, or unrelated threat history.

Example commands for the archive, substituting its local path:

```powershell
$releasePath = (Resolve-Path -LiteralPath 'path/to/read-my-mind.zip').Path
Get-FileHash -LiteralPath $releasePath -Algorithm SHA256
Get-MpComputerStatus | Select-Object AMEngineVersion, AMProductVersion, AntivirusSignatureVersion, AntivirusSignatureLastUpdated, AntivirusEnabled
Start-MpScan -ScanType CustomScan -ScanPath $releasePath
```

Review relevant completion events and findings using the Windows Security interface or Defender's threat-detection records. A scanner result applies to the exact scanned artifact, engine and signature state at the recorded time. Every revised distribution should be verified again.

Official references: [Microsoft Defender custom scan](https://learn.microsoft.com/en-us/powershell/module/defender/start-mpscan), [Defender engine and signature status](https://learn.microsoft.com/en-us/powershell/module/defender/get-mpcomputerstatus), [Defender threat detection records](https://learn.microsoft.com/en-us/powershell/module/defender/get-mpthreatdetection).
