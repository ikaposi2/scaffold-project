---
name: po-sync
description: Haalt het prioriteitenpakket van een andere kloon op en stelt bij op het eigen bord. Gebruik deze skill wanneer de stop-hook meldt dat een peerpakket nieuwer is.
---

# Sync van de product owner

Een product met een lege peerlijst draait deze ceremonie nooit.

Lees `scrum/peers.json` en het outboxbestand van elke peer. Schrijf het bord van het andere project niet.

## Daarna

- Plaats een commentaar op de lopende sprint van dit project: waarmee het andere product begint, en welke contracten veranderden.
- Laat een story `Blocked` wanneer de afhankelijkheid ontbreekt of nog niet beschikbaar is, en houd die story uit de sprint.
- Stel een nieuwe volgorde voor wanneer het andere product om een contract vroeg dat dit project levert en die story niet bovenaan staat. De productmanager accepteert de herschikking. Pas hem niet zelf toe.
- Een gewijzigd contract zet de afnemende story terug naar `Refining`.
- Schrijf `scrum/po-sync-ack.json` zodat hetzelfde pakket de hook niet opnieuw af laat gaan.

De product owner herschrijft `scrum/po-sync-out.json` aan het eind van refinement, planning en het uurlijkse statusbericht. Het pakket bevat de projectslug, het sprintdoel, de stories op `Ready`, de contracten die dit project levert, en de contracten waarop dit project wacht.
