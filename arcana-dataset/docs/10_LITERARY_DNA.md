# Literary DNA

Status: Architecture Design

Version: 1.1

Purpose:

Literary DNA jest semantycznym profilem zainteresowań literackich użytkownika zbudowanym na podstawie eksploracji Arcana Knowledge Graph.

Stanowi fundament dla:

- Discovery Engine
- Recommendation Engine
- User Profile
- Personalized Discovery Paths

Literary DNA nie jest testem osobowości.

Literary DNA nie jest typologią psychologiczną.

Literary DNA nie klasyfikuje ludzi.

Literary DNA opisuje wzorce eksploracji idei literackich.

---

# Vision

Większość systemów rekomendacyjnych odpowiada:

```text
Lubisz książki podobne do...
```

Arcana odpowiada:

```text
Interesują Cię idee takie jak...
```

---

# Fundamental Principle

Literary DNA nie jest deklarowane.

Literary DNA jest odkrywane.

---

Nie pytamy użytkownika:

```text
Czy interesuje Cię Forbidden Knowledge?
```

---

Obserwujemy:

```text
Czyta Machena

↓

Eksploruje Forbidden Book

↓

Odwiedza Mad Scholar

↓

Kończy Discovery Path
History Of Forbidden Knowledge
```

---

Wniosek:

```text
Forbidden Knowledge
jest ważnym komponentem DNA.
```

---

# Definition

Literary DNA jest semantycznym profilem zainteresowań literackich użytkownika.

Nie opisuje:

```text
osobowości

charakteru

temperamentu

preferencji politycznych
```

---

Opisuje:

```text
idee

motywy

archetypy

ścieżki eksploracji
```

które konsekwentnie przyciągają uwagę użytkownika.

---

# Conceptual Model

Literary DNA powstaje z eksploracji grafu.

---

Nie istnieje:

```text
przed rozpoczęciem eksploracji
```

---

Pojawia się poprzez:

```text
Discovery Engine
↓
User Activity
↓
Interest Signals
↓
Literary DNA
```

---

# Sources Of Signals

Literary DNA budowane jest na podstawie sygnałów.

---

# Author Signals

```yaml
author_views

author_revisits

author_comparisons
```

---

# Work Signals

```yaml
work_views

work_reads

work_bookmarks

work_revisits
```

---

# Idea Signals

Najsilniejsza grupa sygnałów.

---

Przykład:

```yaml
idea_views

idea_follows

idea_comparisons

idea_trails
```

---

# Motif Signals

```yaml
motif_views

motif_relations_expanded
```

---

# Archetype Signals

```yaml
archetype_views

archetype_relations_expanded
```

---

# Discovery Path Signals

Najsilniejsza grupa sygnałów.

---

Przykład:

```yaml
started_path

completed_path

repeated_path
```

---

# Signal Weighting

Nie wszystkie działania mają taką samą wartość.

---

## Weak Signal

```text
View Object
```

Score:

```text
1
```

---

## Medium Signal

```text
Explore Object
```

Score:

```text
5
```

---

## Strong Signal

```text
Complete Work
```

Score:

```text
10
```

---

## Very Strong Signal

```text
Complete Discovery Path
```

Score:

```text
20
```

---

## Exceptional Signal

```text
Repeated Path Exploration
```

Score:

```text
30
```

---

# DNA Layers

Literary DNA składa się z pięciu warstw.

---

# Layer 1

## Idea DNA

Najważniejsza warstwa.

---

Pytanie:

```text
Jakie idee fascynują użytkownika?
```

---

Przykład:

```yaml
idea_unknown_world: 94

idea_forbidden_knowledge: 91

idea_hidden_truth: 82
```

---

Ta warstwa odpowiada za większość rekomendacji.

---

# Layer 2

## Motif DNA

Pytanie:

```text
Jakie formy narracyjne przyciągają użytkownika?
```

---

Przykład:

```yaml
motif_hidden_world: 86

motif_forbidden_book: 84

motif_journey_into_unknown: 91
```

---

# Layer 3

## Archetype DNA

Pytanie:

```text
Jacy bohaterowie fascynują użytkownika?
```

---

Przykład:

```yaml
archetype_lonely_explorer: 96

archetype_mad_scholar: 82

archetype_seeker_of_forbidden_truth: 88
```

---

# Layer 4

## Path DNA

Pytanie:

```text
Jakie obszary grafu eksploruje użytkownik?
```

---

Przykład:

```yaml
path_birth_of_cosmic_horror: 100

path_dreamlands: 74
```

---

# Layer 5

## Meta DNA

Najwyższy poziom interpretacji.

---

Przykład:

```text
Cartographer Of Unknown Worlds

Seeker Of Forbidden Truth
```

---

To właśnie ta warstwa jest prezentowana użytkownikowi.

