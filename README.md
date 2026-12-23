# Virtueel scrumteam

Kloonbare Scrum-boilerplate. Een nieuw product is een kloon van deze repository. De kloon krijgt een eigen intake, een eigen bord, eigen tekeningen en eigen code. Twee producten delen nooit een bord en nooit een werkboom.

Het sjabloon bevat geen token, geen geaccepteerde stack en geen productcode. Tokens blijven in de omgeving.

## Starten

1. Kloon deze repository naar een nieuwe map. Eén kloon per product.
2. Zet het token van het gekozen bord in de omgeving, niet in git:
   - GitHub: `GITHUB_TOKEN`
   - GitLab: `GITLAB_TOKEN`
   - Taiga: `TAIGA_URL`, `TAIGA_TOKEN`, en later `TAIGA_PROJECT`
3. Start de intake-pagina vanuit de kloon:

```powershell
python intake/server.py
```

4. Open `http://127.0.0.1:8765`. Beantwoord de vragen in de browser. De chat stelt deze vragen niet.
5. Open daarna één Agent-chat in de kloon. Die chat is de scrummaster. Lees `AGENTS.md`.

Zonder ingestuurde intake (`scrum/intake.json` met `status: submitted`) begint het team niet. Zonder geaccepteerd initiatieplan (`scrum/initiation-plan.json` met `status: accepted`) wordt er geen epic gemaakt en geen stackskill geladen.

## Wat waar staat

- `intake/` — de vragenlijst en de acceptatie van tekeningen en ADR's
- `AGENTS.md` — de scrummaster
- `.cursor/agents/` — één bestand per vaste rol
- `.cursor/skills/` — ceremonies, het bord, de initiatie, en de Excalidraw-skill
- `.cursor/rules/working-agreement.mdc` — de werkafspraak
- `.cursor/hooks/` — de sync van de product owner tussen twee klonen
- `scrum/` — lege wijzers. Geen tweede backlog
- `docs/adr/` — sjabloon en index
- `docs/businesscase.md` — gevuld door de intake
- `docs/beheer/decharge.md` — de lijst om het project te sluiten

De dag-1-, week- en maandhandleiding ontstaan pas bij de eerste story die het product laat draaien.

## Bord

De intake kiest GitHub, GitLab of Taiga. `scrum/board.md` bewaart alleen het hulpmiddel en de URL. Ceremonies roepen de skill `board` aan. Die skill gebruikt de adapter van het gekozen hulpmiddel.

## Ritme

Zolang de Agent-chat open is: elk uur een status, elke twee uur een demo van maximaal 15 minuten en daarna 15 minuten feedback. De skill `clock` beschrijft hoe die lus wordt gezet. De lus stopt wanneer de chat dichtgaat.

## Taal

Alles wat een mens leest is Nederlands. Code, bestandsnamen van code, JSON-sleutels, statussleutels in `scrum/`, skill-id's en rol-id's blijven Engels.
