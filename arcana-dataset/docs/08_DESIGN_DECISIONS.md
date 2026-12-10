# Design Decisions

Status: Active

Version: 1.1

Purpose:

Dokument zawiera najważniejsze decyzje architektoniczne podjęte podczas rozwoju Arcana.

Każda decyzja opisuje:

- problem
- decyzję
- uzasadnienie
- konsekwencje

Nowi contributorzy oraz instancje LLM powinni traktować ten dokument jako źródło prawdy dla architektury projektu.

---

# DD-001

## Arcana Is Not A Book Catalog

### Problem

Większość istniejących systemów literackich modeluje świat jako:

```text
AUTHOR
↓
BOOK
```

Taki model nie pozwala analizować idei.

---

### Decision

Arcana nie będzie katalogiem książek.

Arcana będzie grafem znaczeń.

---

### Rationale

Najciekawsze związki literackie zachodzą pomiędzy:

```text
Ideas

Motifs

Archetypes
```

a nie wyłącznie pomiędzy autorami i dziełami.

---

### Consequences

Cała architektura została zaprojektowana wokół semantyki.

---

# DD-002

## Idea, Motif And Archetype Must Be Separate

### Problem

W wielu systemach:

```text
Idea

Motif

Archetype
```

są traktowane jako jeden zbiór tagów.

Powoduje to chaos semantyczny.

---

### Decision

Oddzielamy:

```text
IDEA

MOTIF

ARCHETYPE
```

na trzy niezależne klasy ontologiczne.

---

### Rationale

Każda odpowiada na inne pytanie.

---

### Mapping

```text
IDEA

O czym jest historia?
```

---

```text
MOTIF

Jak została pokazana?
```

---

```text
ARCHETYPE

Kim jest bohater?
```

---

### Example

```text
Madness
↓
Unreliable Narrator
↓
Unreliable Observer
```

To trzy różne poziomy znaczenia.

---

# DD-003

## Relations Are First-Class Objects

### Problem

Część wiedzy semantycznej nie mieści się w prostych polach.

---

### Decision

Relacje są pełnoprawnymi obiektami.

---

### Rationale

Relacja może zawierać:

```yaml
weight

confidence

importance

sources

curator_comment
```

---

### Consequences

Arcana jest rzeczywistym grafem wiedzy.

Nie tylko zbiorem dokumentów YAML.

---

# DD-004

## Work Does Not Store Archetypes

### Problem

Pierwsze wersje WORK zawierały:

```yaml
primary_archetype

secondary_archetypes
```

---

### Decision

Usunięto archetypy z WORK.

---

### Rationale

Archetyp wymaga:

```yaml
weight

confidence

importance
```

czyli powinien być relacją.

---

### Correct Implementation

```text
work-to-archetype.yaml
```

---

### Consequences

WORK stał się prostszy.

Semantyka została przeniesiona do warstwy relacji.

---

# DD-005

## Graph Layer And Text Layer Must Be Separate

### Problem

Pełne teksty literackie są innym typem danych niż wiedza semantyczna.

---

### Decision

Oddzielamy:

```text
Knowledge Graph
```

od:

```text
Text Content
```

---

### Graph Layer

```text
authors/

works/

ideas/

motifs/

archetypes/

relations/
```

---

### Text Layer

```text
texts/

annotations/

interpretations/
```

---

### Consequences

Graf pozostaje lekki.

Treść może rosnąć niezależnie.

---

# DD-006

## Discovery First Architecture

### Problem

Większość serwisów literackich projektowana jest jako wyszukiwarki.

---

### Decision

Arcana projektowana jest jako system odkrywania.

---

### Rationale

Użytkownik powinien poruszać się po:

```text
Author

Idea

Motif

Archetype

Work
```

a nie wyłącznie wyszukiwać tytuły.

---

### Consequences

Discovery Paths są podstawową funkcją systemu.

---

# DD-007

## Literary DNA Is Emergent

### Problem

Większość systemów przypisuje użytkownika
do z góry zdefiniowanych kategorii.

---

### Decision

Literary DNA nie będzie przypisywane ręcznie.

---

### Rationale

Profil powinien wynikać z eksploracji grafu.

---

### Sources

```text
Read Works

Visited Ideas

Followed Paths

Explored Archetypes
```

---

# DD-008

## Reference Cluster Strategy

### Problem

Budowanie wielu autorów równolegle utrudnia walidację.

---

### Decision

Najpierw budujemy jeden referencyjny klaster.

---

### Chosen Reference Cluster

```text
Edgar Allan Poe
```

---

### Status

```text
95-98% Complete
```

---

### Consequences

Każdy kolejny autor powinien być modelowany według wzorca Poego.

---

# DD-009

## Build Vertically Before Expanding Horizontally

### Problem

Dodawanie wielu autorów na raz powoduje niespójność.

---

### Decision

Budujemy pełne klastry.

---

### Workflow

```text
AUTHOR

↓

WORK

↓

IDEA

↓

MOTIF

↓

ARCHETYPE

↓

RELATIONS

↓

AUDIT
```

---

### Consequences

Mniej błędów ontologicznych.

---

# DD-010

## Audit Before Expansion

### Problem

Błędy referencji rosną wykładniczo wraz z rozmiarem grafu.

---

### Decision

Po każdym większym etapie wykonywany jest audyt.

---

### Tool

```text
scripts/audit_references.py
```

---

### Purpose

Wykrywanie:

```text
Missing IDs

Broken References

Orphaned Objects
```

---

# DD-011

## Paths Are Curated Experiences

### Problem

Łatwo pomylić Discovery Path z kategorią lub gatunkiem.

---

### Decision

Discovery Path nie jest kategorią.

---

### Definition

Discovery Path jest:

```text
kuratorską trasą eksploracji grafu
```

---

### Example

```text
Birth Of Cosmic Horror
```

---

# DD-012

## Ideas Drive The Dataset

### Problem

Literatura może być organizowana według:

```text
Autorów

Gatunków

Chronologii
```

---

### Decision

Arcana organizuje wiedzę przede wszystkim według idei.

---

### Examples

```text
Forbidden Knowledge

Hidden Truth

Unknown World

Madness
```

---

### Consequences

Relacje IDEA stają się centralnym elementem grafu.

---

# DD-013

## Semantic Correctness Is More Important Than Technical Correctness

### Problem

Poprawny YAML może zawierać błędną ontologię.

---

### Decision

Priorytet ma semantyka.

---

### Example

Niepoprawne:

```text
Forbidden Book
→ IDEA
```

---

Poprawne:

```text
Forbidden Book
→ MOTIF
```

---

Nawet jeśli oba pliki są technicznie poprawne.

---

### Consequences

Walidacja ontologiczna ma wyższy priorytet niż walidacja składniowa.

---

# DD-014

## Arcana Is A Graph Of Meanings

### Final Principle

Jeżeli przyszła decyzja projektowa nie jest oczywista, należy zadać pytanie:

```text
Czy ta decyzja zwiększa zdolność
grafu do modelowania znaczeń?
```

Jeżeli:

```text
TAK
```

powinna być preferowana.

Jeżeli:

```text
NIE
```

powinna zostać odrzucona.

---

# Summary

Najważniejsze zasady projektu:

```text
Semantics > Metadata

Relations > Fields

Discovery > Cataloging

Ideas > Titles

Ontology > Convenience
```

Te zasady stanowią fundament całej architektury Arcana.