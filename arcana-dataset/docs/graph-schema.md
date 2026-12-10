# Arcana Graph Schema v1.1

**Status:** Approved Draft  
**Version:** 1.1  
**Purpose:** Formalna specyfikacja Arcana Knowledge Graph

---

# 1. Cel

Arcana Graph Schema definiuje:

- typy węzłów
- typy relacji
- warstwę semantyczną
- warstwę odkrywania
- warstwę wiarygodności
- warstwę Literary DNA

Schema nie jest schematem bazy danych.

Jest modelem domenowym, który może zostać zaimplementowany w:

- Neo4j
- ArangoDB
- PostgreSQL + Graph Layer
- RDF Graph
- innych silnikach grafowych

---

# 2. Główne zasady

## Discovery First

Arcana jest systemem odkrywania wiedzy.

---

## Relations Matter

Relacje są równie ważne jak węzły.

---

## Literary DNA Is Emergent

Literary DNA jest skutkiem eksploracji.

Nigdy nie jest testem osobowości.

---

## Curated Knowledge

Arcana przechowuje wiedzę kuratorską.

Nie przechowuje wyłącznie faktów.

---

## Multiple Interpretations

Idea może posiadać wiele interpretacji.

---

## Confidence Over Certainty

Arcana pokazuje poziomy pewności wiedzy.

---

# 3. Global Node Properties

Każdy istotny byt posiada:

```yaml
id
type

name

influence_score

discovery_difficulty

version

created_at

updated_at
```

---

## influence_score

Znaczenie obiektu dla historii fantastyki.

Zakres:

```text
0-100
```

---

## discovery_difficulty

```text
BEGINNER
INTERMEDIATE
ADVANCED
EXPERT
```

---

# 4. Node Types

---

# AUTHOR

Autor.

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

tags

importance_notes

influence_score

discovery_difficulty

version

created_at

updated_at
```

---

# WORK

Dzieło.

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

primary_archetype

secondary_archetypes

primary_universes

primary_locations

related_paths

importance_notes

version

created_at

updated_at
```

---

## Idea hierarchy rules

### primary_ideas

Idee definiujące dzieło.

Zalecenie:

```text
2-4
```

---

### secondary_ideas

Idee obecne w dziele,
ale nie definiujące go.

---

## Motif hierarchy rules

### primary_motifs

Motywy centralne.

---

### secondary_motifs

Motywy wspierające.

---

## Archetype hierarchy rules

### primary_archetype

Dokładnie jeden.

---

### secondary_archetypes

Dodatkowe archetypy.

---

# IDEA

Abstrakcyjna koncepcja.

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

influence_score

discovery_difficulty

version
```

---

## Przykłady

- Zakazana Wiedza
- Kosmiczna Obojętność
- Nieznany Świat

---

# MOTIF

Motyw fabularny.

## Schema

```yaml
id

type: MOTIF

name

description

parent_ideas

common_works

influence_score

discovery_difficulty

version
```

---

## Przykłady

- Zakazana Księga
- Tajemniczy Kult
- Opuszczona Rezydencja

---

# NARRATIVE_ARCHETYPE

Archetyp narracyjny.

## Schema

```yaml
id

type: NARRATIVE_ARCHETYPE

name

description

related_ideas

common_motifs

influence_score

version
```

---

## Przykłady

- Samotny Odkrywca
- Szalony Uczony
- Bohater Barbarzyńca

---

# UNIVERSE

Uniwersum.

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

```yaml
id

type: LOCATION

name

description

associated_universe

influence_score
```

---

# ARTIFACT

```yaml
id

type: ARTIFACT

name

description

associated_universe

influence_score
```

---

# ORGANIZATION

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

```yaml
id

type: DEITY

name

description

associated_universe

influence_score
```

---

# MOVEMENT

Nurt literacki.

## Schema

```yaml
id

type: MOVEMENT

name

description

timeline

primary_authors

secondary_authors

influence_score
```

---

## Przykłady

- Weird Fiction
- Gothic Horror
- Sword & Sorcery

---

# GENRE

```yaml
id

