# Arcana Dataset Repository

> Source of Truth dla Arcana Knowledge Graph

Arcana Dataset jest centralnym repozytorium wiedzy projektu Arcana.

Repozytorium nie jest bazą danych.

Repozytorium jest:

- źródłem prawdy (Source of Truth)
- wersjonowaną bazą wiedzy
- fundamentem Arcana Knowledge Graph
- wejściem dla generatorów grafu, API, Discovery Engine oraz Literary DNA Engine

---

# Cele projektu

Arcana buduje:

- semantyczny graf historii fantastyki
- system Discovery Paths
- Literary DNA Engine
- Timeline Discovery Engine
- Arcana Scholar

Repozytorium zawiera wyłącznie wiedzę kuratorską.

Nie zawiera logiki aplikacji.

---

# Struktura repozytorium

```text
arcana-dataset/
│
├── README.md
│
├── schemas/
│
├── authors/
├── works/
├── ideas/
├── motifs/
├── archetypes/
│
├── universes/
├── characters/
├── locations/
├── artifacts/
├── organizations/
├── deities/
│
├── movements/
├── genres/
├── eras/
│
├── discovery-paths/
├── narrative-paths/
│
├── relations/
│
├── interpretations/
├── chronology/
│
├── metadata/
│
├── imports/
│
└── docs/
```

---

# Katalogi domenowe

## authors/

Autorzy.

Przykłady:

```text
authors/

├── edgar-allan-poe.yaml
├── hp-lovecraft.yaml
├── arthur-machen.yaml
└── robert-w-chambers.yaml
```

---

## works/

Dzieła literackie.

```text
works/

├── call-of-cthulhu.yaml
├── the-king-in-yellow.yaml
├── the-great-god-pan.yaml
└── ...
```

---

## ideas/

Kluczowe idee i koncepcje.

```text
ideas/

├── forbidden-knowledge.yaml
├── cosmic-indifference.yaml
├── unknowable-universe.yaml
└── ...
```

---

## motifs/

Motywy fabularne.

```text
motifs/

├── forbidden-book.yaml
├── hidden-library.yaml
├── secret-cult.yaml
└── ...
```

---

## archetypes/

Archetypy narracyjne.

```text
archetypes/

├── lonely-explorer.yaml
├── seeker-of-forbidden-truth.yaml
├── mad-scholar.yaml
└── ...
```

---

## universes/

Uniwersa.

```text
universes/

├── cthulhu-mythos.yaml
├── dreamlands.yaml
├── hyboria.yaml
└── ...
```

---

## characters/

Postacie.

```text
characters/

├── cthulhu.yaml
├── conan.yaml
├── randolph-carter.yaml
└── ...
```

---

## locations/

Lokacje.

```text
locations/

├── arkham.yaml
├── innsmouth.yaml
├── carcosa.yaml
└── ...
```

---

## artifacts/

Artefakty.

```text
artifacts/

├── necronomicon.yaml
├── pallid-mask.yaml
└── ...
```

---

## organizations/

Organizacje.

```text
organizations/

├── miskatonic-university.yaml
└── ...
```

---

## deities/

Bóstwa.

```text
deities/

├── azathoth.yaml
├── yog-sothoth.yaml
└── ...
```

---

## movements/

Nurty literackie.

```text
movements/

├── weird-fiction.yaml
├── gothic-horror.yaml
├── cosmic-horror.yaml
└── ...
```

---

## genres/

Gatunki.

```text
genres/

├── horror.yaml
├── fantasy.yaml
├── science-fiction.yaml
└── ...
```

---

## eras/

Epoki historyczne.

```text
eras/

├── victorian-era.yaml
├── pulp-era.yaml
└── ...
```

---

# Discovery Layer

## discovery-paths/

Ścieżki odkrywania.

Przykłady:

```text
discovery-paths/

├── birth-of-cosmic-horror.yaml
├── road-to-lovecraft.yaml
├── history-of-forbidden-knowledge.yaml
└── ...
```

---

## narrative-paths/

Ścieżki narracyjne.

Przykłady:

```text
narrative-paths/

├── cthulhu-mythos.yaml
├── conan.yaml
├── dreamlands.yaml
└── ...
```

---

# Graph Layer

## relations/

Relacje między bytami.

Struktura:

```text
relations/

├── author-to-author.yaml
├── author-to-work.yaml
├── author-to-idea.yaml
├── work-to-idea.yaml
├── work-to-motif.yaml
├── universe-relations.yaml
├── movement-relations.yaml
└── path-relations.yaml
```

Każda relacja zawiera:

```yaml
source
target
relation_type

weight

confidence

importance

sources

curator_comment

version
```

---

# Interpretation Layer

## interpretations/

Interpretacje idei.

Przykład:

```text
interpretations/

├── forbidden-knowledge.yaml
├── cosmic-indifference.yaml
└── ...
```

Pozwala przechowywać wiele współistniejących interpretacji idei.

---

# Timeline Layer

## chronology/

Dane dla Timeline Discovery Engine.

```text
chronology/

├── literary-history.yaml
├── weird-fiction-timeline.yaml
└── ...
```

---

# Metadata Layer

## metadata/

Globalne definicje systemowe.

```text
metadata/

├── ontology-version.yaml
├── confidence-levels.yaml
├── relation-types.yaml
├── discovery-difficulty.yaml
├── influence-score-rules.yaml
└── literary-dna-rules.yaml
```

---

# Schemas

## schemas/

Definicje struktur plików.

```text
schemas/

├── author.schema.yaml
├── work.schema.yaml
├── idea.schema.yaml
├── motif.schema.yaml
├── relation.schema.yaml
└── path.schema.yaml
```

Każdy plik domenowy powinien spełniać odpowiedni schema contract.

---

# Imports

## imports/

Surowe dane wejściowe.

Nie są źródłem prawdy.

Przykłady:

```text
imports/

├── gutenberg/
├── wikipedia/
├── manual-research/
└── ai-enrichment/
```

Po przetworzeniu dane trafiają do właściwych katalogów.

---

# Dokumentacja

## docs/

Dokumentacja projektu.

```text
docs/

├── vision.md
├── ontology-v1.md
├── graph-schema-v1.md
├── dataset-guidelines.md
├── literary-dna.md
└── contributor-guide.md
```

---

# MVP Scope

## Autorzy

15-20

---

## Dzieła

100-150

---

## Idee

40-60

---

## Motywy

50-80

---

## Archetypy

20-40

---

## Discovery Paths

10-15

---

## Narrative Paths

3-5

---

## Relacje

2000-5000 wysokiej jakości relacji

---

# Build Order

## Etap 1

```text
authors/
works/
ideas/
relations/
discovery-paths/
```

---

## Etap 2

```text
motifs/
archetypes/
universes/
```

---

## Etap 3

```text
interpretations/
chronology/
```

---

## Etap 4

```text
Literary DNA
Arcana Scholar
Recommendation Engine
```

---

# Repository Principles

1. Relacje są równie ważne jak węzły.
2. Wiedza może posiadać wiele interpretacji.
3. Wszystkie ważne relacje posiadają źródła.
4. Graf rozwija się poprzez wersjonowanie.
5. Arcana nie przechowuje prawdy absolutnej.
6. Arcana przechowuje poziomy pewności wiedzy.
7. Knowledge Graph jest najcenniejszym aktywem projektu.

---

**Repository Version:** 1.0  
**Status:** Approved Draft