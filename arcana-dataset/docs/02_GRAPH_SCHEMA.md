# Graph Schema v1.1

Status: Stable

Version: 1.1

Last Updated: 2026-12-06

---

# Purpose

Arcana Graph Schema defines the ontology used by Arcana Knowledge Graph.

The schema exists to model:

- authors
- literary works
- ideas
- motifs
- archetypes
- literary movements
- discovery paths
- semantic relationships

The schema is optimized for:

- knowledge discovery
- semantic navigation
- Literary DNA generation
- recommendation systems
- relationship exploration

---

# Design Principles

## Discovery First

Arcana prioritizes discovery over cataloging.

---

## Relations Matter

Relations are first-class citizens.

A relationship may contain as much knowledge as an object.

---

## Semantics Over Metadata

Ideas, motifs and archetypes have higher value than bibliographic metadata.

---

## Curated Knowledge

Arcana stores interpretative knowledge.

Not only facts.

---

## Literary DNA Is Emergent

Literary DNA emerges from graph exploration.

It is never manually assigned.

---

# Global Fields

Most node types share the following fields:

```yaml
id

type

influence_score

version

created_at

updated_at
```

---

# Enumerations

## Discovery Difficulty

```text
BEGINNER

INTERMEDIATE

ADVANCED

EXPERT
```

---

## Confidence

```text
CONFIRMED

PROBABLE

SPECULATIVE
```

---

## Importance

```text
CORE

IMPORTANT

SUPPORTING
```

---

# AUTHOR

Represents a literary author.

---

## Schema

```yaml
id

type: AUTHOR

name

birth_year

death_year

country

summary

primary_ideas
secondary_ideas

primary_archetypes
secondary_archetypes

key_works

primary_movements
secondary_movements

tags

importance_notes

influence_score

discovery_difficulty

version

created_at

updated_at
```

---

## Example

```yaml
id: author_edgar_allan_poe
```

---

# WORK

Represents a literary work.

---

## Important Rule

WORK no longer contains:

```yaml
primary_archetype

secondary_archetypes
```

All archetypes are represented as relations.

---

## Schema

```yaml
id

type: WORK

title

author_id

year

work_type

public_domain

reading_time_minutes

summary

influence_score

discovery_difficulty

primary_ideas
secondary_ideas

primary_motifs
secondary_motifs

primary_universes

primary_locations

related_paths

importance_notes

version

created_at

updated_at
```

---

## Work Types

```text
SHORT_STORY

NOVEL

NOVELLA

POEM

ESSAY

PLAY
```

---

# IDEA

Represents an abstract literary concept.

---

## Schema

```yaml
id

type: IDEA

name

core_definition

historical_note

primary_authors

secondary_authors

primary_paths

secondary_paths

related_ideas

related_motifs

related_archetypes

importance_notes

influence_score

discovery_difficulty

version

created_at

updated_at
```

---

## Examples

```text
Madness

Forbidden Knowledge

Hidden Truth

Unknown World

Cosmic Indifference
```

---

# MOTIF

Represents a recurring narrative element.

---

## Schema

```yaml
id

type: MOTIF

name

description

parent_ideas

common_works

related_archetypes

common_authors

influence_score

discovery_difficulty

importance_notes

version

created_at

updated_at
```

---

## Examples

```text
Forbidden Book

Unreliable Narrator

Journey Into Unknown

Family Decay
```

---

# NARRATIVE_ARCHETYPE

Represents a recurring narrative role.

---

## Schema

```yaml
id

type: NARRATIVE_ARCHETYPE

name

description

related_ideas

common_motifs

representative_authors

secondary_authors

representative_works

primary_paths

importance_notes

influence_score

version

created_at

updated_at
```

---

## Examples

```text
Seeker Of Forbidden Truth

Lonely Explorer

Mad Scholar

Unreliable Observer
```

---

# MOVEMENT

Represents a literary movement.

---

## Schema

```yaml
id

type: MOVEMENT

name

description

timeline

primary_authors

secondary_authors

representative_works

influence_score

importance_notes

version

created_at

updated_at
```

---

## Examples

```text
Gothic Horror

Weird Fiction
```

---

# DISCOVERY_PATH

Represents a curated learning and exploration path.

---

## Schema

```yaml
id

type: DISCOVERY_PATH

name

description

difficulty

estimated_hours

main_ideas

supporting_ideas

main_archetypes

core_motifs

nodes

key_works

importance_notes

version

created_at

updated_at
```

---

## Examples

```text
Birth Of Cosmic Horror

History Of Forbidden Knowledge

Road To Lovecraft

Dreamlands
```

---

# UNIVERSE

Represents a fictional setting.

---

## Schema

```yaml
id

type: UNIVERSE

name

description

associated_authors

associated_works

influence_score

version
```

---

# CHARACTER

Represents a fictional character.

---

## Schema

```yaml
id

type: CHARACTER

name

description

associated_universe

influence_score
```

---

# LOCATION

Represents a fictional location.

---

## Schema

```yaml
id

type: LOCATION

name

description

associated_universe

influence_score
```

---

# ORGANIZATION

Represents a fictional group or organization.

---

## Schema

```yaml
id

type: ORGANIZATION

name

description

associated_universe

influence_score
```

---

# DEITY

Represents a supernatural entity.

---

## Schema

```yaml
id

type: DEITY

name

description

associated_universe

influence_score
```

---

# RELATION MODEL

Relations are first-class graph objects.

---

## Relation Schema

```yaml
relation_id

source

target

relation_type

weight

confidence

importance

sources

curator_comment

version

created_at

updated_at
```

---

# Relation Types

## AUTHOR → AUTHOR

```text
INFLUENCED
```

---

## AUTHOR → WORK

```text
CREATED
```

---

## AUTHOR → IDEA

```text
EMBODIES
```

---

## WORK → IDEA

```text
EMBODIES
```

---

## WORK → MOTIF

```text
USES_MOTIF
```

---

## WORK → ARCHETYPE

```text
INSTANCE_OF_ARCHETYPE
```

---

## IDEA → MOTIF

```text
EXPRESSED_BY
```

---

## IDEA → ARCHETYPE

```text
EXPRESSED_BY
```

---

# Architecture Rules

## Rule 1

If a relationship needs:

```yaml
weight

confidence

importance

sources
```

it must be represented as a relation.

It must not be represented as a field.

---

## Rule 2

WORK objects never store archetypes.

Archetypes belong to:

```text
work-to-archetype.yaml
```

---

## Rule 3

IDEA, MOTIF and ARCHETYPE are distinct concepts.

Never merge them.

---

## Rule 4

GRAPH and CONTENT are separate layers.

The full text of a work does not belong in graph nodes.

---

# Content Layer

Texts are stored outside the graph.

Example:

```text
texts/

edgar-allan-poe/

fall-of-house-of-usher/

metadata.yaml

text.md

annotations.yaml
```

---

# Current Reference Dataset

Current reference implementation:

```text
Edgar Allan Poe
```

Status:

```text
95-98% complete
```

All future author clusters should follow the same modeling approach.

---

# Change Log

## v1.1

Major changes:

### Added

```text
primary_ideas

secondary_ideas
```

---

### Added

```text
related_motifs

related_archetypes
```

for IDEA.

---

### Added

```text
related_archetypes

common_authors
```

for MOTIF.

---

### Added

first-class relation model.

---

### Removed

```yaml
primary_archetype

secondary_archetypes
```

from WORK.

Archetypes are now relation-driven.

---

# Status

Graph Schema v1.1

Stable

Authoritative Source For Arcana Dataset