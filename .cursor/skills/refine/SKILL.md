---
name: refine
description: Verfijnt de volgende stories tot de definitie van gereed. Gebruik deze skill na demofeedback, en op een uurlijkse tik wanneer minder dan twee stories Gereed zijn en er geen feedback openstaat.
---

# Refinement

Draai dit als scrummaster. Nodig niet het hele team uit. Alles wat een mens leest is Nederlands. De ceremonie blijft onder 30k tokens.

## Stop eerst

- Intake niet `submitted`, of initiatieplan niet `accepted`: stop en wijs naar de intake-pagina.
- Feedback staat open: stop.
- Er staan al twee stories op `Ready`: stop.

## Een story

1. De product owner pakt de volgende story met status `New` in backlogvolgorde. Is er niets geordend, vraag welke epic eerst komt en stop.
2. De product owner schrijft de demozin en de aannames en zet de story op `Refining`.
3. De architect, alleen lezend voor deze stap, toetst de story aan de geaccepteerde stack. Kan de stack de story niet dragen, stop en open een architectuurwijziging die de productmanager moet accepteren. Anders levert de architect de splitsing: stories, roltaken, en bestandgrenzen.
4. Alleen de rollen die op die taken staan bevestigen de grens en geven een tokenband met één regel reden. Kwaliteit schrijft acceptatiechecks die gedraaid kunnen worden. Beveiliging wordt aangeroepen wanneer de story een vertrouwensgrens verlegt, een afhankelijkheid toevoegt, of authenticatie, persoonsgegevens, geheimen of blootstelling raakt. Anders zet de product owner beveiliging buiten scope. Raakt de story persoonsgegevens, roep dan de privacy-officer aan.
5. Een rol die "te groot" of "overlapt" teruggeeft stuurt de taak terug naar de architect. De story blijft `Refining`.
6. De product owner schrijft het resultaat naar het bord, vult mensuren en de tokenprijs, ordent de backlog, en zet de story op `Ready` alleen wanneer de definitie hieronder waar is.

Bereid hoogstens twee demo-grote stories voor en stop dan. Eén run stopt ook zodra een besluit van de productmanager nodig is.

## Gereed

Een story is `Ready` alleen wanneer dit allemaal waar is:

- Er is één demozin.
- De story past in één sprint onder het tokendak, of is gesplitst.
- Elke taak heeft een rol, een bestandgrens, een tokenband en een tokenbudget. Een L-taak is niet Gereed.
- Kwaliteit heeft uitvoerbare acceptatiechecks geschreven.
- Beveiliging heeft gereageerd wanneer de story dat vraagt.
- Mensuren zijn gevuld vanuit de kaart, of leeg gelaten met een commentaar.
- Er staat geen open productvraag meer.
- Elk nieuw architectuurbesluit heeft een geaccepteerde ADR.
- Raakt de story persoonsgegevens, dan is er een DPIA of een vastlegging waarom die niet nodig is. Een benodigde DPIA is door de productmanager geaccepteerd.
- Hangt de story van een ander project af, dan markeert de laatste outbox van die peer het contract als beschikbaar.

Vraag de productmanager alleen, met concrete opties, wanneer de demozin zou veranderen wat die vroeg, wanneer de epicvolgorde ontbreekt, wanneer de stack moet veranderen, of wanneer een DPIA of een restrisico geaccepteerd moet worden.
