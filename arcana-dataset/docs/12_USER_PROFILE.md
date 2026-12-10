# User Profile

Status: Architecture Design

Version: 1.1

Purpose:

User Profile jest warstwą odpowiedzialną za modelowanie zainteresowań użytkownika w Arcana.

Stanowi fundament dla:

- Literary DNA
- Discovery Engine
- Recommendation Engine
- Personalized Discovery Paths

User Profile nie przechowuje danych osobowych.

User Profile przechowuje historię eksploracji wiedzy.

---

# Vision

Większość platform opisuje użytkownika przez:

```text
Books Read

Ratings

Reviews
```

Arcana opisuje użytkownika przez:

```text
Ideas

Motifs

Archetypes

Discovery Paths
```

---

# Core Principle

Profil użytkownika nie opisuje:

```text
Kim jesteś.
```

Opisuje:

```text
Co eksplorujesz.
```

---

# Architectural Position

```text
Knowledge Graph
↓
Discovery Engine
↓
User Activity
↓
User Profile
↓
Literary DNA
↓
Recommendation Engine
```

User Profile jest centralnym magazynem sygnałów użytkownika.

---

# Profile Architecture

User Profile składa się z sześciu warstw.

---

## Layer 1

### Activity Layer

Przechowuje surowe zdarzenia użytkownika.

Przykłady:

```yaml
Viewed Work

Viewed Author

Viewed Idea

Viewed Motif

Viewed Archetype

Started Discovery Path

Completed Discovery Path
```

---

## Layer 2

### Interaction Layer

Agreguje aktywność użytkownika.

Przykład:

```yaml
visited_authors: 14

explored_ideas: 28

completed_paths: 3
```

---

## Layer 3

### Interest Layer

Tworzy ranking zainteresowań.

Przykład:

```yaml
idea_unknown_world: 91

idea_hidden_truth: 84

idea_madness: 55
```

---

## Layer 4

### Cluster Layer

Grupuje zainteresowania użytkownika.

Przykład:

```yaml
exploration_cluster: 94

forbidden_knowledge_cluster: 86

psychological_horror_cluster: 52
```

---

## Layer 5

### Literary DNA Layer

Generuje profile interpretacyjne.

Przykład:

```text
Cartographer Of Unknown Worlds

Seeker Of Forbidden Truth
```

---

## Layer 6

### Recommendation Context Layer

Generuje dane wejściowe dla Recommendation Engine.

Przykład:

```yaml
high_confidence_interests

active_paths

recent_focus_area
```

---

# Stored Signals

System może przechowywać wyłącznie sygnały związane z eksploracją wiedzy.

---

## Work Signals

```yaml
Viewed Work

Completed Work

Bookmarked Work

Revisited Work
```

---

## Author Signals

```yaml
Viewed Author

Explored Author Cluster
```

---

## Idea Signals

Najważniejsza kategoria sygnałów.

```yaml
Viewed Idea

Saved Idea

Compared Ideas

Followed Idea Trail
```

---

## Motif Signals

```yaml
Viewed Motif

Expanded Motif Relations

Compared Motifs
```

---

## Archetype Signals

```yaml
Viewed Archetype

Expanded Archetype Relations

Compared Archetypes
```

---

## Discovery Path Signals

Najsilniejsze źródło sygnałów.

```yaml
Started Path

Progressed Path

Completed Path

Repeated Path
```

---

# Activity Event Model

Każda aktywność użytkownika jest przechowywana jako zdarzenie.

---

## Canonical Event Structure

```yaml
event_id:

event_type:

target_type:

target_id:

timestamp:
```

---

## Supported Event Types

```text
VIEW

OPEN

BOOKMARK

COMPARE

FOLLOW

SAVE

START_PATH

COMPLETE_PATH

REVISIT
```

---

# User Profile Object

## Canonical Structure

```yaml
user_id:

created_at:

updated_at:

status:

profile_version:

activity_summary:

interest_profile:

cluster_profile:

literary_dna:

active_paths:

completed_paths:

recommendation_context:
```

---

## Example

```yaml
user_id: user_123

created_at: 2026-12-06

last_activity: 2026-12-06

favorite_ideas:

  - idea_unknown_world

  - idea_forbidden_knowledge

favorite_motifs:

  - motif_journey_into_unknown

  - motif_forbidden_book

favorite_archetypes:

  - archetype_lonely_explorer

favorite_paths:

  - path_birth_of_cosmic_horror

literary_dna:

  - Cartographer Of Unknown Worlds

  - Seeker Of Forbidden Truth
```

---

# Interest Scores

Każdy obiekt może uzyskać score zainteresowania.

---

## Range

```text
0-100
```

---

## Interpretation

```text
90-100
Core Interest

70-89
Strong Interest

50-69
Moderate Interest

Below 50
Weak Interest
```

---

# Interest Calculation

Przykładowe wartości bazowe.

---

Viewed Object

```text
+1
```

---

Compared Object

```text
+5
```

