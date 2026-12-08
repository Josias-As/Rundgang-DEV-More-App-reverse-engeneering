# Rundgang-App (Rundgang DEV + Rundgang Builder)

> **Claude-Code-Sitzung ohne Projektanweisung?** Deine Anweisung steht in `Josias-As/Universal` → [`claude-code/ANWEISUNG.md`](https://github.com/Josias-As/Universal/blob/main/claude-code/ANWEISUNG.md). Zuerst alle fünf Repos verbinden: `Universal`, `Rundgang-DEV-More-App-reverse-engeneering`, `tischbuchung-app`, `lieferantenreklas-planung`, `IMS-werkzeuge` (alle unter `Josias-As`).

Nachbau der MoreApp-Rundgänge (Haustechnik, Infrastruktur, Legionellen-Prävention, Gefahrstoffschränke, Brandschutz) als Power-Apps-Canvas-Apps für Technoform, eingebunden in die SharePoint-Website IMS+.
- **Rundgang DEV:** Tablet hochkant, Prüfer arbeiten Rundgänge ab (Fotos, Mängel, Unterschrift, Tagesabschluss, PDF).
- **Rundgang Builder:** PC, Rundgänge, Kategorien und Prüfpunkte pflegen (Fassungen, Vorlagen, Kontakte, Zugangscodes, Mängel).
- Daten: SharePoint-Listen `RG_*` (u. a. `RG_Rundgaenge`, `RG_Bereiche`, `RG_Pruefpunkte`, `RG_Durchfuehrungen`, `RG_Maengel`, `RG_Tage`), Flow `aRG_Foto_hochladen`.

> **Für Claude:** Zuerst `CLAUDE.md` (beginnt mit dem Verbund-Block zu `Josias-As/Universal`). Stand über alle Chats: `Universal/projekte/rundgang/STATUS.md`.

## Wo was liegt
| Ordner | Inhalt | Regel |
|---|---|---|
| `CLAUDE.md` | Rahmen, Werkzeuge, Formelregeln (§4), Stand und Paketverlauf (§5) | zuerst lesen |
| `status/EINSETZ_STATUS.md` | Was ist eingebaut und getestet (führt der Einsetz-Chat) | nach jedem Einbau ergänzen |
| `pakete/` | Pakete zum Einfügen (`PAKET_<nr>_*.md`), Prüfungen, `builder/` für die Builder-App, `EINBAU_ASSISTENT.html` | nur über Generator erzeugen |
| `werkzeuge/` | Python-Generatoren und Prüfungen (`rg.py`, `baukasten.py`, `builder.py`, `doc_paket*.py`, Mutationstests) | immer `python3 -I` |
| `quellen/<datum>_…/` | Exporte und Übergaben | nur lesen |
| `arbeit/<datum>_<thema>/` | Analysen, unabhängige Prüfungen, Übergaben an andere Chats | alte Fassungen nie überschreiben |

## Ablauf eines Pakets
1. Nächste freie Paketnummer in `Universal/projekte/rundgang/STATUS.md` reservieren, Sperre in `Universal/register/CHATS.md`.
2. Bau-Chat (Hauptkonto, meist Claude Code): Generator aus dem aktuellen Export → Paket + maschinelle Prüfung → unabhängige Prüfung (`arbeit/<datum>_PaketNN/pruefung_unabhaengig.md`).
3. Einsetz-Chat (Zweitkonto): Josias setzt Schritt für Schritt ein, Eintrag in `status/EINSETZ_STATUS.md`.
4. Josias veröffentlicht und exportiert, Bau-Chat gleicht den Export ab.

## Branch
Standard-Branch ist `claude/upbeat-tesla-emx06l` (kein `main`). Dort arbeiten, nicht `main` annehmen.