---

# DNA Clusters

Pojedyncze idee są zbyt szczegółowe.

System powinien budować klastry.

---

## Forbidden Knowledge Cluster

```text
Forbidden Knowledge

Hidden Truth

Forbidden Book

Mad Scholar
```

---

## Exploration Cluster

```text
Unknown World

Journey Into Unknown

Lonely Explorer
```

---

## Psychological Horror Cluster

```text
Madness

Guilt

Obsession

Unreliable Narrator
```

---

## Decadent Ruin Cluster

```text
Family Decay

Abandoned Mansion

Fallen Aristocrat
```

---

# Reader Archetypes

To nie są archetypy literackie.

To archetypy czytelników.

---

## The Seeker Of Forbidden Truth

Dominujące sygnały:

```text
Forbidden Knowledge

Mad Scholar

Forbidden Book
```

---

## The Cartographer Of Unknown Worlds

Dominujące sygnały:

```text
Unknown World

Hidden World

Journey Into Unknown

Lonely Explorer
```

---

## The Witness Of Madness

Dominujące sygnały:

```text
Madness

Guilt

Obsession

Unreliable Narrator
```

---

## The Scholar Of Ruins

Dominujące sygnały:

```text
Family Decay

Abandoned Mansion

Fallen Aristocrat
```

---

## The Dream Walker

Dominujące sygnały:

```text
Dreamlands

Hidden World

Unknown World
```

---

# DNA Calculation Model

Najprostsza wersja.

---

## Step 1

Zbierz wszystkie sygnały.

---

## Step 2

Agreguj punkty dla:

```text
Ideas

Motifs

Archetypes

Paths
```

---

## Step 3

Policz rankingi.

---

Przykład:

```text
Forbidden Knowledge 93

Unknown World 89

Madness 64
```

---

## Step 4

Wygeneruj profil.

---

# Temporal Model

Literary DNA powinno ewoluować.

Starsze sygnały mają mniejszą wagę.

---

Current Year

```text
100%
```

---

1 Year

```text
75%
```

---

3 Years

```text
50%
```

---

5+ Years

```text
25%
```

---

Cel:

Profil powinien odzwierciedlać aktualne zainteresowania.

---

# DNA Evolution

DNA nie jest stałe.

---

Przykład:

2026

```text
Witness Of Madness
```

---

2028

```text
Cartographer Of Unknown Worlds
```

---

Historia zmian jest częścią profilu.

---

# Discovery Engine Integration

Discovery Engine wykorzystuje sygnały użytkownika.

---

Przepływ:

```text
Discovery Engine
↓
Signal Collection
↓
Literary DNA
```

---

# User Profile Integration

Literary DNA jest generowane na podstawie User Profile.

---

Pipeline:

```text
User Activity
↓
User Profile
↓
Literary DNA
```

---

# Recommendation Engine Integration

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

# Explainability Model

Każdy element Literary DNA musi być wyjaśnialny.

---

Nie wolno generować:

```text
Black Box Results
```

---

Każdy profil powinien posiadać:

## Why

Przykład:

```text
Cartographer Of Unknown Worlds

because:

Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
↓
Arthur Gordon Pym
↓
Birth Of Cosmic Horror
```

---

# Dataset Dependencies

Literary DNA zależy od:

```text
Authors

Works

Ideas

Motifs

Archetypes

Discovery Paths

Relations
```

---

Nie wymaga:

```text
Ratings

Reviews

Likes
```

---

# Privacy Principle

Literary DNA należy do użytkownika.

---

Arcana nie interpretuje DNA psychologicznie.

---

DNA opisuje:

```text
zainteresowania literackie
```

---

Nigdy:

```text
osobowość

charakter

temperament
```

---

# Future Extensions

W przyszłości DNA może uwzględniać:

```text
Reading History

Annotations

Quotes

Bookmarks

Collections

Notes

Research Projects
```

---

# Success Criterion

Literary DNA uznaje się za gotowe gdy:

1. Powstaje automatycznie.
2. Jest wyjaśnialne.
3. Jest stabilne.
4. Ewoluuje wraz z użytkownikiem.
5. Generuje trafniejsze rekomendacje niż klasyczne systemy książkowe.
6. Wspiera Discovery Engine.
7. Wspiera Recommendation Engine.

---

# Anti-Goals

Literary DNA nie może być:

```text
Testem osobowości

Horoskopem

Systemem psychologicznym

Modelem behawioralnym
```

---

# Final Principle

Arcana nie próbuje odpowiedzieć:

```text
Kim jest użytkownik?
```

Arcana próbuje odpowiedzieć:

```text
Jakie idee, motywy i archetypy
tworzą intelektualną mapę
jego literackich fascynacji?
```

To właśnie jest Literary DNA.