---

Saved Object

```text
+8
```

---

Completed Work

```text
+10
```

---

Completed Discovery Path

```text
+20
```

---

Repeated Path Exploration

```text
+30
```

---

# Profile Objects

Oddzielne profile dla poszczególnych klas ontologicznych.

---

## Author Profile

```yaml
author_edgar_allan_poe: 90

author_arthur_machen: 65
```

---

## Work Profile

```yaml
work_arthur_gordon_pym: 94

work_black_cat: 51
```

---

## Idea Profile

Najważniejsza warstwa.

```yaml
idea_unknown_world: 95

idea_forbidden_knowledge: 88

idea_hidden_truth: 85
```

---

## Motif Profile

```yaml
motif_journey_into_unknown: 91

motif_hidden_world: 88

motif_forbidden_book: 84
```

---

## Archetype Profile

```yaml
archetype_lonely_explorer: 96

archetype_mad_scholar: 82

archetype_seeker_of_forbidden_truth: 88
```

---

## Discovery Path Profile

```yaml
path_birth_of_cosmic_horror: 100

path_dreamlands: 44
```

---

# Core Interests vs Active Interests

Profil powinien rozróżniać kilka poziomów zainteresowań.

---

## Core Interests

Najtrwalsze zainteresowania użytkownika.

Przykład:

```text
Forbidden Knowledge

Unknown World
```

---

## Active Interests

Aktualny obszar eksploracji.

Przykład:

```text
Dreamlands
```

---

## Emerging Interests

Nowe obszary zainteresowania.

---

## Declining Interests

Obszary, które stopniowo tracą znaczenie.

---

# Focus Detection

System powinien wykrywać aktualny focus użytkownika.

---

Przykład:

```text
Unknown World

↓

Journey Into Unknown

↓

Lonely Explorer
```

---

Wniosek:

```text
Exploration Cluster
```

---

# Temporal Decay Model

Profil nie jest statyczny.

Nowsze działania posiadają większą wagę.

---

Current Month

```text
100%
```

---

6 Months

```text
80%
```

---

12 Months

```text
60%
```

---

24 Months

```text
40%
```

---

Cel:

Profil powinien reprezentować aktualne zainteresowania użytkownika.

---

# Exploration Stages

System może identyfikować etap rozwoju użytkownika.

---

## Explorer

Charakterystyka:

```text
Many Views

Few Completions
```

---

## Investigator

Charakterystyka:

```text
Focused Idea Exploration
```

---

## Scholar

Charakterystyka:

```text
Deep Path Completion

Deep Cross-Link Exploration
```

---

## Cartographer

Charakterystyka:

```text
Cross-Domain Discovery

Complex Path Navigation
```

---

# Discovery Engine Integration

User Profile jest głównym konsumentem Discovery Engine.

---

Pipeline:

```text
Discovery Action
↓
Event
↓
User Profile
↓
Interest Update
```

---

# Literary DNA Integration

User Profile jest głównym źródłem danych dla Literary DNA.

---

Pipeline:

```text
User Profile
↓
Signal Aggregation
↓
DNA Generation
↓
DNA Evolution
```

---

# Recommendation Engine Integration

Recommendation Engine pobiera dane z:

```text
Interest Layer

Cluster Layer

Literary DNA Layer

Recommendation Context Layer
```

---

Przykład:

```text
Unknown World

↓

Journey Into Unknown

↓

Lord Dunsany
```

---

ponieważ użytkownik wykazuje wysokie zainteresowanie:

```text
Lonely Explorer
```

---

# Explainability

Każdy element profilu powinien być możliwy do wyjaśnienia.

---

Nigdy:

```text
AI thinks...
```

---

Zawsze:

```text
Unknown World

95

because:

Arthur Gordon Pym

↓

Journey Into Unknown

↓

Birth Of Cosmic Horror
```

---

# Privacy Principles

Arcana przechowuje wyłącznie dane eksploracyjne.

---

Forbidden:

```text
Political Profile

Psychological Profile

Medical Profile

Advertising Profile
```

---

Allowed:

```text
Knowledge Exploration Profile
```

---

# Future Extensions

Możliwe rozszerzenia:

```yaml
collections

bookmarks

annotations

notes

favorite_quotes

research_projects

personal_paths
```

---

# Success Metrics

User Profile jest gotowy gdy:

- poprawnie identyfikuje zainteresowania,
- ewoluuje wraz z użytkownikiem,
- wspiera Literary DNA,
- wspiera Recommendation Engine,
- wspiera Discovery Engine,
- pozostaje wyjaśnialny.

---

# Final Principle

User Profile nie odpowiada na pytanie:

```text
Kim jest użytkownik?
```

User Profile odpowiada:

```text
Jakie idee eksploruje?

Jakie motywy przyciągają uwagę?

Jakimi ścieżkami porusza się po grafie wiedzy?
```

To fundamentalna różnica pomiędzy Arcana a tradycyjnymi systemami książkowymi.