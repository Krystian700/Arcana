# Discovery Engine

Status: Planning

Version: 1.0

Purpose:

Dokument opisuje architekturę i zasady działania Discovery Engine.

Discovery Engine jest centralnym mechanizmem eksploracji Arcana.

Jego celem nie jest wyszukiwanie książek.

Jego celem jest odkrywanie idei.

---

# Vision

Większość systemów literackich odpowiada na pytanie:

```text
Co przeczytać?
```

Arcana odpowiada na pytanie:

```text
Co odkryć?
```

---

# Core Philosophy

Discovery Engine nie rekomenduje obiektów.

Discovery Engine rekomenduje ścieżki.

---

## Traditional Model

```text
Book
↓
Similar Book
↓
Similar Book
```

---

## Arcana Model

```text
Idea
↓
Motif
↓
Archetype
↓
Work
↓
Author
```

---

# Discovery Units

Podstawową jednostką eksploracji jest:

```text
Discovery Trail
```

---

Przykład:

```text
Forbidden Knowledge
↓
Forbidden Book
↓
Mad Scholar
↓
The Great God Pan
↓
Arthur Machen
```

---

# Discovery Directions

Discovery Engine działa wielokierunkowo.

---

## Author Discovery

```text
AUTHOR
↓
AUTHOR
```

Przykład:

```text
Poe
↓
Lovecraft
```

---

## Idea Discovery

```text
IDEA
↓
IDEA
```

Przykład:

```text
Hidden Truth
↓
Forbidden Knowledge
```

---

## Motif Discovery

```text
IDEA
↓
MOTIF
```

Przykład:

```text
Unknown World
↓
Journey Into Unknown
```

---

## Archetype Discovery

```text
MOTIF
↓
ARCHETYPE
```

Przykład:

```text
Forbidden Book
↓
Mad Scholar
```

---

## Work Discovery

```text
ARCHETYPE
↓
WORK
```

Przykład:

```text
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Primary Traversal Model

Standardowy przepływ użytkownika:

```text
AUTHOR
↓
IDEA
↓
MOTIF
↓
ARCHETYPE
↓
WORK
```

---

Przykład:

```text
Edgar Allan Poe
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

# Semantic Trails

Semantic Trail jest podstawowym produktem Discovery Engine.

---

## Example

```text
Madness
↓
Unreliable Narrator
↓
Unreliable Observer
↓
Tell-Tale Heart
```

---

Każdy element powinien być możliwy do kliknięcia.

---

# Discovery Paths

Najwyższy poziom eksploracji.

---

## Definition

Discovery Path jest kuratorską trasą przechodzącą przez wiele obiektów grafu.

---

## Example

### Birth Of Cosmic Horror

```text
Poe
↓
Le Fanu
↓
Machen
↓
Chambers
↓
Dunsany
↓
Lovecraft
```

---

# Exploration Modes

## Author Mode

Punkt startowy:

```text
AUTHOR
```

---

Przykład:

```text
Edgar Allan Poe
```

---

Odkrywane obiekty:

```text
Ideas

Works

Influences

Motifs

Archetypes
```

---

## Idea Mode

Punkt startowy:

```text
IDEA
```

---

Przykład:

```text
Forbidden Knowledge
```

---

Odkrywane obiekty:

```text
Motifs

Works

Authors

Paths
```

---

## Archetype Mode

Punkt startowy:

```text
ARCHETYPE
```

---

Przykład:

```text
Mad Scholar
```

---

Odkrywane obiekty:

```text
Works

Ideas

Motifs

Authors
```

---

## Path Mode

Punkt startowy:

```text
DISCOVERY_PATH
```

---

Przykład:

```text
Road To Lovecraft
```

---

Odkrywane obiekty:

```text
Authors

Ideas

Works

Movements
```

---

# Recommendation System

Discovery Engine nie powinien opierać się wyłącznie na podobieństwie.

---

## Weak Recommendation

```text
Users also liked...
```

---

## Strong Recommendation

```text
You explored:

Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer

Recommended:

Lord Dunsany
```

---

# Discovery Scores

Każdy obiekt może posiadać:

```text
Exploration Weight
```

---

Przykładowe źródła:

```text
Influence Score

Relation Weight

Path Inclusion

Idea Centrality
```

---

# Influence Chains

Discovery Engine powinien umożliwiać śledzenie wpływów.

---

## Example

```text
Poe
↓
Machen
↓
Chambers
↓
Lovecraft
```

---

## Example

```text
Hidden Truth
↓
Forbidden Knowledge
↓
Cosmic Indifference
```

---

# Multi-Hop Discovery

Najciekawsze rekomendacje często nie są bezpośrednie.

---

## One-Hop

```text
Poe
↓
Lovecraft
```

---

## Multi-Hop

```text
Poe
↓
Unknown World
↓
Journey Into Unknown
↓
Dunsany
↓
Dreamlands
↓
Lovecraft
```

---

Discovery Engine powinien preferować dłuższe,
semantycznie bogatsze ścieżki.

---

# Discovery Path Ranking

Preferowane ścieżki:

```text
Many Relations

Strong Weights

Core Ideas

Core Motifs

Core Archetypes
```

---

Unikać:

```text
Single Weak Link
```

---

# Future Integration

Discovery Engine będzie korzystał z:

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

W przyszłości również z:

```text
Texts

Annotations

Interpretations
```

---

# Literary DNA Integration

Każde działanie użytkownika generuje sygnał.

---

## Examples

```text
Visited Idea

Opened Work

Completed Path

Explored Motif

Followed Influence Chain
```

---

Discovery Engine będzie głównym źródłem danych dla Literary DNA.

---

# Success Criterion

Discovery Engine uznaje się za gotowy, gdy użytkownik może rozpocząć od dowolnego obiektu i w ciągu kilku kroków odkryć:

```text
Nowe Idee

Nowe Motywy

Nowych Autorów

Nowe Dzieła

Nowe Discovery Paths
```

bez korzystania z wyszukiwarki.

---

# Final Principle

Arcana Discovery Engine nie powinien odpowiadać:

```text
Co przeczytać dalej?
```

Powinien odpowiadać:

```text
Jaką ideę odkryć dalej?
```

To jest fundamentalna różnica pomiędzy Arcana a tradycyjnymi systemami rekomendacji książek.