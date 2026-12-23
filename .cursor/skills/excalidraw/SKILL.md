---
name: excalidraw
description: Tekent C4-architectuur als Excalidraw-bestanden. Gebruik deze skill met het argument c4 bij de initiatie en wanneer een story een componenttekening nodig heeft.
---

# Excalidraw

Bron: skills-hub `excalidraw`. Bij de initiatie gelden deze afwijkingen van de standaardskill:

- Roep aan met `c4`. Teken geen sequence-, ER- of afhankelijkheidsdiagram, en schrijf geen lange markdown-toelichting.
- Er is nog geen codebase. Teken het voorgestelde systeem vanuit `scrum/intake.json`. De regel "teken alleen wat bestaat" geldt dan niet.
- Elk label op de tekening is Nederlands. De bestandsnaam blijft Engels.
- Context: `docs/diagrams/excalidraw/c4-context.excalidraw`. Container: `docs/diagrams/excalidraw/c4-container.excalidraw`.
- Zet een PNG naast elk bestand.
- Valideer met `python .cursor/skills/excalidraw/scripts/validate_excalidraw.py docs/diagrams/excalidraw/`.
- Geen geheim, token of intern adres op de tekening.

Een componenttekening (`c4-component-<container>.excalidraw`) komt er alleen wanneer een story de binnenkant van één container nodig heeft om taken te splitsen.

Volg verder het bestandsformaat, het palet, het raster, de pijlkoppelingen en de validator van de skill. De validator staat in `scripts/validate_excalidraw.py`.
