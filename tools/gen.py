#!/usr/bin/env python3
"""Write bucket/*.json from the table below (run after a release; the hashes are the entries of each release's
Ed25519-signed SHA256SUMS - verify the signature first). Scoop's own autoupdate reads SHA256SUMS too."""
import json, os
GH = "https://github.com/c0decave"
APPS = [
    # name, version, release file (64-bit), installed exe name or nested path, licence, description, env to switch the self-update off, sha256
    ("axross", "0.15.189", "axross-full-windows-x64.exe", "axross.exe", "Apache-2.0,GPL-3.0-only",
     "A multi-protocol file manager with a scripting surface and MCP server", "AXROSS_NO_UPDATE_CHECK",
     "ef00d7cbb584494ec0cc05256305f7ceb29a3b90f55ac9b6a057c9013a8ad93f"),
    ("axross-markdown", "0.17.5", "axross-markdown-$version-windows-x64.exe", "axross-markdown.exe", "Apache-2.0,GPL-3.0-only",
     "A Markdown viewer with an outline and themes - shown, never run", "AXROSS_MARKDOWN_NO_UPDATE_CHECK",
     "89a1b5bf496d16b24997a7e5731bcb690e6de8e9ee2cc3e5ead6a898380a6e27"),
    ("axross-amp", "0.17.5", "axross-amp-$version-windows-x64.exe", "axross-amp.exe", "Apache-2.0",
     "Music player with gapless playback, equalizer, visualizations and internet radio", "AXROSS_AMP_NO_UPDATE_CHECK",
     "6c3e67c578249709616ffde7153ea3040aad5ce3fd80cb61208a2410c63ec068"),
    ("axross-files-matrix", "0.2.2", "axross-files-matrix-$version-windows-x64.exe", "axross-files-matrix.exe", "Apache-2.0",
     "Your files as a 3D city you fly through, Matrix style, with real file access", "AXROSS_FILES_MATRIX_NO_UPDATE_CHECK",
     "4542eb85e9456aae9dd7465af8c231f357d093b68d895798af2d4f415e810e96"),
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
    if name in ("axross-amp", "axross-files-matrix"):
        m["suggest"] = {"vcredist": "extras/vcredist2022"}
    a = arch(ver); a["hash"] = sha
    m["architecture"] = {"64bit": a}
    exe_name = "axross-android-buddy.exe" if zipped else exe
    m["bin"] = exe_name
    m["shortcuts"] = [[exe_name, name]]
    if env: m["env_set"] = {env: "1"}
    m["checkver"] = {"github": f"{GH}/{name}"}
    au = {"url": f"{base}/{file}" + ("" if zipped else f"#/{exe}"), "hash": {"url": "$baseurl/SHA256SUMS"}}
    if zipped: au["extract_dir"] = exe
    m["autoupdate"] = {"architecture": {"64bit": au}}
    with open(os.path.join(here, "bucket", f"{name}.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(m, fh, indent=4); fh.write("\n")
    print(name, ver)
