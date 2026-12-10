import os
import yaml
from collections import defaultdict

ROOT = "."

OBJECT_DIRS = [
    "authors",
    "works",
    "ideas",
    "motifs",
    "archetypes",
    "movements",
    "paths",
]

RELATIONS_DIR = "relations"

all_ids = set()
used_ids = set()

yaml_files = []

print("=" * 60)
print("ARCANA AUDIT")
print("=" * 60)

#
# Collect YAML files
#

for directory in OBJECT_DIRS + [RELATIONS_DIR]:
    if not os.path.exists(directory):
        continue

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".yaml"):
                yaml_files.append(os.path.join(root, file))

print(f"\nYAML files found: {len(yaml_files)}")

#
# Load objects
#

object_count = 0
relation_count = 0

for path in yaml_files:

    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)

    except Exception as e:
        print(f"\n[ERROR] Cannot read:")
        print(path)
        print(e)
        continue

    if not isinstance(data, dict):
        continue

    obj_id = data.get("id")

    if obj_id:
        all_ids.add(obj_id)
        object_count += 1

    rel_id = data.get("relation_id")

    if rel_id:
        relation_count += 1

print(f"\nObjects: {object_count}")
print(f"Relations: {relation_count}")

#
# Inspect references
#

REFERENCE_FIELDS = [
    "source",
    "target",
    "author_id",
]

LIST_REFERENCE_FIELDS = [
    "primary_ideas",
    "secondary_ideas",
    "primary_motifs",
    "secondary_motifs",
    "primary_archetypes",
    "secondary_archetypes",
    "related_ideas",
    "related_motifs",
    "related_archetypes",
    "common_works",
    "related_authors",
    "primary_paths",
    "secondary_paths",
    "key_works",
    "primary_movements",
    "secondary_movements",
]

missing_references = []

for path in yaml_files:

    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)

    except:
        continue

    if not isinstance(data, dict):
        continue

    #
    # Single refs
    #

    for field in REFERENCE_FIELDS:

        value = data.get(field)

        if isinstance(value, str):

            used_ids.add(value)

            if value not in all_ids:
                missing_references.append(
                    (path, field, value)
                )

    #
    # List refs
    #

    for field in LIST_REFERENCE_FIELDS:

        values = data.get(field)

        if not isinstance(values, list):
            continue

        for value in values:

            if not isinstance(value, str):
                continue

            used_ids.add(value)

            if value not in all_ids:
                missing_references.append(
                    (path, field, value)
                )

#
# Missing references
#

print("\n" + "=" * 60)
print("MISSING REFERENCES")
print("=" * 60)

if not missing_references:
    print("No missing references found.")

else:

    for file, field, value in missing_references:
        print()
        print("File :", file)
        print("Field:", field)
        print("Value:", value)

#
# Unused IDs
#

unused_ids = sorted(all_ids - used_ids)

print("\n" + "=" * 60)
print("UNUSED IDS")
print("=" * 60)

for item in unused_ids:
    print(item)

#
# Summary
#

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)

print(f"Defined IDs      : {len(all_ids)}")
print(f"Referenced IDs   : {len(used_ids)}")
print(f"Missing IDs      : {len(missing_references)}")
print(f"Unused IDs       : {len(unused_ids)}")

print("\nAudit finished.")