---
name: board
description: Werkt het visuele scrumbord bij via de adapter in scrum/board.md. Gebruik deze skill voor elke lees- of schrijfactie op GitHub, GitLab of Taiga. Geen tweede backlog.
---

# Bord

Lees `scrum/board.md`. Daar staan alleen het hulpmiddel en de URL. Het token staat in de omgeving, nooit in git.

- GitHub: `GITHUB_TOKEN`
- GitLab: `GITLAB_TOKEN`
- Taiga: `TAIGA_URL`, `TAIGA_TOKEN`, `TAIGA_PROJECT`

Ontbreekt het token, stop en vraag de productmanager het in de omgeving te zetten. Schrijf het token niet op.

Roep de adapter aan met:

```powershell
python .cursor/skills/board/scripts/board.py <commando>
```

Commando's: `ensure`, `list`, `upsert`, `comment`, `page`.

Zichtbare kolommen, met de Engelse sleutel ernaast:

- Nieuw (`New`)
- In verfijning (`Refining`)
- Gereed (`Ready`)
- In sprint (`In sprint`)
- Klaar (`Done`)
- Geblokkeerd (`Blocked`)

Taken: Nieuw zolang de story In verfijning is, daarna Gereed, In uitvoering (`In progress`), In review (`In review`), Klaar, of Geblokkeerd.

Een risico is een eigen soort item. Alleen beveiliging opent of sluit het. De product owner sluit het niet.

Pagina's op het bord: **Projectintake**, **Architectuur**, **Kostenaannames**. Commentaren zijn Nederlands.

Maak geen markdown-backlog wanneer het bord even niet bereikbaar is. Stop en meld dat.
