# Ontology Guide

Status: Active

Version: 1.1

Purpose:

Dokument wyjaśnia znaczenie poszczególnych bytów ontologicznych oraz sposób ich poprawnego używania podczas rozwoju Arcana Dataset.

Ten dokument należy traktować jako praktyczny przewodnik interpretacji ontologii.

---

# Najważniejsza zasada

Arcana nie jest katalogiem książek.

Arcana jest grafem znaczeń.

Podstawowa ścieżka semantyczna:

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

Każdy poziom odpowiada na inne pytanie.

---

# IDEA

## Pytanie

```text
O czym jest historia?
```

Idea reprezentuje znaczenie.

Nie jest bohaterem.

Nie jest wydarzeniem.

Nie jest miejscem.

Jest abstrakcyjną koncepcją.

---

## Przykłady

```text
Madness

Forbidden Knowledge

Hidden Truth

Unknown World

Cosmic Indifference
```

---

## Test

Jeżeli można powiedzieć:

```text
Ta historia opowiada o...
```

to prawdopodobnie mówimy o IDEI.

Przykład:

```text
Ta historia opowiada o szaleństwie.
```

---

# MOTIF

## Pytanie

```text
Jak idea jest pokazana?
```

Motyw jest konkretnym narzędziem narracyjnym.

Jest bardziej materialny od idei.

Motyw jest często:

- obiektem
- wydarzeniem
- sytuacją
- wzorcem fabularnym

---

## Przykłady

```text
Forbidden Book

Isolation

Journey Into Unknown

Abandoned Mansion

Unreliable Narrator
```

---

## Test

Jeżeli można powiedzieć:

```text
Autor pokazuje tę ideę poprzez...
```

to prawdopodobnie mówimy o MOTYWIE.

Przykład:

```text
Autor pokazuje szaleństwo poprzez
niewiarygodnego narratora.
```

---

# ARCHETYPE

## Pytanie

```text
Kim jest bohater?
```

Archetyp opisuje rolę narracyjną.

Nie opisuje idei.

Nie opisuje wydarzenia.

Opisuje typ bohatera.

---

## Przykłady

```text
Lonely Explorer

Mad Scholar

Seeker Of Forbidden Truth

Unreliable Observer

Fallen Aristocrat
```

---

## Test

Jeżeli można powiedzieć:

```text
Ten bohater jest...
```

to prawdopodobnie mówimy o ARCHETYPIE.

Przykład:

```text
Ten bohater jest Samotnym Odkrywcą.
```

---

# WORK

## Pytanie

```text
W jakim dziele występują
idee, motywy i archetypy?
```

WORK reprezentuje konkretny utwór literacki.

---

## Przykłady

```text
The Fall Of The House Of Usher

The Black Cat

Arthur Gordon Pym
```

---

# AUTHOR

## Pytanie

```text
Kto stworzył dzieło?
```

Autor jest źródłem dzieł.

Jednak w Arcana autor jest również:

- nośnikiem idei
- nośnikiem archetypów
- uczestnikiem ewolucji literatury

---

# Najczęstszy błąd

## Błędne modelowanie

```text
Poe
↓
Arthur Gordon Pym
```

---

## Poprawne modelowanie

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

# Różnica między IDEA i MOTIF

To najczęstsze źródło błędów.

---

## Forbidden Knowledge

To IDEA.

---

## Forbidden Book

To MOTIF.

---

Dlaczego?

Ponieważ:

```text
Forbidden Knowledge
```

jest znaczeniem.

Natomiast:

```text
Forbidden Book
```

jest sposobem pokazania tego znaczenia.

---

# Różnica między MOTIF i ARCHETYPE

Drugie najczęstsze źródło błędów.

---

## Unreliable Narrator

To MOTIF.

---

## Unreliable Observer

To ARCHETYPE.

---

Dlaczego?

Ponieważ:

```text
Unreliable Narrator
```

jest techniką narracyjną.

---

Natomiast:

```text
Unreliable Observer
```

opisuje bohatera.

---

# Różnica między IDEA i ARCHETYPE

---

## Forbidden Knowledge

To IDEA.

---

## Mad Scholar

To ARCHETYPE.

---

Dlaczego?

```text
Forbidden Knowledge
```

odpowiada:

"O czym?"

---

Natomiast:

```text
Mad Scholar
```

odpowiada:

"Kim?"

---

# Przykład pełnego łańcucha

## Tell-Tale Heart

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

## Arthur Gordon Pym

```text
Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Idea → Motif → Archetype

Nie należy mylić kierunku relacji.

Przykład:

```text
Forbidden Knowledge
↓
Forbidden Book
↓
Mad Scholar
```

---

Inny przykład:

```text
Human Fragility
↓
Family Decay
↓
Fallen Aristocrat
```

---

# Discovery Paths

Discovery Path nie jest gatunkiem.

Discovery Path nie jest listą książek.

---

Discovery Path jest:

```text
kuratorską trasą eksploracji grafu
```

---

Przykład:

```text
Birth Of Cosmic Horror
```

łączy:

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

# Literary Movements

Movement nie jest Idea.

Movement nie jest Discovery Path.

---

Movement odpowiada:

```text
Do jakiej tradycji literackiej
należy autor lub dzieło?
```

---

Przykłady:

```text
Gothic Horror

Weird Fiction
```

---

# Relacje

Relacje są pełnoprawnymi bytami.

---

Nie zapisujemy:

```yaml
author:
  influenced: lovecraft
```

---

Zapisujemy:

```yaml
source: author_edgar_allan_poe

target: author_hp_lovecraft

relation_type: INFLUENCED

weight: 92

confidence: CONFIRMED
```

---

# Złota zasada

Jeżeli jakieś połączenie wymaga:

```yaml
weight

confidence

importance

sources
```

powinno być relacją.

Nigdy polem obiektu.

---

# Model semantyczny Poego

Referencyjny przykład Arcany.

---

## Linia psychologiczna

```text
Madness
↓
Guilt

Obsession

Unreliable Narrator
↓
Unreliable Observer
↓
Tell-Tale Heart
```

---

## Linia eksploracyjna

```text
Unknown World
↓
Journey Into Unknown
↓
Lonely Explorer
↓
Arthur Gordon Pym
```

---

# Jak tworzyć nowe obiekty

Przed dodaniem nowego elementu zawsze zadaj pytanie:

---

## Czy opisuję znaczenie?

```text
IDEA
```

---

## Czy opisuję sposób pokazania znaczenia?

```text
MOTIF
```

---

## Czy opisuję typ bohatera?

```text
ARCHETYPE
```

---

## Czy opisuję konkretne dzieło?

```text
WORK
```

---

## Czy opisuję twórcę?

```text
AUTHOR
```

---

# Ontologia > Metadane

W Arcana:

```text
Idea
>
Motif
>
Archetype
>
Metadata
```

Znaczenie jest ważniejsze od danych bibliograficznych.

To jest fundamentalna zasada całego projektu.

---

# Summary

Najkrótsza możliwa definicja:

```text
IDEA

= o czym jest historia

MOTIF

= jak została pokazana

ARCHETYPE

= kim jest bohater

WORK

= gdzie to występuje

AUTHOR

= kto to stworzył
```

Jeżeli ta zasada jest zachowana, ontologia Arcany pozostaje spójna.