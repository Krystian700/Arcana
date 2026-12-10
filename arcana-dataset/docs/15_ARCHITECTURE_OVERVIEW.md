# Architecture Overview

Status: Active

Version: 1.0

Purpose:

Dokument przedstawia wysokopoziomową architekturę całego systemu Arcana.

Jego celem jest umożliwienie nowemu contributorowi, developerowi lub instancji LLM zrozumienie projektu w ciągu kilku minut.

Jeżeli można przeczytać tylko jeden dokument przed rozpoczęciem pracy, powinien to być właśnie ten dokument.

---

# What Is Arcana?

Arcana jest semantycznym Knowledge Graphem poświęconym:

- literaturze
- horrorowi
- weird fiction
- historii idei literackich
- eksploracji znaczeń

Arcana nie jest katalogiem książek.

Arcana jest systemem odkrywania wiedzy.

---

# System Overview

```text
                     ARCANA

                         │

         ┌───────────────┴───────────────┐
         │                               │

    KNOWLEDGE GRAPH                  TEXT LAYER

         │                               │

         │                               │

 ┌───────┼─────────┐            ┌────────┼────────┐
 │       │         │            │        │        │

Authors Works Ideas        Texts Annotations Interpretations
Motifs Archetypes
Relations

         │
         │
         ▼

  DISCOVERY ENGINE

         │
         ▼

    USER PROFILE

         │
         ▼

    LITERARY DNA

         │
         ▼

RECOMMENDATION ENGINE
```

---

# Layer 1

# Knowledge Graph

Knowledge Graph stanowi fundament całego projektu.

To tutaj przechowywana jest wiedza semantyczna.

---

## Components

```text
Authors

Works

Ideas

Motifs

Archetypes

Movements

Discovery Paths

Relations
```

---

## Purpose

Knowledge Graph odpowiada na pytanie:

```text
Co to oznacza?
```

---

## Example

```text
Arthur Gordon Pym
↓
Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
```

---

# Layer 2

# Text Layer

Text Layer przechowuje rzeczywiste teksty literackie.

---

## Components

```text
texts/

metadata.yaml

text.md

annotations.yaml

interpretations.yaml
```

---

## Purpose

Text Layer odpowiada na pytanie:

```text
Gdzie występuje dane znaczenie?
```

---

## Example

```text
Unknown World
↓
Arthur Gordon Pym
↓
Chapter 22
```

---

# Layer 3

# Discovery Engine

Pierwsza warstwa użytkowa.

---

## Purpose

Discovery Engine pozwala eksplorować graf.

---

Nie:

```text
szukać książek
```

---

Tak:

```text
odkrywać idee
```

---

## Example

```text
Forbidden Knowledge
↓
Forbidden Book
↓
Mad Scholar
↓
Arthur Machen
```

---

# Layer 4

# User Profile

Modeluje zainteresowania użytkownika.

---

## Purpose

Opisuje:

```text
co użytkownik eksploruje
```

---

Nie opisuje:

```text
kim użytkownik jest
```

---

## Inputs

```text
Views

Bookmarks

Path Completions

Object Exploration
```

---

## Outputs

```text
Interest Scores

Activity History

Focus Areas
```

---

# Layer 5

# Literary DNA

Najwyższy poziom interpretacji użytkownika.

---

## Purpose

Modelowanie literackich fascynacji.

---

Przykład:

```text
Seeker Of Forbidden Truth

Cartographer Of Unknown Worlds

Dream Walker
```

---

## Inputs

```text
User Profile

Discovery History

Idea Exploration
```

---

## Outputs

```text
Reader Archetypes

Interest Clusters

Recommendation Signals
```

---

# Layer 6

# Recommendation Engine

Odpowiada za rekomendacje.

---

## Purpose

Pomaga użytkownikowi odkrywać wiedzę.

---

Nie odpowiada:

```text
Co przeczytać dalej?
```

---

Odpowiada:

