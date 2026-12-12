"""Split web-build/game.zip into parts under GitHub's 100 MB file limit.

Run after every web build:

    python tools/split_web_build.py

The script:
  * cuts web-build/game.zip into game.zip.partNN files of 90 MiB,
  * patches web-build/renpy-pre.js to join the parts into /game.zip,
  * writes the part list into web-build/index.html,
  * lists the parts instead of game.zip in web-build/pwa_catalog.json.

It is safe to run more than once.
"""

import json
import pathlib
import re
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEB = ROOT / "web-build"
ZIP = WEB / "game.zip"
CHUNK = 90 * 1024 * 1024

LOADER = '''    // SPLIT-GAMEZIP: game.zip ships as parts under GitHub's 100 MB file
    // limit. Join them into /game.zip in order.
    async function loadGameZip() {

        let parts = window.gameZipParts;

        if (!parts || !parts.length) {
            parts = [window.gameZipURL];
        }

        try {
            let f = FS.open('/game.zip', 'w');

            for (let i = 0; i < parts.length; i++) {

                let response = await fetch(parts[i]);

                if (!response.ok) {
                    reportError("Could not load " + parts[i] + ": " + response.status + " " + response.statusText);
                    return;
                }

                let len = parseInt(response.headers.get('Content-Length'), 10);
                if (Number.isNaN(len)) len = 0;
                gameZipSize += len;

                let reader = await response.body.getReader();

                while (true) {

                    let { done, value } = await reader.read();

                    if (done) {
                        break;
                    }

                    FS.write(f, value, 0, value.length);
                    gameZipDownloaded += value.length;

                    updateDownloadProgress();
                }
            }

            FS.close(f);

        } catch (e) {
            reportError("Could not download game.zip", e);
        }
    }

'''


def split_zip():
    if not ZIP.exists():
        print("game.zip is already split.")
        return

    size = ZIP.stat().st_size
    written = 0
    index = 0

    with ZIP.open("rb") as src:
        while True:
            data = src.read(CHUNK)
            if not data:
                break
            (WEB / ("game.zip.part%02d" % index)).write_bytes(data)
            written += len(data)
            index += 1
            print("wrote game.zip.part%02d (%d MB)" % (index - 1, len(data) // (1024 * 1024)))

    assert written == size, (written, size)
    ZIP.unlink()
    print("split %d MB into %d parts" % (size // (1024 * 1024), index))


def parts():
    return sorted(p.name for p in WEB.glob("game.zip.part*"))


def part_urls(version):
    # A new query string gives every build fresh URLs, so a browser or service
    # worker cannot mix old and new parts.
    return ["%s?v=%d" % (name, version) for name in parts()]


def patch_loader():
    path = WEB / "renpy-pre.js"
    text = path.read_text(encoding="utf-8")

    if "SPLIT-GAMEZIP" in text:
        print("renpy-pre.js is already patched.")
        return

    pattern = re.compile(
        r"    async function loadGameZip\(\) \{.*?\n    \}\n\n    function runLoadGameZip",
        re.S,
    )
    new_text, count = pattern.subn(LOADER + "    function runLoadGameZip", text, count=1)
    if count != 1:
        raise SystemExit("could not find loadGameZip() in renpy-pre.js")

    path.write_text(new_text, encoding="utf-8")
    print("patched renpy-pre.js")


def patch_index(version):
    path = WEB / "index.html"
    text = path.read_text(encoding="utf-8")

    names = part_urls(version)
    block = [
        "",
        "      // game.zip is split into parts under GitHub's 100 MB file limit.",
        "      // renpy-pre.js joins the parts into one archive.",
        "      window.gameZipParts = [",
    ]
    for i, name in enumerate(names):
        comma = "," if i < len(names) - 1 else ""
        block.append("        '%s'%s" % (name, comma))
    block.append("      ];")
    block_text = "\n".join(block)

    text = re.sub(
        r"\n\n?      // game\.zip is split.*?window\.gameZipParts = \[.*?\];",
        "",
        text,
        flags=re.S,
    )

    anchor = "      window.gameZipURL = 'game.zip';"
    if anchor not in text:
        raise SystemExit("could not find gameZipURL line in index.html")

    text = text.replace(anchor, anchor + block_text, 1)
    path.write_text(text, encoding="utf-8")
    print("wrote %d part names into index.html" % len(names))


def patch_catalog(version):
    path = WEB / "pwa_catalog.json"
    catalog = json.loads(path.read_text(encoding="utf-8"))

    files = [f for f in catalog["files"] if f != "game.zip" and not f.startswith("game.zip.part")]
    files = part_urls(version) + files
    catalog["files"] = files
    catalog["version"] = version

    path.write_text(json.dumps(catalog), encoding="utf-8")
    print("pwa_catalog.json lists %d parts, version %d" % (len(parts()), catalog["version"]))


def drop_build_zip():
    # The launcher also writes a full copy of the build to the project root.
    old = ROOT / "web-build.zip"
    if old.exists():
        old.unlink()
        print("deleted old web-build.zip")


def check():
    bad = []
    for p in sorted(WEB.rglob("*")):
        if p.is_file() and p.stat().st_size > 100 * 1024 * 1024:
            bad.append((p.relative_to(ROOT), p.stat().st_size))

    if bad:
        for p, size in bad:
            print("TOO BIG: %s (%d MB)" % (p, size // (1024 * 1024)))
        raise SystemExit(1)

    print("all files in web-build are 100 MB or less")


if __name__ == "__main__":
    version = int(time.time())
    split_zip()
    drop_build_zip()
    patch_loader()
    patch_index(version)
    patch_catalog(version)
    check()
