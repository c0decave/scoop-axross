#!/usr/bin/env python3
"""Write bucket/*.json from the table below (run after a release; the hashes are the entries of each release's
Ed25519-signed SHA256SUMS - verify the signature first). Scoop's own autoupdate reads SHA256SUMS too."""
import json, os
GH = "https://github.com/c0decave"
APPS = [
    # name, version, release file (64-bit), installed exe name or nested path, licence, description, env to switch the self-update off, sha256
    ("axross", "0.15.191", "axross-full-windows-x64.exe", "axross.exe", "Apache-2.0,GPL-3.0-only",
     "A multi-protocol file manager with a scripting surface and MCP server", "AXROSS_NO_UPDATE_CHECK",
     "1f8a3b001aa1774ecfefdde76cf55469a3f54a4b04664e698a5bd70e609f24db"),
    ("axross-markdown", "0.17.7", "axross-markdown-$version-windows-x64.exe", "axross-markdown.exe", "Apache-2.0,GPL-3.0-only",
     "A Markdown viewer with an outline and themes - shown, never run", "AXROSS_MARKDOWN_NO_UPDATE_CHECK",
     "dce83bd6f4edee0538895d30514fc300e1270deb9f49173b4fa8003aecd09482"),
    ("axross-amp", "0.18.0", "axross-amp-$version-windows-x64.exe", "axross-amp.exe", "Apache-2.0",
     "Music player with gapless playback, equalizer, visualizations and internet radio", "AXROSS_AMP_NO_UPDATE_CHECK",
     "d8bf05d29331cb99b6cda8a0107c22ffba0c749608df20f1aa3de9e5c49de925"),
    ("axross-files-matrix", "0.2.3", "axross-files-matrix-$version-windows-x64.exe", "axross-files-matrix.exe", "Apache-2.0",
     "Your files as a 3D city you fly through, Matrix style, with real file access", "AXROSS_FILES_MATRIX_NO_UPDATE_CHECK",
     "cac57d54ab4ca1e26392763cfc107b8ea33d8bad98ba68b7c97b2b7c84491b52"),
    ("axross-notepad", "0.1.1", "axross-notepad-$version-windows-x64.exe", "axross-notepad.exe", "Apache-2.0",
     "Text editor with tabs, syntax highlighting and huge files", None,
     "d66e9e95fe4fb9f58b222660a4cfb91007540e9fed32ee0596369807f8fe8de7"),
    ("axross-printer", "0.1.1", "axross-printer-$version-windows-x64.zip",
     "axross-printer-$version-windows-x64", "Apache-2.0",
     "Print directly to network and USB printers, without the Windows spooler (not yet tested on a real printer)",
     None,
     "57830359c8bbb4f7c99f3a1416f5297d5861bcce1496be89a1e7b241b884362c"),
    ("axross-android-buddy", "0.3.0", "axross-android-buddy-$version-windows-x64.zip",
     "axross-android-buddy-$version-windows-x64", "Apache-2.0",
     "Full control of an Android phone from the desktop over USB or Wi-Fi debugging", None,
     "4d68bcbefcbe6ef58e97b0e79316a5148a72de137393817215a4f01235692881"),
]
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name, ver, file, exe, lic, desc, env, sha in APPS:
    base = f"{GH}/{name}/releases/download/v$version"
    zipped = file.endswith(".zip")
    def arch(v):
        f = file.replace("$version", v)
        u = f"{base.replace('$version', v)}/{f}" + ("" if zipped else f"#/{exe}")
        d = {"url": u}
        if zipped: d["extract_dir"] = exe.replace("$version", v)
        return d
    m = {"version": ver, "description": desc, "homepage": f"{GH}/{name}",
         "license": {"identifier": lic, "url": f"{GH}/{name}/blob/v{ver}/LICENSE"}}
    if name in ("axross-amp", "axross-files-matrix", "axross-notepad", "axross-printer"):
        m["suggest"] = {"vcredist": "extras/vcredist2022"}
    a = arch(ver); a["hash"] = sha
    m["architecture"] = {"64bit": a}
    # a zip: the programs inside it (axross-printer has two: the command line and the window)
    programs = [f"{name}.exe"] + (["axross-printer-gui.exe"] if name == "axross-printer" else [])
    m["bin"] = exe if not zipped else (programs if len(programs) > 1 else programs[0])
    m["shortcuts"] = [[exe if not zipped else programs[-1], name]]
    if env: m["env_set"] = {env: "1"}
    m["checkver"] = {"github": f"{GH}/{name}"}
    au = {"url": f"{base}/{file}" + ("" if zipped else f"#/{exe}"), "hash": {"url": "$baseurl/SHA256SUMS"}}
    if zipped: au["extract_dir"] = exe
    m["autoupdate"] = {"architecture": {"64bit": au}}
    with open(os.path.join(here, "bucket", f"{name}.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(m, fh, indent=4); fh.write("\n")
    print(name, ver)