```text
Co odkryć dalej?
```

---

## Recommendation Order

```text
Ideas

↓

Motifs

↓

Archetypes

↓

Discovery Paths

↓

Works

↓

Authors
```

---

# Data Flow

Najważniejszy przepływ w systemie.

---

```text
Knowledge Graph
        │
        ▼

Discovery Engine
        │
        ▼

User Actions
        │
        ▼

User Profile
        │
        ▼

Literary DNA
        │
        ▼

Recommendation Engine
```

---

# Core Ontology

Arcana wykorzystuje pięciopoziomowy model znaczeń.

---

## IDEA

```text
O czym jest historia?
```

---

Przykład:

```text
Forbidden Knowledge

Hidden Truth

Madness
```

---

## MOTIF

```text
Jak idea jest pokazana?
```

---

Przykład:

```text
Forbidden Book

Unreliable Narrator

Journey Into Unknown
```

---

## ARCHETYPE

```text
Kim jest bohater?
```

---

Przykład:

```text
Mad Scholar

Lonely Explorer

Fallen Aristocrat
```

---

## WORK

```text
Gdzie występują idee?
```

---

Przykład:

```text
The Black Cat

Arthur Gordon Pym
```

---

## AUTHOR

```text
Kto stworzył dzieło?
```

---

Przykład:

```text
Edgar Allan Poe

Arthur Machen

H.P. Lovecraft
```

---

# Discovery Model

Podstawowy model eksploracji.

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

# Current Scope

Aktualny zakres projektu.

---

## Literary Focus

```text
Gothic Horror

Weird Fiction

Cosmic Horror
```

---

## Core Authors

```text
Edgar Allan Poe

Sheridan Le Fanu

Arthur Machen

Robert W. Chambers

Lord Dunsany

H.P. Lovecraft
```

---

## Primary Discovery Path

```text
Birth Of Cosmic Horror
```

---

# Architecture Principles

Najważniejsze zasady projektu.

---

## Principle 1

Semantics Over Metadata

---

Znaczenie ważniejsze od metadanych.

---

## Principle 2

Relations Over Attributes

---

Relacje ważniejsze od pól.

---

## Principle 3

Discovery Over Cataloging

---

Odkrywanie ważniejsze od katalogowania.

---

## Principle 4

Ideas Drive The Graph

---

Idee są centralnym elementem modelu.

---

## Principle 5

Text Layer Is Separate

---

Knowledge Graph

≠

Text Layer

---

# Current State

Graph Schema:

```text
v1.1
```

---

Status:

```text
Stable
```

---

Reference Cluster:

```text
Edgar Allan Poe
```

---

Project Phase:

```text
Arcana Core Dataset
```

---

Next Author:

```text
Sheridan Le Fanu
```

---

# Document Map

Dokumentacja projektu.

---

## Foundation

```text
01_PROJECT_CONTEXT.md

02_GRAPH_SCHEMA.md

03_ONTOLOGY_GUIDE.md

04_DATA_VALIDATION.md
```

---

## Project Governance

```text
05_CONTRIBUTING.md

06_ROADMAP.md

07_DATASET_STATUS.md

08_DESIGN_DECISIONS.md
```

---

## Engines

```text
09_DISCOVERY_ENGINE.md

10_LITERARY_DNA.md

11_RECOMMENDATION_ENGINE.md

12_USER_PROFILE.md
```

---

## Infrastructure

```text
13_RELATIONS_GUIDE.md

14_TEXT_LAYER.md
```

---

# Final Principle

Arcana nie jest bazą książek.

Arcana nie jest encyklopedią.

Arcana jest systemem odkrywania znaczeń.

Każdy element architektury istnieje po to, aby umożliwić użytkownikowi przejście od:

```text
pojedynczego autora
```

do:

```text
sieci idei, motywów, archetypów
i ścieżek intelektualnej eksploracji.
```

To jest nadrzędny cel całej architektury Arcana.
