# scoop-axross

[Scoop](https://scoop.sh) bucket for the axross tools (Windows x64): axross, axross-markdown, axross-amp,
axross-files-matrix, axross-android-buddy, axross-notepad and axross-printer (not yet tested on a real printer). Each manifest installs the official GitHub release file; the
sha256 is the file's entry in the release's Ed25519-signed `SHA256SUMS`.

```powershell
scoop bucket add axross https://github.com/c0decave/scoop-axross
scoop install axross/axross            # or axross-markdown, axross-amp, axross-files-matrix, axross-android-buddy,
                                       # axross-notepad, axross-printer
scoop update *                         # updates come from this bucket
```

axross-amp, axross-files-matrix, axross-notepad and axross-printer need the Microsoft Visual C++ runtime (`scoop install extras/vcredist2022`
if it is missing). The manifests switch the programs' own update check off (`*_NO_UPDATE_CHECK=1`; axross-notepad
and axross-printer recognise a Scoop install themselves): Scoop updates them. New versions: `tools/gen.py` (after checking the release's signed sums) or Scoop's `checkver`/`autoupdate`.
