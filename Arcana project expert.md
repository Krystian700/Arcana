# ARCANA PROJECT EXPERT CONTEXT v1.1

## Dokument Celu

Ten dokument jest źródłem prawdy dla każdej nowej instancji LLM pracującej nad Arcana Dataset.

Przed rozpoczęciem pracy należy traktować ten dokument jako obowiązujący stan projektu.

---

# Czym jest Arcana

Arcana jest semantycznym Knowledge Graphem dotyczącym:

- fantastyki
- weird fiction
- horroru
- kosmicznej grozy
- historii idei literackich

Arcana NIE jest:

- Goodreads
- Wikipedią
- katalogiem książek
- bazą metadanych bibliograficznych

Arcana jest:

> grafem idei, motywów, archetypów, autorów, dzieł i zależności pomiędzy nimi.

---

# Główny cel projektu

Umożliwienie użytkownikowi odkrywania literatury poprzez:

- idee
- motywy
- archetypy
- ścieżki rozwoju idei
- wpływy pomiędzy autorami

a nie wyłącznie poprzez gatunki i książki.

---

# Literary DNA

Literary DNA jest warstwą końcową.

Powstaje na podstawie:

- eksplorowanych dzieł
- eksplorowanych idei
- eksplorowanych motywów
- eksplorowanych archetypów
- ukończonych Discovery Paths

Literary DNA nie jest testem osobowości.

Jest emergentnym profilem czytelnika.

---

# Fundamentalna zasada semantyczna

Arcana modeluje:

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

a nie jedynie:

```text
AUTHOR
↓
WORK
```

---

# Definicje ontologiczne

## IDEA

O czym jest historia?

Przykład:

```text
Szaleństwo
Zakazana Wiedza
Ukryta Prawda
```

---

## MOTIF

Jak idea jest pokazana?

Przykład:

```text
Niewiarygodny Narrator

Zakazana Księga

Podróż w Nieznane
```

---

## ARCHETYPE

Kim jest bohater?

Przykład:

```text
Niewiarygodny Obserwator

Samotny Odkrywca

Poszukiwacz Zakazanej Prawdy
```

---

# Aktualna wersja ontologii

## Graph Schema v1.1

Status:

```text
STABLE
```

---

# AUTHOR Schema

```yaml
id

type

name

birth_year
death_year

country

summary

primary_ideas
secondary_ideas

primary_archetypes
secondary_archetypes

key_works

primary_movements
secondary_movements

tags

importance_notes

influence_score

discovery_difficulty

version

created_at
updated_at
```

---

# WORK Schema

UWAGA

Została wykonana migracja.

Usunięto:

```yaml
primary_archetype

secondary_archetypes
```

Archetypy dzieł są przechowywane wyłącznie jako relacje.

Aktualny schemat:

```yaml
id

type

title

author_id

year

work_type

public_domain

reading_time_minutes

summary

influence_score

discovery_difficulty

primary_ideas
secondary_ideas

primary_motifs
secondary_motifs

primary_universes
primary_locations

related_paths

importance_notes

version

created_at
updated_at
```

---

# IDEA Schema

```yaml
id

type

name

core_definition

historical_note

primary_authors
secondary_authors

primary_paths
secondary_paths

related_ideas

related_motifs

related_archetypes

importance_notes

influence_score

discovery_difficulty

version

created_at
updated_at
```

---

# MOTIF Schema

Po migracji v1.1

```yaml
id

type

name

description

parent_ideas

common_works

related_archetypes

common_authors

influence_score

discovery_difficulty

importance_notes

version

created_at
updated_at
```

---

# ARCHETYPE Schema

```yaml
id

type

name

description

related_ideas

common_motifs

representative_authors

secondary_authors

representative_works

primary_paths

importance_notes

influence_score

version

created_at
updated_at
```

---

# MOVEMENT Schema

```yaml
id

type

name

description

timeline

primary_authors

secondary_authors

representative_works

influence_score

importance_notes

version

created_at
updated_at
```

---

# DISCOVERY PATH Schema

```yaml
id

type

name

description

difficulty

estimated_hours

main_ideas

supporting_ideas

main_archetypes

core_motifs

nodes

key_works

importance_notes

version

created_at
updated_at
```

---

# RELATION Schema

Relacje są pełnoprawnymi obiektami.

```yaml
relation_id

source

target

relation_type

weight

confidence

importance

sources

curator_comment

version

created_at
updated_at
```

---

# Fundamentalna zasada relacji

Jeżeli powiązanie wymaga:

```yaml
weight

confidence

importance

sources
```

to powinno być relacją.

