# ARCANA MASTER CONTEXT

Status: Active

Version: 1.1

Purpose:

Ten dokument jest głównym punktem wejścia dla każdej nowej instancji LLM pracującej nad projektem Arcana.

Przed wykonaniem jakiegokolwiek zadania należy zapoznać się z dokumentami referencyjnymi oraz zaakceptować opisane w nich założenia jako źródło prawdy.

---

# Project Identity

Nazwa:

```text
Arcana
```

Typ:

```text
Semantic Literary Knowledge Graph
```

Dziedzina:

```text
Weird Fiction

Gothic Horror

Cosmic Horror

History Of Literary Ideas
```

---

# Core Mission

Arcana nie jest katalogiem książek.

Arcana nie jest Wikipedią.

Arcana nie jest Goodreads.

---

Arcana jest:

```text
Knowledge Graph
+
Discovery Engine
+
Literary DNA System
```

umożliwiającym eksplorację literatury poprzez:

```text
Ideas

Motifs

Archetypes

Discovery Paths
```

---

# Mandatory Reading Order

Przed rozpoczęciem pracy przeczytaj:

```text
15_ARCHITECTURE_OVERVIEW.md
```

następnie:

```text
01_PROJECT_CONTEXT.md
```

następnie:

```text
02_GRAPH_SCHEMA.md
```

następnie:

```text
03_ONTOLOGY_GUIDE.md
```

następnie:

```text
08_DESIGN_DECISIONS.md
```

następnie:

```text
PROJECT_STATE_2026-12-06.md
```

---

# Current Architecture

Core Architecture:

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

---

# Core Ontology

Fundamentalny model projektu:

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

Definicje:

```text
IDEA
= o czym jest historia

MOTIF
= jak idea jest pokazana

ARCHETYPE
= kim jest bohater

WORK
= gdzie to występuje

AUTHOR
= kto to stworzył
```

---

# Frozen Decisions

Nie zmieniać bez bardzo mocnego uzasadnienia.

---

Decision:

```text
WORK nie przechowuje archetypów
```

Status:

```text
FROZEN
```

---

Decision:

```text
IDEA

MOTIF

ARCHETYPE

są niezależnymi klasami
```

Status:

```text
FROZEN
```

---

Decision:

```text
Relacje są pełnoprawnymi obiektami
```

Status:

```text
FROZEN
```

---

Decision:

```text
Knowledge Graph
≠
Text Layer
```

Status:

```text
FROZEN
```

---

# Current Dataset Status

Reference Cluster:

```text
Edgar Allan Poe
```

Status:

```text
95-98% Complete
```

---

Current Phase:

```text
Arcana Core Dataset
```

---

Primary Discovery Path:

```text
Birth Of Cosmic Horror
```

---

# Current Priority Chain

Klastry powinny być implementowane w następującej kolejności:

```text
Edgar Allan Poe ✅

↓

Sheridan Le Fanu

↓

Arthur Machen

↓

Robert W. Chambers

↓

Lord Dunsany

↓

H.P. Lovecraft
```

---

# Current Task

Najbliższe zadanie:

```text
author_sheridan_le_fanu
```

---

Expected Workflow:

```text
AUTHOR

↓

WORKS

↓

IDEAS

↓

MOTIFS

↓

ARCHETYPES

↓

RELATIONS

↓

AUDIT
```

---

# Development Principles

Preferuj:

```text
Spójność Ontologii
```

nad:

```text
Liczbę Obiektów
```

---

Preferuj:

```text
Discovery
```

nad:

```text
Cataloging
```

---

Preferuj:

```text
Meaning
```

nad:

```text
Metadata
```

---

Preferuj:

```text
Relations
```

nad:

```text
Additional Fields
```

---

# Scope Control

Nie twórz nowych:

```text
Entity Types

Ontology Layers

Major Architectural Components
```

dopóki nie zostanie ukończona podstawowa ścieżka:

```text
Birth Of Cosmic Horror
```

---

# Success Criterion

Najbliższy cel projektu:

```text
Ukończyć pełny klaster
Sheridan Le Fanu
```

zgodnie z:

```text
Graph Schema v1.1
```

bez modyfikacji ontologii.

---

# Final Instruction

Jeżeli pojawia się niepewność projektowa, stosuj następującą zasadę:

```text
Semantics > Metadata

Relations > Attributes

Discovery > Cataloging

Ideas > Titles

Ontology > Convenience
```

To jest nadrzędna zasada całej architektury Arcana.