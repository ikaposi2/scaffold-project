---
name: status
description: Plaatst het uurlijkse statusbericht van de product owner. Gebruik deze skill elk uur zolang de scrumchat open is, behalve op het moment van de demo.
---

# Uurlijkse status

De product owner plaatst een kort commentaar op de lopende sprint, in het Nederlands, en dezelfde tekst verschijnt in de chat.

Het commentaar noemt: doel, taken in uitvoering, zetels in gebruik, budget gebruikt tegenover resterend, blokkade, en het tijdstip van de volgende demo.

Deze beurt start geen nieuwe code. Hij herschrijft `scrum/po-sync-out.json`.

Een blokkade die bij de vorige status al openstond wordt eerst aan de productmanager gevraagd.

Is de feedback gesloten en staan er minder dan twee stories op `Ready`, draai dan één refinement-ronde en ga daarna stilzitten.

Kopieer tokengebruik alleen wanneer de run een getal toont. Toont de run geen getal, laat het veld leeg. Verzin geen totaal.

Op het even uur vervangt de demo deze status. Draai dan de skill `demo`, niet deze skill.
