# Data Validation Rules

Status: Active

Version: 1.1

Purpose:

Ten dokument definiuje zasady walidacji danych dla Arcana Dataset.

Jego celem jest zapewnienie:

- spójności ontologii
- spójności relacji
- integralności grafu
- wysokiej jakości danych kuratorskich

---

# Validation Philosophy

Arcana jest grafem wiedzy.

Nawet pojedyncza błędna referencja może zerwać ścieżkę eksploracji.

Dlatego walidacja jest obowiązkową częścią procesu rozwoju datasetu.

---

# Validation Levels

Każda zmiana powinna przejść przez cztery poziomy walidacji.

```text
Level 1
Schema Validation

Level 2
Reference Validation

Level 3
Ontology Validation

Level 4
Semantic Validation
```

---

# Level 1

# Schema Validation

Sprawdza:

```text
Czy obiekt posiada wszystkie wymagane pola?
```

---

## Example

Niepoprawne:

```yaml
id: idea_madness

name: Madness
```

---

Poprawne:

```yaml
id: idea_madness

type: IDEA

name: Madness

core_definition: ...
```

---

# Required Fields

Każdy typ obiektu musi posiadać:

```yaml
id

type

version

created_at

updated_at
```

---

# ID Validation

Każdy obiekt musi posiadać unikalny identyfikator.

---

## Allowed Prefixes

```text
author_

work_

idea_

motif_

archetype_

movement_

path_

relation_
```

---

## Invalid

```yaml
id: madness
```

---

## Valid

```yaml
id: idea_madness
```

---

# Level 2

# Reference Validation

Sprawdza:

```text
Czy wszystkie referencje wskazują
na istniejące obiekty?
```

---

# Example

Niepoprawne:

```yaml
related_ideas:

  - idea_cosmic_horror
```

jeśli:

```text
ideas/cosmic-horror.yaml
```

nie istnieje.

---

# Rule

Każda referencja musi posiadać dokładnie jeden odpowiadający jej obiekt.

---

# Forbidden

```text
Missing IDs

Duplicate IDs

Broken References
```

---

# Audit Tool

Plik:

```text
scripts/audit_references.py
```

jest oficjalnym narzędziem walidacji referencji.

---

# Expected Result

```text
Missing IDs: 0
```

---

# Orphaned Objects

Dopuszczalne.

---

## Example

```text
archetype_outsider
```

może istnieć przed pierwszym użyciem.

---

# Level 3

# Ontology Validation

Sprawdza:

```text
Czy obiekt został przypisany
do poprawnej klasy ontologicznej?
```

---

# IDEA Validation

IDEA odpowiada:

```text
O czym jest historia?
```

---

## Valid

```text
Madness

Hidden Truth

Forbidden Knowledge
```

---

## Invalid

```text
Forbidden Book
```

To jest MOTIF.

---

# MOTIF Validation

MOTIF odpowiada:

```text
Jak idea jest pokazana?
```

---

## Valid

```text
Forbidden Book

Isolation

Journey Into Unknown
```

---

## Invalid

```text
Mad Scholar
```

To jest ARCHETYPE.

---

# ARCHETYPE Validation

ARCHETYPE odpowiada:

```text
Kim jest bohater?
```

---

## Valid

```text
Mad Scholar

Lonely Explorer

Unreliable Observer
```

---

## Invalid

```text
Journey Into Unknown
```

To jest MOTIF.

---

# Ontology Decision Rule

W przypadku wątpliwości:

```text
Meaning
→ IDEA

Narrative Device
→ MOTIF

Character Type
→ ARCHETYPE
```

---

# Level 4

# Semantic Validation

Najbardziej zaawansowany poziom.

Sprawdza:

```text
Czy relacje mają sens?
```

---

# Example

Poprawne:

```text
Human Fragility
↓
Family Decay
```

---

Niepoprawne:

```text
Human Fragility
↓
Forbidden Book
```

jeżeli brak uzasadnienia semantycznego.

---

# Relation Quality

Każda relacja powinna mieć:

```yaml
weight

confidence

importance
```

---

# Weight Rules

Range:

```text
1-100
```

---

Interpretacja:

```text
90-100
Core Expression

70-89
Strong Expression

50-69
Supporting Expression

Below 50
Weak Expression
```

---

# Confidence Rules

Allowed values:

```text
CONFIRMED

PROBABLE

SPECULATIVE
```

---

# Importance Rules

Allowed values:

```text
CORE

IMPORTANT

SUPPORTING
```

---

# Duplicate Detection

Nie wolno tworzyć:

```yaml
idea_madness
```

oraz:

```yaml
idea_insanity
```

jeżeli opisują ten sam koncept.

Najpierw należy sprawdzić istniejące obiekty.

---

# Naming Conventions

## Files

Preferowany format:

```text
lowercase-kebab-case
```

---

## IDs

Preferowany format:

```text
lowercase_snake_case
```

---

## Example

File:

```text
forbidden-knowledge.yaml
```

ID:

```yaml
id: idea_forbidden_knowledge
```

---

# Relation Validation

Każda relacja musi posiadać:

```yaml
source

target

relation_type
```

---

Niepoprawne:

```yaml
target:
```

puste.

---

Niepoprawne:

```yaml
source: idea_madness

target: idea_hidden_truth
```

bez określonego typu relacji.

---

# Discovery Path Validation

Każdy Discovery Path powinien zawierać:

```yaml
name

description

difficulty

nodes
```

---

Minimalna liczba nodes:

```text
2
```

---

# Work Validation

Każde dzieło musi posiadać:

```yaml
author_id

summary

year

work_type
```

---

WORK nie może zawierać:

```yaml
primary_archetype

secondary_archetypes
```

Zostały usunięte w Graph Schema v1.1.

---

# Text Layer Validation

Graf i tekst są oddzielone.

---

Nie przechowujemy pełnych tekstów w:

```text
works/
```

---

Teksty należą do:

```text
texts/
```

---

# Pull Request Checklist

Przed zatwierdzeniem zmian należy sprawdzić:

```text
[ ] Schema valid

[ ] All IDs unique

[ ] No missing references

[ ] No ontology violations

[ ] Relations properly typed

[ ] Audit passes

[ ] Discovery paths still valid
```

---

# Release Criteria

Dataset może zostać oznaczony jako stabilny wyłącznie gdy:

```text
Missing IDs = 0

Schema Errors = 0

Broken References = 0

Critical Ontology Errors = 0
```

---

# Golden Rule

Najważniejsza zasada walidacji:

```text
Arcana jest grafem znaczeń.

Poprawność semantyczna
jest ważniejsza
niż poprawność techniczna.
```

Poprawny YAML z błędną ontologią jest błędem.

Poprawna ontologia z drobnym problemem technicznym może zostać tymczasowo zaakceptowana.