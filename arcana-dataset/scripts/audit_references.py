#!/usr/bin/env python3

import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(".")

ID_PATTERN = re.compile(
    r"\b("
    r"author_[a-z0-9_]+|"
    r"work_[a-z0-9_]+|"
    r"idea_[a-z0-9_]+|"
    r"motif_[a-z0-9_]+|"
    r"archetype_[a-z0-9_]+|"
    r"movement_[a-z0-9_]+|"
    r"universe_[a-z0-9_]+|"
    r"path_[a-z0-9_]+|"
    r"location_[a-z0-9_]+|"
    r"organization_[a-z0-9_]+|"
    r"deity_[a-z0-9_]+"
    r")\b"
)

IGNORE_IDS = {
    "author_id",
    "work_id",
    "idea_id",
    "work_type",
    "path_objectives",
}

defined_ids = {}
references = defaultdict(list)

yaml_files = list(ROOT.rglob("*.yaml"))

for file in yaml_files:

    text = file.read_text(encoding="utf-8")

    match = re.search(
        r"^id:\s*([a-zA-Z0-9_]+)",
        text,
        re.MULTILINE
    )

    if match:
        obj_id = match.group(1)
        defined_ids[obj_id] = str(file)

for file in yaml_files:

    text = file.read_text(encoding="utf-8")

    local_id = None

    match = re.search(
        r"^id:\s*([a-zA-Z0-9_]+)",
        text,
        re.MULTILINE
    )

    if match:
        local_id = match.group(1)

    refs = ID_PATTERN.findall(text)

    for ref in refs:

        if ref == local_id:
            continue

        if ref in IGNORE_IDS:
            continue

        references[ref].append(str(file))

print("=" * 80)
print("ARCANA DATASET REFERENCE AUDIT")
print("=" * 80)

missing = []

for ref in sorted(references):

    if ref not in defined_ids:

        missing.append(ref)

        print()
        print(f"❌ MISSING: {ref}")

        for src in references[ref]:
            print(f"   referenced by: {src}")

unused = []

for obj_id in sorted(defined_ids):

    if obj_id not in references:
        unused.append(obj_id)

print()
print("=" * 80)
print("SUMMARY")
print("=" * 80)

print()
print(f"Defined IDs: {len(defined_ids)}")
print(f"Referenced IDs: {len(references)}")
print(f"Missing IDs: {len(missing)}")
print(f"Unused IDs: {len(unused)}")

if unused:

    print()
    print("⚠ ORPHANED OBJECTS")

    for obj_id in unused:
        print(f"   {obj_id}")

print()
print("DONE")