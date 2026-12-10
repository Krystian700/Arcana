# Relations Guide

Status: Active

Version: 1.1

Purpose:

Relacje są najważniejszym mechanizmem modelowania wiedzy w Arcana.

Arcana nie jest zbiorem plików YAML.

Arcana jest grafem powiązań pomiędzy:

- autorami
- dziełami
- ideami
- motywami
- archetypami
- ścieżkami odkrywania

Ten dokument definiuje sposób tworzenia, oceniania i utrzymywania relacji w całym projekcie.

---

# Why Relations Matter

W tradycyjnej bazie danych najważniejsze są obiekty.

Przykład:

```text
Author

Book

Genre
```

---

W Arcana obiekty są jedynie punktami.

Prawdziwa wartość znajduje się pomiędzy nimi.

Przykład:

```text
Poe
↓
Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
↓
Arthur Gordon Pym
```

---

Jeżeli usuniemy relacje:

```text
pozostają wyłącznie izolowane rekordy.
```

---

Jeżeli zachowamy relacje:

```text
powstaje system odkrywania wiedzy.
```

---

# Fundamental Principle

Jeżeli połączenie posiada:

```yaml
weight

confidence

importance

sources
```

powinno być relacją.

Nigdy zwykłym polem obiektu.

---

# Relation Schema

Każda relacja posiada następujący format.

```yaml
relation_id:

source:

target:

relation_type:

weight:

confidence:

importance:

sources:

curator_comment:

version:

created_at:

updated_at:
```

---

# Field Definitions

## relation_id

Unikalny identyfikator relacji.

Przykład:

```yaml
relation_id: relation_poe_to_lovecraft_influence
```

---

## source

Obiekt źródłowy.

Przykład:

```yaml
source: author_edgar_allan_poe
```

---

## target

Obiekt docelowy.

Przykład:

```yaml
target: author_hp_lovecraft
```

---

## relation_type

Typ relacji.

Przykład:

```yaml
relation_type: INFLUENCED
```

---

## weight

Siła związku.

Zakres:

```text
1-100
```

---

## confidence

Poziom pewności.

Możliwe wartości:

```text
CONFIRMED

PROBABLE

SPECULATIVE
```

---

## importance

Znaczenie relacji.

Możliwe wartości:

```text
CORE

IMPORTANT

SUPPORTING
```

---

## sources

Źródła.

Przykład:

```yaml
sources:

  - biography

  - literary_analysis
```

---

## curator_comment

Komentarz kuratora.

Przykład:

```yaml
curator_comment: >
  Lovecraft wielokrotnie wskazywał
  Poego jako jedną z kluczowych inspiracji.
```

---

# Weight System

Weight opisuje siłę związku.

Zakres:

```text
1-100
```

---

## 90-100

Defining Relationship

---

Przykład:

```text
Poe
↓
Madness
```

---

Relacja fundamentalna.

Usunięcie znacząco zubaża graf.

---

## 70-89

Strong Relationship

---

Przykład:

```text
Lovecraft
↓
Forbidden Knowledge
```

---

Silny związek.

---

## 50-69

Relevant Relationship

---

Przykład:

```text
Dunsany
↓
Hidden Truth
```

---

Ważny, ale nie definiujący.

---

## 30-49

Weak Relationship

---

Przykład:

Poboczna interpretacja.

---

## Below 30

Rare / Experimental

---

Wyłącznie dla hipotez lub słabych powiązań.

---

# Confidence System

Confidence określa pewność relacji.

---

## CONFIRMED

Istnieją mocne dowody.

---

Przykład:

```text
Poe
↓
Lovecraft
```

---

Udokumentowany wpływ.

---

## PROBABLE

Bardzo prawdopodobne.

Brak jednoznacznego źródła.

---

Przykład:

```text
Le Fanu
↓
Lovecraft
```

---

## SPECULATIVE

Hipoteza eksploracyjna.

---

Przykład:

Nietypowe połączenia ideowe.

---

# Importance System

Importance określa znaczenie relacji dla eksploracji grafu.

---

## CORE

Relacja krytyczna.

---

Przykład:

```text
Arthur Gordon Pym
↓
Unknown World
```

---

Bez niej dzieło traci znaczenie ontologiczne.

---

## IMPORTANT

Relacja istotna.

---

Ulepsza eksplorację.

---

## SUPPORTING

Relacja pomocnicza.

---

Rozszerza graf.

Nie jest kluczowa.

---

# Existing Relation Types

---

# AUTHOR → AUTHOR

## INFLUENCED

Jeden autor wpłynął na drugiego.

---

Przykład:

```text
Poe
↓
Lovecraft
```

---

# AUTHOR → WORK

## CREATED

Autor stworzył dzieło.

---

Przykład:

```text
Poe
↓
The Black Cat
```

---

# AUTHOR → IDEA

## EMBODIES

