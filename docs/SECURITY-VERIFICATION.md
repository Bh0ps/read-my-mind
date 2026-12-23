# Security and release verification

**Read My Mind v2.3.4** · [Download the skill ZIP](https://github.com/Bh0ps/read-my-mind/releases/download/v2.3.4/read-my-mind.zip) · [Release checksums](https://github.com/Bh0ps/read-my-mind/releases/download/v2.3.4/SHA256SUMS.txt)

Microsoft Defender reported **no threats** in four completed custom scans. This is a point-in-time result for specific files and definitions. Neither a scan nor a checksum guarantees safety. Review [the instructions](../read-my-mind/SKILL.md), relevant references, your agent’s permissions and any tools you enable.

## What was scanned

| Evidence | Value |
|---|---|
| Release ZIP | `read-my-mind.zip` · 31,381,699 bytes |
| SHA-256 | `8d643ac7ef27ee8c5fc51b7329b016c038ca57b90681bbf9f4b46c50efb4a64e` |
| Custom scan 1 | Source skill folder · 312 files |
| Custom scan 2 | Release folder · ZIP, six standalone HTML downloads and SHA256SUMS.txt |
| Custom scan 3 | Repository artwork and screenshot folder · `docs/images` |
| Custom scan 4 | Production lab source and media folder · `docs/studio` |
| Completion | 23 December 2026, 11:55:09 UTC |
| Microsoft Defender Antivirus | Product 4.18.26110.10 · engine 1.1.26110.10 |
| Signature | 1.467.133.0 |
| Protection state | Antivirus and real-time protection enabled |
| Observed result | Each custom scan returned exit code 0 and the message `found no threats` |

These checks used the [Microsoft Defender command-line scanner](https://learn.microsoft.com/en-us/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) in custom file mode with `-DisableRemediation`. For these four scans the scanner reported findings without altering files. No system protection was turned off. This is a maintainer report, independent of GitHub hosting. No third-party certification, signing or external sample submission is claimed.

## What runs

- Installing means placing an ordinary directory in the host’s skills location. The ZIP includes Markdown, a text license, one optional YAML interface file, PNG and JPEG illustrations and five local HTML tools with embedded WebP photography in the UI atlas. It has no executable installer, binary program, model weights or required package-manager step.
- The HTML tools contain inline JavaScript. They use local or embedded resources. The UI style inspector lets you choose to copy a visible phrase. The separate production lab plays embedded video and audio with local browser controls. Automated browser checks of these examples observed no remote media or script requests.
- The agent can consult examples or use tools allowed by its host. The instructions cannot grant access, turn on cross-project history or obtain credentials. A capable host can still perform consequential work. Grant only the access needed for the task.
- The public repository also contains documentation, screenshots, example media and Python verification utilities. These remain outside the installed skill. External links lead to independent sites whose content and terms can change.

## Check the downloaded file

Compare with the digest above or [the release manifest](https://github.com/Bh0ps/read-my-mind/releases/download/v2.3.4/SHA256SUMS.txt). Use a trusted copy of the expected hash. A match establishes byte equality with that copy. It does not authenticate the publisher.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\read-my-mind.zip
```

```sh
# Linux
sha256sum read-my-mind.zip
# macOS
shasum -a 256 read-my-mind.zip
```

You can scan the ZIP and extracted folder with your own updated antivirus before enabling the skill.

## Reproduce the checks

Use a checkout at tag `v2.3.4`. From the repository root, run these optional maintainer tools with Python 3.11 or later. They use the standard library. Point the last command at a folder containing all eight release assets with their original file names.

```sh
python tools/validate_release.py
python tools/validate_release.py --zip path/to/read-my-mind.zip
python tools/validate_release.py --downloads path/to/downloads
```

To build a fresh set locally, use an empty output folder.

```sh
python tools/build_release.py --output-dir dist
python tools/validate_release.py --downloads dist
```

The validator checks package structure, local Markdown targets and containment, PNG checksums, JPEG dimensions, the expected comparison sets, common external or dynamic browser behavior, ZIP paths and every file against source. For the standalone tools it compares the embedded gallery assets, every lab media file, expected voice metadata and the manifest. Pattern matching and automated interaction tests have limited coverage. The validator does not run an antivirus or open third-party links.

The 33,517,720-byte extracted skill matched the ZIP and the installed copy. Compression can vary between Python or zlib versions. See the [evaluation record](V2.3-EVALUATION.md) for behavioral and browser checks, including known limitations.

## Release digests

```text
8d643ac7ef27ee8c5fc51b7329b016c038ca57b90681bbf9f4b46c50efb4a64e  read-my-mind.zip
b64eef39e3825c59d4ccc27b8fedbba33c7001d75a892cb205cbd36fcf5f5f32  game-art-style-atlas.html
ec445ca2a074d4c0d452f9a5085c8746b418fa6508073e6f66aeb1f8518b0133  ui-style-atlas.html
06b4b89c274d58755543421506b66610f30a3ca0c18e7337187d7cec7bfe1f89  game-hud-atlas.html
e32f7ba36a107a4a7abd24185a6e9eeb829b1ebfa9b578b7176498659f41cf8c  visual-terminology-atlas.html
bb89c8847e251f82a0763b8f1d8b92834f57250d80a2006e3c4e1323ff66c4fa  design-clinic.html
6d0acb27006e0b948e38f3e5d35b69b42ce925910ec8c976199f90b6791baead  production-lab.html
```