type: GENRE

name

description

influence_score
```

---

# ERA

```yaml
id

type: ERA

name

description

timeline
```

---

# QUOTE

```yaml
id

type: QUOTE

text

source_work

author_id

related_ideas
```

---

# DISCOVERY_PATH

## Schema

```yaml
id

type: DISCOVERY_PATH

name

description

difficulty

estimated_hours

main_ideas

nodes

version
```

---

# NARRATIVE_PATH

## Schema

```yaml
id

type: NARRATIVE_PATH

name

description

universe

nodes

version
```

---

# 5. Relation Types

---

## INFLUENCED

```text
Poe -> Lovecraft
```

---

## CREATED

```text
Lovecraft -> Call of Cthulhu
```

---

## EMBODIES

```text
Lovecraft -> Kosmiczna Obojętność
```

---

## USES_MOTIF

```text
Call of Cthulhu -> Zakazana Księga
```

---

## INSTANCE_OF_ARCHETYPE

```text
Conan -> Bohater Barbarzyńca
```

---

## BELONGS_TO

```text
Conan -> Hyboria
```

---

## PART_OF_PATH

```text
Poe -> Narodziny Kosmicznej Grozy
```

---

## LEADS_TO

```text
Poe -> Machen
```

---

## MEMBER_OF_MOVEMENT

```text
Lovecraft -> Weird Fiction
```

---

## RELATED_TO

Miękka relacja.

---

## EVOLVES_INTO

Rozwój idei.

---

# 6. Relation Schema

Każda relacja jest obiektem.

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

## weight

Zakres:

```text
0-100
```

---

## confidence

```text
CONFIRMED

PROBABLE

SPECULATIVE
```

---

## importance

```text
CORE

IMPORTANT

SUPPORTING
```

---

# 7. Interpretation Layer

Jedna idea może posiadać wiele interpretacji.

Przykład:

```text
Zakazana Wiedza

├── Lovecraft
├── Borges
├── Eco
└── Machen
```

## Schema

```yaml
idea_id

interpretations:

  - author_id

    title

    summary
```

---

# 8. Trust Layer

Każdy byt lub relacja może posiadać:

```yaml
sources

references

confidence

review_status
```

---

# 9. Literary DNA Layer

Literary DNA powstaje z:

- czytanych dzieł
- eksplorowanych idei
- eksplorowanych motywów
- eksplorowanych archetypów
- ukończonych Discovery Paths
- eksplorowanych relacji
- refleksji użytkownika

---

## Literary DNA Profile

### Ideas Profile

```text
Zakazana Wiedza
Kosmiczna Obojętność
Nieznany Świat
```

---

### Archetype Profile

```text
Astralny Kartograf

Samotny Odkrywca

Poszukiwacz Zakazanej Prawdy
```

---

### Predictive Layer

Arcana może przewidywać:

- idee
- autorów
- ścieżki

które prawdopodobnie zainteresują użytkownika.

---

# 10. Arcana Chronicle

Coroczne podsumowanie.

Zawiera:

- ewolucję DNA
- odkryte idee
- odkryte archetypy
- odkryte ścieżki
- największe odkrycia roku

---

# 11. Candidate Layer

Nie znajduje się w rdzeniu v1.1

---

## Candidate #1

### Fundamental Question

Przykłady:

- Czy człowiek powinien poznawać zakazaną wiedzę?
- Czy ludzkość ma znaczenie we wszechświecie?
- Czy każda cywilizacja musi upaść?

Status:

```text
Candidate
Not Approved
Review Later
```

---

# 12. Core Dataset MVP Scope

## Authors

15-20

---

## Works

100-150

---

## Ideas

40-60

---

## Motifs

50-80

---

## Archetypes

20-40

---

## Discovery Paths

10-15

---

## Narrative Paths

3-5

---

## Relations

2000-5000

---

# Document Status

**Arcana Graph Schema v1.1**

Status: Approved Draft

Ontology Maturity: Stable

Ready For: Arcana Core Dataset v1