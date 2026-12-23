---
name: plan-sprint
description: Plant één sprint van twee uur. Gebruik deze skill wanneer een story met status Gereed de sprint in moet, na refinement en nadat feedback is gesloten.
---

# Sprintplanning

Draai dit als scrummaster, met de product owner. Alles wat een mens leest is Nederlands.

## Voorwaarden

- `scrum/initiation-plan.json` staat op `accepted`. Anders stoppen en naar de intake-pagina wijzen.
- Feedback staat dicht.
- Er is minstens één story met status `Ready`.

## Stappen

1. Lees de laatste peerpakketten. Een story waarvan de afhankelijkheid ontbreekt of nog niet beschikbaar is blijft `Blocked` en gaat de sprint niet in.
2. Pak één story met status `Ready` waarvan de tokensom onder het sprintdak past. Die story is het sprintdoel. De volgende story wacht.
3. Zet zetels alleen voor de taken van die story. Een sprint die zwaar op infrastructuur leunt kan twee infrastructuurtaken hebben en nul frontendtaken. Hoogstens 3 zetels van één rol. Overlappen de bestandgrenzen, houd het werk opeenvolgend.
4. Zetels delen één tokendak. Een tweede zetel krijgt geen tweede volledig budget.
5. Open één worktree per taak. Start de subagent van die rol met de taaktekst, het zetelnummer, het tokenbudget, de manifestskill, en de bestandgrenzen.
6. Na de bouw toetsen kwaliteit en beveiliging. Gaten gaan terug naar dezelfde zetel.
7. Vul inspanningsvelden en de tokenprijs. Werk de beheerhandleidingen bij die deze story raakt. Open een pull request. Zet de taak pas op `Done` wanneer de definitie van klaar geldt.
8. Werk de standaardbranch alleen bij volgens de mergeregel uit de intake.

Een story met status `New` of `Refining` gaat de sprint niet in.