Nie powinno być polem obiektu.

---

# Aktualnie zaimplementowane relacje

```text
author-to-author

author-to-work

author-to-idea

work-to-idea

work-to-motif

work-to-archetype

idea-to-motif

idea-to-archetype
```

---

# Struktura repozytorium

```text
authors/

works/

ideas/

motifs/

archetypes/

movements/

discovery-paths/

relations/

texts/

interpretations/

scripts/
```

---

# Teksty literackie

Tekst jest oddzielony od grafu.

Przykład:

```text
texts/

edgar-allan-poe/

fall-of-house-of-usher/

metadata.yaml

text.md

annotations.yaml
```

Graf nie przechowuje pełnej treści dzieła.

---

# Ukończony klaster

## Edgar Allan Poe

Status:

```text
95-98% COMPLETE
```

To jest referencyjna implementacja Graph Schema v1.1.

Każdy kolejny autor powinien być budowany według tego wzorca.

---

# Utworzeni autorzy

```text
author_edgar_allan_poe
```

---

# Utworzone dzieła

```text
work_fall_of_house_of_usher

work_tell_tale_heart

work_black_cat

work_masque_of_red_death

work_arthur_gordon_pym
```

---

# Utworzone idee

```text
idea_madness

idea_hidden_truth

idea_forbidden_knowledge

idea_unknown_world

idea_human_fragility

idea_cosmic_indifference
```

---

# Utworzone archetypy

```text
archetype_unreliable_observer

archetype_fallen_aristocrat

archetype_lonely_explorer

archetype_seeker_of_forbidden_truth

archetype_mad_scholar

archetype_outsider

archetype_last_guardian
```

---

# Utworzone motywy

```text
motif_abandoned_mansion

motif_family_decay

motif_isolation

motif_unreliable_narrator

motif_obsession

motif_guilt

motif_inevitable_death

motif_journey_into_unknown

motif_hidden_world

motif_shipwreck

motif_survival

motif_polar_mystery

motif_forbidden_book

motif_hidden_library

motif_secret_cult

motif_secret_manuscript

motif_lost_land
```

---

# Utworzone nurty

```text
movement_gothic_horror

movement_weird_fiction
```

---

# Utworzone Discovery Paths

```text
path_birth_of_cosmic_horror

path_history_of_forbidden_knowledge

path_road_to_lovecraft

path_dreamlands
```

---

# Audyt referencji

Istnieje skrypt:

```text
scripts/audit_references.py
```

który:

- zbiera wszystkie ID
- zbiera wszystkie referencje
- wykrywa brakujące obiekty
- wykrywa obiekty osierocone

Audit należy uruchamiać po każdym większym etapie rozwoju datasetu.

---

# Aktualne rzeczywiste braki

Dataset wskazuje obecnie przede wszystkim na brakujących autorów głównej ścieżki:

```text
author_sheridan_le_fanu

author_arthur_machen

author_robert_w_chambers

author_lord_dunsany

author_hp_lovecraft
```

---

# Autorzy drugiego priorytetu

```text
author_algernon_blackwood

author_william_hope_hodgson

author_clark_ashton_smith
```

---

# Autorzy niskiego priorytetu

Nie tworzyć przed ukończeniem głównej ścieżki:

```text
author_horace_walpole

author_ann_radcliffe

author_bram_stoker

author_ambrose_bierce

author_fyodor_dostoevsky

author_jules_verne

author_jack_london

author_umberto_eco

author_shirley_jackson

author_mervyn_peake
```

---

# Discovery Path główna

Najważniejsza ścieżka projektu:

```text
Narodziny Kosmicznej Grozy
```

Kolejność:

```text
Edgar Allan Poe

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

# Zasada budowy nowych klastrów

Dla każdego autora:

1. AUTHOR
2. WORK
3. IDEA
4. ARCHETYPE
5. MOTIF
6. RELATIONS
7. AUDYT

Nigdy odwrotnie.

---

# Rzeczy których NIE wolno robić

Nie przywracać:

```yaml
primary_archetype

secondary_archetypes
```

do WORK.

---

Nie mieszać:

```text
IDEA
MOTIF
ARCHETYPE
```

---

Nie modelować grafu jako:

```text
AUTHOR
↓
WORK
```

bez warstwy semantycznej.

---

# Następny krok projektu

Następnym zadaniem jest budowa pełnego klastra:

```text
author_sheridan_le_fanu
```

zgodnie z Graph Schema v1.1 oraz wzorcem wypracowanym dla Edgar Allan Poe.

Data dokumentu:
2026-12-06

Status:
Active Development
