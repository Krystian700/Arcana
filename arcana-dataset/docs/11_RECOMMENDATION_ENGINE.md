# Recommendation Engine

Status: Architecture Design

Version: 1.1

Purpose:

Recommendation Engine jest warstwą odpowiedzialną za generowanie rekomendacji w Arcana.

W przeciwieństwie do tradycyjnych systemów rekomendacji książek, Arcana nie rekomenduje przede wszystkim książek.

Arcana rekomenduje:

- idee
- motywy
- archetypy
- ścieżki eksploracji
- dzieła
- autorów

w tej kolejności.

Recommendation Engine jest bezpośrednio zasilany przez:

- Knowledge Graph
- Discovery Engine
- User Profile
- Literary DNA

---

# Vision

Typowy system odpowiada:

```text
Jeżeli podobało Ci się X,
spodoba Ci się Y.
```

---

Arcana odpowiada:

```text
Interesują Cię idee takie jak X.

Oto najbardziej wartościowa ścieżka
ich dalszej eksploracji.
```

---

# Design Goal

Arcana Recommendation Engine nie został zaprojektowany do rekomendowania książek.

Został zaprojektowany do rekomendowania:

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

# Position In Architecture

```text
Knowledge Graph
↓
Discovery Engine
↓
User Profile
↓
Literary DNA
↓
Recommendation Engine
```

Recommendation Engine jest warstwą końcową.

Nigdy źródłową.

---

# Core Philosophy

Recommendation Engine jest zbudowany wokół znaczeń.

Nie wokół popularności.

---

## Traditional Recommendation

```text
Book
↓
Similar Book
```

---

## Arcana Recommendation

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

# Recommendation Hierarchy

Najwyższy priorytet:

```text
Ideas
```

---

Następnie:

```text
Motifs
```

---

Następnie:

```text
Archetypes
```

---

Następnie:

```text
Discovery Paths
```

---

Dopiero później:

```text
Works

Authors
```

---

# Recommendation Inputs

System korzysta z pięciu głównych źródeł danych.

---

# Source 1

## Literary DNA

Najważniejsze źródło.

---

Przykład:

```yaml
idea_unknown_world: 95

idea_hidden_truth: 88

archetype_lonely_explorer: 91
```

---

Weight:

```text
40%
```

---

# Source 2

## Discovery History

Historia eksploracji użytkownika.

---

Przykład:

```text
Visited Authors

Completed Paths

Viewed Ideas

Opened Works
```

---

Weight:

```text
25%
```

---

# Source 3

## Graph Structure

Topologia Knowledge Graph.

---

Przykład:

```text
Relation Strength

Relation Count

Graph Distance
```

---

Weight:

```text
20%
```

---

# Source 4

## Discovery Path Progress

Śledzenie postępów użytkownika.

---

Przykład:

```text
Path Completion

Path Continuation
```

---

Weight:

```text
10%
```

---

# Source 5

## Popularity

Najmniej istotny sygnał.

---

Weight:

```text
5%
```

---

Popularity nigdy nie może dominować wyniku.

---

# Recommendation Pipeline

## Step 1

Collect Signals

---

Pobierz:

```text
User Signals

DNA Signals

Path Signals
```

---

## Step 2

Expand Candidate Graph

---

Znajdź:

```text
Related Ideas

Related Motifs

Related Archetypes

Related Works

Related Authors
```

---

## Step 3

Rank Candidates

---

Dla każdego kandydata oblicz:

```text
Recommendation Score
```

---

## Step 4

Generate Explanations

---

Każda rekomendacja musi posiadać:

```text
WHY
```

---

## Step 5

Deliver Recommendations

---

W kolejności:

```text
Ideas

Motifs

Archetypes

Paths

Works

Authors
```

---

# Recommendation Score

Model bazowy.

---

## Formula

```text
Score

=
DNA Match
+
Graph Relevance
+
Path Relevance
+
Discovery Relevance
+
Novelty Adjustment
```

---

Normalized:

```text
0-100
```

---

# Scoring Ranges

## 90-100

```text
Exceptional Match
```

---

## 75-89

```text
Strong Match
```

---

## 60-74

```text
Relevant Match
```

---

## 40-59

```text
Weak Match
```

---

## Below 40

```text
Do Not Recommend
```

---

# Recommendation Categories

## Continue

Kontynuacja aktualnej eksploracji.

---

Example:

```text
Unknown World
↓
Journey Into Unknown
```

---

## Deepen

Pogłębianie istniejącego tematu.

---

Example:

```text
Madness
↓
Guilt
```

---

## Expand

Poszerzenie eksploracji.

---

Example:

```text
Hidden Truth
↓
Forbidden Knowledge
```

---

## Bridge

Połączenie dwóch klastrów.

---

Example:

```text
Forbidden Knowledge
↓
Hidden World
↓
Dreamlands
```

---

# Recommendation Types

## Idea Recommendation

Najważniejszy typ rekomendacji.

---

Current Interest:

```text
Forbidden Knowledge
```

---

Recommended:

```text
Hidden Truth
```

---

Reason:

```text
Strong semantic relationship
```

---

## Motif Recommendation

Current Interest:

```text
Unknown World
```

---

Recommended:

```text
Journey Into Unknown
```

---

Reason:

```text
Idea → Motif relation
```

---

## Archetype Recommendation

Current Interest:

