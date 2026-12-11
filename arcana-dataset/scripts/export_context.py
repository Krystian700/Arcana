from pathlib import Path
import json
import zipfile
from datetime import datetime

#
# scripts/export_context.py
# dlatego idziemy poziom wyżej
#

ROOT = Path(__file__).resolve().parent.parent

EXPORT_DIR = ROOT / "exports"
EXPORT_DIR.mkdir(exist_ok=True)

ZIP_FILE = EXPORT_DIR / "context_snapshot.zip"

DATA_DIRS = [
    "authors",
    "works",
    "ideas",
    "motifs",
    "archetypes",
    "movements",
    "discovery-paths",
    "relations",
]

DOCS_DIR = ROOT / "docs"

manifest = {
    "generated_at": datetime.now().isoformat(),
    "dataset": {},
    "documents": [],
    "statistics": {}
}

all_yaml_files = []

#
# Dataset
#

for directory in DATA_DIRS:

    path = ROOT / directory

    if not path.exists():
        continue

    files = list(path.rglob("*.yaml"))

    manifest["dataset"][directory] = [
        str(f.relative_to(ROOT))
        for f in files
    ]

    all_yaml_files.extend(files)

#
# Documentation
#

if DOCS_DIR.exists():

    docs = list(DOCS_DIR.rglob("*.md"))

    manifest["documents"] = [
        str(f.relative_to(ROOT))
        for f in docs
    ]

#
# Statistics
#

manifest["statistics"] = {
    "yaml_count": len(all_yaml_files),
    "author_count": len(list((ROOT / "authors").glob("*.yaml"))) if (ROOT / "authors").exists() else 0,
    "work_count": len(list((ROOT / "works").glob("*.yaml"))) if (ROOT / "works").exists() else 0,
    "idea_count": len(list((ROOT / "ideas").glob("*.yaml"))) if (ROOT / "ideas").exists() else 0,
    "motif_count": len(list((ROOT / "motifs").glob("*.yaml"))) if (ROOT / "motifs").exists() else 0,
    "archetype_count": len(list((ROOT / "archetypes").glob("*.yaml"))) if (ROOT / "archetypes").exists() else 0,
    "relation_count": len(list((ROOT / "relations").glob("*.yaml"))) if (ROOT / "relations").exists() else 0,
}

#
# Manifest
#

manifest_file = EXPORT_DIR / "manifest.json"

with open(manifest_file, "w", encoding="utf-8") as f:
    json.dump(
        manifest,
        f,
        indent=2,
        ensure_ascii=False
    )

#
# ZIP
#

with zipfile.ZipFile(
    ZIP_FILE,
    "w",
    compression=zipfile.ZIP_DEFLATED
) as z:

    z.write(
        manifest_file,
        arcname="manifest.json"
    )

    #
    # YAML
    #

    for directory in DATA_DIRS:

        path = ROOT / directory

        if not path.exists():
            continue

        for file in path.rglob("*.yaml"):

            z.write(
                file,
                arcname=str(file.relative_to(ROOT))
            )

    #
    # DOCS
    #

    if DOCS_DIR.exists():

        for file in DOCS_DIR.rglob("*.md"):

            z.write(
                file,
                arcname=str(file.relative_to(ROOT))
            )

print("=" * 60)
print("ARCANA CONTEXT SNAPSHOT")
print("=" * 60)
print()

print("Repository:")
print(ROOT)

print()

print("ZIP:")
print(ZIP_FILE)

print()

for key, value in manifest["statistics"].items():
    print(f"{key}: {value}")

print()
print("DONE")