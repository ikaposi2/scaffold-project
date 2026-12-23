---
name: initiation
description: Draait de initiatie na een ingestuurde intake. Gebruik deze skill wanneer scrum/intake.json op submitted staat en het initiatieplan nog niet is geaccepteerd.
---

# Initiatie

De architect begint bij het ingestuurde voorstel. Er wordt geen epic gemaakt totdat de productmanager de tekeningen en hun ADR's op de intake-pagina accepteert.

## Stappen

1. Lees `scrum/intake.json` en `docs/businesscase.md`. Toets de oplossingsrichting aan de NORA. Teken context en container met de skill `excalidraw` en het argument `c4`, vanuit de intake, niet vanuit een codebase die er nog niet is. Schrijf daarna de initiatie-ADR's, inclusief de sourcing-ADR.
2. Beveiliging beoordeelt de tekeningen, de sourcing-ADR, en elke ADR die vertrouwen, data of authenticatie raakt. Beveiliging opent daarbij de eerste risico's tegen het actuele dreigingsbeeld.
3. Schrijf `scrum/initiation-plan.json` met `status: proposed`, de tekeningpaden en de ADR-paden. Zet de PNG's en de ADR-links op de pagina **Architectuur**. De intake-pagina toont beide na verversen.
4. De productmanager accepteert op de pagina, of stuurt terug met een notitie. Een notitie houdt elke betrokken ADR op `proposed`. De architect herziet de bestanden. Daar is geen chatronde voor.
5. Accepteren zet `status: accepted` op het plan, op elke initiatie-ADR, en op `scrum/skill-manifest.md`. Pas dan worden de skills die op de containerlabels staan geschreven, en pas dan maakt de product owner de epics, in de volgorde van het plan. Een infrastructuurepic is de eerste alleen wanneer het containerdiagram en de infrastructuur-ADR een nieuw of gewijzigd platform tonen.

Een latere stackwijziging is een herziene tekening, een nieuwe ADR die de oude vervangt, en een nieuwe acceptatie. Een geaccepteerde ADR wordt niet bewerkt.

Sla de lange toelichting van de Excalidraw-skill over. Sla sequence-, ER- en afhankelijkheidsdiagrammen bij de initiatie over.
