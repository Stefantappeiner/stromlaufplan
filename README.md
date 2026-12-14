# Stromlaufplan-Assistent

Windows-App zum Erstellen von Stromlaufplänen nach italienischer Norm (CEI 64-8) – mit Assistent, automatischer Bemessung und Planvorschau.

- Assistent: Wohnung, Einfamilienhaus oder Gewerbe/Industrie (Schlosserei, Tischlerei, Kfz-Werkstatt, Landwirtschaft, Bäckerei/Gastronomie, Büro) mit Beispielmaschinen
- Bemessung: Ib ≤ In ≤ Iz (CEI-UNEL 35024/1, 35026), Spannungsfall (CEI-UNEL 35023, max. 4 %), Icn gegen Ik, k²S² ≥ I²t, max. Leitungslänge, FI-Prüfung (RE × IΔn ≤ 50 V, 30 mA Steckdosen, FI-Typ)
- Kabel FS17, FG17, FG16OR16, FG16OM16, FROR; Verlegearten A1–E und D; Querschnitte bis 300 mm², parallele Leiter, Absicherung bis 630 A
- FI-Gruppen mit max. Anzahl LS, wahlweise FI/LS
- Pläne: Einlinienschema mit Tabelle, allpoliger Detailplan (mit Übergabepunkt, Zähler, Vorsicherung Q0, Zuleitung W0 und QG) mit Aderfarben und Klemmleiste X1, Steuerstromblätter
- Zusatzgeräte je Stromkreis: Schütz, Stromstoßschalter, Treppenlichtautomat, Zeitrelais, Dämmerungsschalter, Zeitschaltuhr, Motorschutz, Lasttrenner, Trenn-/Steuertrafo, SPD
- Zeichenmodus mit Symbolbibliothek (ca. 75 Symbole), eigene Blätter, Blatt fixieren
- Aderfarben einstellbar; Plan auf Deutsch oder Italienisch
- Drucken / PDF (A3 quer) mit Berechnungsprotokoll, Export SVG
- Neues Projekt (Strg+N): mit Assistent, leer oder als Kopie – mit Kundendaten (Liste aus gespeicherten Projekten), automatischer Plan-Nr. und Rückfrage bei ungespeicherten Änderungen
- Derselbe Programmteil läuft im DiCo Manager im Reiter „Schaltschema“ (dort als `dist/slp.html`) – nach Änderungen dorthin kopieren
- Projekte als `.slp`-Datei (Speichern / Speichern unter); Speichern, Öffnen und Exportieren starten immer auf dem Desktop

## Tastenkürzel
Strg+N neues Projekt · Strg+S speichern · Strg+Umschalt+S speichern unter · Strg+P drucken · im Zeichenmodus: Entf löschen, R drehen, Strg+Z rückgängig, Esc abbrechen

## Neue Version veröffentlichen
1. Version in `src-tauri/tauri.conf.json` erhöhen (z. B. 1.0.1).
2. Änderung auf `main` hochladen – der Build startet automatisch und legt Tag und Release selbst an.
3. Installierte Apps bieten das Update beim nächsten Start an.

## Einmalig einrichten (GitHub → Settings → Secrets and variables → Actions)
- `TAURI_SIGNING_PRIVATE_KEY` = Inhalt der Datei `stromlaufplan.key` (NICHT ins Repository hochladen)
- `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` wird nicht gebraucht (Schlüssel hat kein Passwort) – nicht anlegen