Autor jest szczególnie związany z ideą.

---

Przykład:

```text
Poe
↓
Madness
```

---

# WORK → IDEA

## EMBODIES

Dzieło realizuje ideę.

---

Przykład:

```text
Tell-Tale Heart
↓
Madness
```

---

# WORK → MOTIF

## USES_MOTIF

Dzieło wykorzystuje motyw.

---

Przykład:

```text
Tell-Tale Heart
↓
Unreliable Narrator
```

---

# WORK → ARCHETYPE

## INSTANCE_OF_ARCHETYPE

Dzieło realizuje archetyp.

---

Przykład:

```text
Arthur Gordon Pym
↓
Lonely Explorer
```

---

# IDEA → MOTIF

## EXPRESSED_BY

Motyw wyraża ideę.

---

Przykład:

```text
Forbidden Knowledge
↓
Forbidden Book
```

---

# IDEA → ARCHETYPE

## EXPRESSED_BY

Archetyp realizuje ideę.

---

Przykład:

```text
Forbidden Knowledge
↓
Mad Scholar
```

---

# Directory Structure

Relacje są przechowywane osobno.

```text
relations/

author-to-author/

author-to-work/

author-to-idea/

work-to-idea/

work-to-motif/

work-to-archetype/

idea-to-motif/

idea-to-archetype/
```

---

# Naming Convention

Nazwy plików:

```text
source-to-target-description.yaml
```

---

Przykład:

```text
poe-to-lovecraft-influence.yaml
```

---

# Design Patterns

Najczęściej stosowane wzorce.

---

# Pattern 1

Idea Realization

```text
Idea
↓
Motif
```

---

Przykład:

```text
Forbidden Knowledge
↓
Forbidden Book
```

---

# Pattern 2

Character Expression

```text
Idea
↓
Archetype
```

---

Przykład:

```text
Forbidden Knowledge
↓
Mad Scholar
```

---

# Pattern 3

Work Instantiation

```text
Archetype
↓
Work
```

---

Przykład:

```text
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Pattern 4

Author Influence

```text
Author
↓
Author
```

---

Przykład:

```text
Poe
↓
Lovecraft
```

---

# Pattern 5

Discovery Progression

```text
Author
↓
Idea
↓
Motif
↓
Archetype
↓
Work
```

---

Przykład:

```text
Poe
↓
Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Anti-Patterns

---

## Duplicate Relations

Nie twórz:

```text
tej samej relacji dwa razy.
```

---

## Circular Relations

Unikaj:

```text
A → B

B → A
```

bez wyraźnego powodu.

---

## Everything Connected To Everything

Nie twórz relacji tylko dlatego,
że technicznie są możliwe.

---

Każda relacja musi mieć wartość eksploracyjną.

---

## Popularity Relations

Nie twórz relacji opartych wyłącznie na popularności autora.

---

## Weak Evidence

Nie twórz relacji bez uzasadnienia semantycznego.

---

# Validation Rules

Każda relacja musi spełniać:

```text
Valid Source

Valid Target

Valid Relation Type

Weight Between 1 and 100

Valid Confidence

Valid Importance
```

---

Każda relacja musi przejść:

```text
Schema Validation

Reference Validation

Semantic Validation
```

---

# Future Relation Types

Planowane rozszerzenia.

---

## Author → Movement

```text
BELONGS_TO_MOVEMENT
```

---

## Work → Universe

```text
SET_IN_UNIVERSE
```

---

## Character → Archetype

```text
INSTANCE_OF_ARCHETYPE
```

---

## Motif → Motif

```text
RELATED_TO
```

---

## Idea → Idea

```text
DERIVES_FROM

CONTRASTS_WITH

SUPPORTS
```

---

# Relation Quality Checklist

Przed zapisaniem relacji odpowiedz:

---

## Czy relacja wnosi nową wiedzę?

---

## Czy relacja poprawia odkrywanie grafu?

---

## Czy relacja jest uzasadniona semantycznie?

---

## Czy relacja ma odpowiedni weight?

---

## Czy można ją wyjaśnić użytkownikowi?

---

Jeżeli odpowiedź brzmi:

```text
TAK
```

relacja prawdopodobnie jest poprawna.

---

# Golden Rule

Najważniejsza zasada Arcana.

---

Jeżeli usunięcie relacji:

```text
nie zmienia sposobu eksploracji grafu
```

relacja prawdopodobnie nie powinna istnieć.

---

Jeżeli usunięcie relacji:

```text
niszczy ścieżkę odkrywania wiedzy
```

relacja jest wartościowa.

---

# Final Principle

Arcana nie jest zbiorem obiektów.

Arcana jest siecią znaczeń.

Relacje są mechanizmem tworzącym tę sieć.

Bez relacji istnieją jedynie rekordy.

Dzięki relacjom powstaje Knowledge Graph.