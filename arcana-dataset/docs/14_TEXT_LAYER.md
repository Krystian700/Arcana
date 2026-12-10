# Text Layer

Status: Architecture Design

Version: 1.0

Purpose:

Text Layer odpowiada za przechowywanie, organizowanie i semantyczne oznaczanie pełnych tekstów literackich.

Stanowi oddzielną warstwę względem Arcana Knowledge Graph.

Text Layer nie zastępuje grafu.

Text Layer dostarcza źródłowego materiału, który może być interpretowany przez graf.

---

# Core Principle

Najważniejsza decyzja architektoniczna projektu:

```text
Knowledge Graph
≠
Text Layer
```

---

Knowledge Graph przechowuje:

```text
Authors

Works

Ideas

Motifs

Archetypes

Relations
```

---

Text Layer przechowuje:

```text
Texts

Annotations

Interpretations
```

---

# Why Separation Matters

Teksty literackie i wiedza semantyczna są różnymi typami danych.

---

## Text Layer

Przechowuje:

```text
co zostało napisane
```

---

## Graph Layer

Przechowuje:

```text
co to oznacza
```

---

Przykład:

---

Text:

```text
The Fall Of The House Of Usher
```

---

Graph:

```text
Human Fragility

↓

Family Decay

↓

Fallen Aristocrat
```

---

Obie warstwy są równie ważne.

Nie powinny być mieszane.

---

# Architecture Overview

```text
Knowledge Graph
│
├── Authors
├── Works
├── Ideas
├── Motifs
├── Archetypes
└── Relations

Text Layer
│
├── Texts
├── Metadata
├── Annotations
└── Interpretations
```

---

# Directory Structure

Docelowa struktura:

```text
texts/

author/

work/

metadata.yaml

text.md

annotations.yaml

interpretations.yaml
```

---

Przykład:

```text
texts/

edgar-allan-poe/

fall-of-house-of-usher/

metadata.yaml

text.md

annotations.yaml

interpretations.yaml
```

---

# metadata.yaml

Opisuje tekst.

Nie przechowuje interpretacji.

---

## Example

```yaml
work_id: work_fall_of_house_of_usher

author_id: author_edgar_allan_poe

title: The Fall Of The House Of Usher

year: 1839

language: en

public_domain: true
```

---

# text.md

Przechowuje treść utworu.

---

## Example

```text
The Fall Of The House Of Usher

[full text]
```

---

Nie powinien zawierać:

```text
tags

ideas

motifs

archetypes
```

---

Wyłącznie treść.

---

# annotations.yaml

Łączy fragmenty tekstu z grafem.

---

Najważniejsza część Text Layer.

---

## Purpose

Pozwala odpowiedzieć:

```text
Gdzie występuje dana idea?
```

---

oraz:

```text
Jakie fragmenty realizują dany motyw?
```

---

# Annotation Schema

```yaml
annotation_id:

work_id:

start_location:

end_location:

linked_objects:

comment:
```

---

# Example

```yaml
annotation_id: ann_001

work_id: work_arthur_gordon_pym

linked_objects:

  - idea_unknown_world

  - motif_journey_into_unknown
```

---

# Granularity

Adnotacje mogą odnosić się do:

```text
Chapter

Scene

Paragraph

Sentence
```

---

Preferowany poziom:

```text
Paragraph
```

---

# interpretations.yaml

Interpretacje stanowią warstwę ekspercką.

---

Nie są faktami.

Są kuratorskim odczytaniem tekstu.

---

# Example

```yaml
interpretation_id:

title:

summary:

related_ideas:

related_motifs:

related_archetypes:

confidence:
```

---

# Example

```yaml
title:

The Collapse Of The Usher Line

related_ideas:

  - idea_human_fragility

related_motifs:

  - motif_family_decay
```

---

# Annotation Philosophy

Adnotacje powinny być minimalne.

---

Nie:

```text
oznaczanie każdego zdania
```

---

Tak:

```text
oznaczanie znaczących fragmentów
```

---

# Interpretation Philosophy

Interpretacje powinny być:

```text
wyjaśnialne

uzasadnione

spójne z ontologią
```

---

Nie powinny być:

```text
arbitralne

spekulacyjne

psychologizujące
```

---

# Connection To Ideas

Najważniejsze zastosowanie Text Layer.

---

Przykład:

```text
Paragraph
↓
Forbidden Knowledge
```

---

Pozwala użytkownikowi:

```text
przejść od idei
do konkretnego fragmentu tekstu
```

---

# Connection To Motifs

Przykład:

```text
Fragment
↓
Forbidden Book
```

---

Umożliwia analizę występowania motywów.

---

# Connection To Archetypes

Przykład:

```text
Character Description
↓
Lonely Explorer
```

---

Pozwala znaleźć realizacje archetypów.

---

# Discovery Engine Integration

Discovery Engine może prowadzić użytkownika:

```text
Idea
↓
Passage
↓
Annotation
↓
Interpretation
```

---

Przykład:

```text
Unknown World
↓
Arthur Gordon Pym
↓
Chapter 22
```

---

# Literary DNA Integration

W przyszłości sygnały mogą pochodzić z:

```text
Viewed Annotation

Saved Interpretation

Explored Passage
```

---

To umożliwi bardziej precyzyjne Literary DNA.

---

# Recommendation Engine Integration

Silnik rekomendacji będzie mógł polecać:

---

## Fragmenty

```text
Specific Passage
```

---

## Adnotacje

```text
Specific Annotation
```

---

## Interpretacje

```text
Specific Interpretation
```

---

# Text Ownership

Arcana może przechowywać:

```text
Public Domain Texts
```

---

Dla tekstów chronionych prawem autorskim:

```text
metadata

references

annotations
```

---

bez przechowywania pełnej treści.

---

# Validation Rules

Każdy tekst powinien posiadać:

```text
metadata.yaml

text.md
```

---

Każda interpretacja powinna wskazywać:

```text
related_ideas

related_motifs

related_archetypes
```

---

Każda adnotacja powinna wskazywać:

```text
existing graph objects
```

---

Nie wolno tworzyć:

```text
broken references
```

---

# Future Extensions

Planowane rozszerzenia.

---

## Character Mentions

```text
Character
↓
Text Fragments
```

---

## Idea Heatmaps

```text
Idea
↓
Locations Across Text
```

---

## Motif Density Analysis

```text
Where motifs occur most often
```

---

## Automated Annotation Assistance

Wsparcie AI przy tworzeniu adnotacji.

---

## Research Mode

Widok akademicki.

---

Połączenie:

```text
Text

↓

Annotation

↓

Interpretation

↓

Knowledge Graph
```

---

# Success Metrics

Text Layer uznaje się za gotowy gdy:

- każdy tekst posiada metadane,
- istnieje spójne połączenie z grafem,
- adnotacje są walidowalne,
- interpretacje są wyjaśnialne,
- Discovery Engine potrafi przechodzić od idei do fragmentów tekstu.

---

# Golden Rule

Knowledge Graph odpowiada:

```text
Co to oznacza?
```

---

Text Layer odpowiada:

```text
Gdzie to występuje?
```

---

Obie warstwy są niezbędne.

Dopiero ich połączenie tworzy pełny system Arcana.