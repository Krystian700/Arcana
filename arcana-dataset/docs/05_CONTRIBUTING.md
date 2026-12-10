# Contributing Guidelines

Status: Active

Version: 1.1

Purpose:

Ten dokument definiuje zasady rozwijania Arcana Dataset.

Każdy contributor, człowiek lub AI, powinien przestrzegać tych zasad przed dodaniem nowych danych do grafu.

---

# Core Principle

Arcana jest grafem znaczeń.

Nie jest katalogiem książek.

Nie jest bazą bibliograficzną.

Nie jest encyklopedią.

Każdy nowy obiekt powinien zwiększać zdolność użytkownika do odkrywania literatury poprzez idee, motywy i archetypy.

---

# Before Creating Anything

Zawsze przeczytaj:

```text
01_PROJECT_CONTEXT.md

02_GRAPH_SCHEMA.md

03_ONTOLOGY_GUIDE.md

04_DATA_VALIDATION.md
```

przed dodaniem nowych obiektów.

---

# Preferred Development Order

Nowe klastry autorów należy budować w następującej kolejności:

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

Nigdy odwrotnie.

---

# Adding A New Author

## Step 1

Utwórz:

```text
authors/
```

---

## Step 2

Dodaj kluczowe dzieła:

```text
works/
```

---

## Step 3

Wyodrębnij główne idee autora.

Unikaj tworzenia nowych idei bez wyraźnej potrzeby.

Najpierw sprawdź czy podobna idea już istnieje.

---

## Step 4

Dodaj motywy.

Pamiętaj:

```text
IDEA ≠ MOTIF
```

---

## Step 5

Dodaj archetypy.

Pamiętaj:

```text
MOTIF ≠ ARCHETYPE
```

---

## Step 6

Dodaj relacje.

---

## Step 7

Uruchom audyt.

---

# Creating New Ideas

Przed utworzeniem nowej idei odpowiedz:

```text
Czy opisuję znaczenie historii?
```

Jeżeli:

```text
TAK
```

to prawdopodobnie jest to IDEA.

---

## Good Examples

```text
Madness

Hidden Truth

Unknown World

Forbidden Knowledge
```

---

## Bad Examples

```text
Forbidden Book

Isolation

Unreliable Narrator
```

To są motywy.

---

# Creating New Motifs

Przed utworzeniem nowego motywu odpowiedz:

```text
Czy opisuję sposób przedstawienia idei?
```

Jeżeli:

```text
TAK
```

to prawdopodobnie jest to MOTIF.

---

## Good Examples

```text
Forbidden Book

Abandoned Mansion

Journey Into Unknown

Family Decay
```

---

## Bad Examples

```text
Mad Scholar

Lonely Explorer
```

To są archetypy.

---

# Creating New Archetypes

Przed utworzeniem archetypu odpowiedz:

```text
Czy opisuję typ bohatera?
```

---

## Good Examples

```text
Mad Scholar

Lonely Explorer

Fallen Aristocrat

Seeker Of Forbidden Truth
```

---

## Bad Examples

```text
Forbidden Knowledge

Isolation
```

---

# Creating Relations

Relacje są pełnoprawnymi obiektami.

---

## Rule

Jeżeli połączenie wymaga:

```yaml
weight

confidence

importance

sources
```

powinno zostać zapisane jako relacja.

---

Nigdy jako pole obiektu.

---

## Example

Nie:

```yaml
influenced:

  - author_hp_lovecraft
```

---

Tak:

```yaml
source: author_edgar_allan_poe

target: author_hp_lovecraft

relation_type: INFLUENCED

weight: 92

confidence: CONFIRMED
```

---

# Work Rules

WORK nie może zawierać:

```yaml
primary_archetype

secondary_archetypes
```

---

Archetypy są reprezentowane wyłącznie poprzez:

```text
relations/work-to-archetype.yaml
```

---

# Text Layer Rules

Pełne teksty dzieł nie należą do:

```text
works/
```

---

Pełne teksty należą do:

```text
texts/
```

---

Przykład:

```text
texts/

edgar-allan-poe/

fall-of-house-of-usher/
```

---

# Naming Conventions

## Files

Preferowany format:

```text
kebab-case
```

---

## IDs

Preferowany format:

```text
snake_case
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

# Commit Philosophy

Zalecany rozmiar zmian:

---

## Good

```text
1 Author

5 Works

5 Ideas

10 Relations
```

---

## Bad

```text
50 nowych autorów

200 nowych relacji

bez audytu
```

---

# Reference Audit

Po każdej większej zmianie uruchom:

```bash
python scripts/audit_references.py
```

---

Oczekiwany wynik:

```text
Missing IDs: 0
```

---

# Pull Request Checklist

Przed zatwierdzeniem zmian:

```text
[ ] Wszystkie nowe ID są unikalne

[ ] Nie istnieją brakujące referencje

[ ] Nie istnieją błędy ontologiczne

[ ] Wszystkie relacje mają typ

[ ] Wszystkie nowe pliki posiadają version

[ ] Wszystkie nowe pliki posiadają created_at

[ ] Wszystkie nowe pliki posiadają updated_at

[ ] Audit przeszedł poprawnie
```

---

# Current Priority

Główna ścieżka rozwoju:

```text
Edgar Allan Poe ✅

Sheridan Le Fanu

Arthur Machen

Robert W. Chambers

Lord Dunsany

H.P. Lovecraft
```

---

# Current Focus

Najbliższym zadaniem projektu jest stworzenie kompletnego klastra:

```text
author_sheridan_le_fanu
```

zgodnie z Graph Schema v1.1.

---

# Golden Rule

Jeżeli istnieje wybór pomiędzy:

```text
większą liczbą danych
```

a

```text
większą spójnością ontologii
```

zawsze wybieraj:

```text
większą spójność ontologii
```

Arcana jest projektem jakościowym.

Spójność semantyczna jest ważniejsza niż szybkość rozwoju datasetu.