```text
Forbidden Book
```

---

Recommended:

```text
Mad Scholar
```

---

Reason:

```text
Motif → Archetype relation
```

---

## Work Recommendation

Current Interest:

```text
Lonely Explorer
```

---

Recommended:

```text
Arthur Gordon Pym
```

---

Reason:

```text
Strong archetype implementation
```

---

## Author Recommendation

Current Interest:

```text
Edgar Allan Poe
```

---

Recommended:

```text
Arthur Machen
```

---

Reason:

```text
Shared ideas

Shared motifs

Influence chain
```

---

# Discovery Path Recommendations

Najwyższa wartość dla użytkownika.

---

Current Progress:

```text
Poe
```

---

Recommended:

```text
Birth Of Cosmic Horror
```

---

Reason:

```text
Natural continuation path
```

---

# Author Recommendation Logic

Autorzy są rekomendowani poprzez idee.

---

Nie:

```text
Poe
↓
Random Similar Author
```

---

Tak:

```text
Poe
↓
Unknown World
↓
Lonely Explorer
↓
Dunsany
```

---

# Work Recommendation Logic

Dzieła rekomendowane są poprzez archetypy.

---

Przykład:

```text
Mad Scholar
↓
The Great God Pan
```

---

Przykład:

```text
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Influence Recommendations

System powinien rekomendować wpływy.

---

Przykład:

```text
Poe
↓
Le Fanu
↓
Machen
```

---

zamiast:

```text
Poe
↓
Random Similar Author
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

System powinien preferować dłuższe semantyczne ścieżki.

---

# Discovery Path Ranking

Preferowane ścieżki:

```text
Strong Relations

Core Ideas

Core Motifs

Core Archetypes

High Path Relevance
```

---

Unikać:

```text
Weak Single Links
```

---

# Literary DNA Integration

Literary DNA jest głównym źródłem personalizacji.

---

Przykład:

Current DNA:

```text
Seeker Of Forbidden Truth
```

---

Recommended:

```text
Arthur Machen

The Great God Pan

Forbidden Book

History Of Forbidden Knowledge
```

---

Przykład:

Current DNA:

```text
Cartographer Of Unknown Worlds
```

---

Recommended:

```text
Lord Dunsany

Dreamlands

Unknown World Cluster
```

---

# Recommendation Object

Przykładowa struktura.

```yaml
recommendation_id:

target_type:

target_id:

score:

category:

explanation:

source_ideas:

source_motifs:

source_archetypes:

generated_at:
```

---

# Novelty Control

System nie powinien stale polecać znanych obiektów.

---

Novelty Bonus:

```text
Low Exposure
+
High Relevance
```

---

Przykład:

```text
Known Author
Score 80

Unknown Author
Score 78
```

---

Możliwe promowanie autora mniej znanego.

---

# Serendipity Layer

Cel:

Tworzenie wartościowych niespodzianek.

---

Przykład:

```text
Poe
↓
Madness
↓
Dostoevsky
```

---

Choć autorzy należą do różnych tradycji literackich.

---

# Recommendation Diversity

Top rekomendacje nie mogą być identyczne.

---

Nie:

```text
10 książek Lovecrafta
```

---

Tak:

```text
1 Author

1 Idea

1 Motif

1 Archetype

1 Discovery Path
```

---

# Negative Signals

System powinien uwzględniać także brak zainteresowania.

---

Przykład:

```text
Repeatedly Ignored Ideas
```

---

Efekt:

```text
Lower Recommendation Score
```

---

# Explainability Framework

Każda rekomendacja musi zawierać pełną ścieżkę uzasadnienia.

---

Forbidden:

```text
Recommended For You
```

bez wyjaśnienia.

---

Required:

```text
Recommended because:

Forbidden Knowledge
↓
Forbidden Book
↓
Mad Scholar
↓
Arthur Machen
```

---

Every recommendation must answer:

```text
Why?
```

---

# Future Recommendation Types

## Fragment Recommendation

```text
Specific Passage
```

---

## Annotation Recommendation

```text
Specific Interpretation
```

---

## Scholar Trail Recommendation

```text
Specific Research Path
```

---

## Cross-Domain Recommendation

```text
Idea
↓
Movement
↓
Historical Context
```

---

# Anti-Goals

System nie może optymalizować:

```text
Popularity

Sales

Ratings

Reviews

Engagement At Any Cost
```

---

System powinien optymalizować:

```text
Discovery

Understanding

Learning

Exploration

Meaning
```

---

# Success Metrics

Recommendation Engine jest skuteczny gdy użytkownik:

- odkrywa nowe idee,
- odkrywa nowych autorów,
- eksploruje nowe motywy,
- podąża za Discovery Paths,
- rozwija Literary DNA,
- rozszerza swoją mapę wiedzy.

---

# Failure Modes

System nie może:

```text
Promote Popularity Over Meaning

Promote Engagement Over Discovery

Become A Book Store

Become A Ratings Platform
```

---

# Final Principle

Traditional Recommendation Systems optimize:

```text
Consumption
```

Arcana Recommendation Engine optimizes:

```text
Discovery
```

Nie odpowiada:

```text
Co powinieneś przeczytać dalej?
```

Odpowiada:

```text
Co powinieneś odkryć dalej?
```

To fundamentalna różnica pomiędzy Arcana a klasycznymi systemami rekomendacji.