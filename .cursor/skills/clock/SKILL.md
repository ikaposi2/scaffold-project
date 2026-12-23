---
name: clock
description: Zet het ritme van het scrumteam. Gebruik deze skill wanneer de scrumchat open is en de uurlijkse status en de demo van twee uur moeten lopen.
---

# Klok

De lus leeft alleen zolang deze Agent-chat open is. Gebruik `/loop` van de sessie. Start geen lus die de nacht door bouwt.

- Elk uur: skill `status`.
- Elke twee uur: skill `demo`. Op dat moment vervangt de demo de status.
- Na de demo: stoppen tot de productmanager antwoordt.

Voorbeeld, lokaal:

```text
/loop 1h voer de skill status uit
/loop 2h voer de skill demo uit
```

Staat feedback open, dan mag de volgende tik geen nieuwe taak openen.

Is de chat dicht, dan stopt het team. Een latere automation kan hoogstens een status sturen. Die houdt geen feedbackgesprek van 15 minuten vast.
