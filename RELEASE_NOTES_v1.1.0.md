# Jingleplayer v1.1.0

Stabiles Release vom 28.12.2026 auf `main`. Der Funktionsumfang entspricht dem
erfolgreich getesteten v1.1.0-rc2; hinzu kommen ausschließlich die stabile
Anwendungsfassung, Release-Dokumentation und die Build-Freigabe für `main`.
Die bestehenden Release Candidates und der Entwicklungsbranch bleiben erhalten.

## Funktionen und Kompatibilität

Mehrere unabhängige Presets, Audio-Pools mit sequenzieller, zufälliger oder
manueller Auswahl, halbtransparente Buttons mit farbigen Rahmen und portable
Soundboard-ZIP-Pakete mit Presets und Medien. Hintergrundbilder werden vollständig,
proportional und zentriert eingepasst (Contain), ohne Beschnitt oder Verzerrung.

Anwendungsfassung **1.1.0**, Settings-Schema **3** und ZIP-Paketformat **3** sind
unabhängig. Alte Ordnerpakete (Paketformat 1 / Settings-Schema 2) bleiben unterstützt.
Version 1.0.0 kann Settings-Schema 3 nicht lesen; für einen Rückwechsel ist die
geprüfte Sicherung erforderlich. Keine Änderungen an Audioengine oder Datenformaten
gegenüber rc2.

## Installation und Downloads

Die vier Installationsarchive und ihre `.sha256`-Dateien stehen im
[stabilen GitHub-Release](https://github.com/deltatau81/jingleplayer/releases/tag/v1.1.0).
Archiv vollständig entpacken; keine separate Python-Installation erforderlich.

| Plattform | Archiv | Start |
| --- | --- | --- |
| Windows x86_64 | `Jingleplayer-1.1.0-Windows-x86_64-unsigned.zip` | `Jingleplayer.exe` |
| macOS Apple Silicon | `Jingleplayer-1.1.0-Darwin-arm64-unsigned.zip` | `.app` nach Programme kopieren und öffnen |
| macOS Intel | `Jingleplayer-1.1.0-Darwin-x86_64-unsigned.zip` | `.app` nach Programme kopieren und öffnen |
| Linux x86_64 | `Jingleplayer-1.1.0-Linux-x86_64-unsigned.tar.gz` | `./Jingleplayer/Jingleplayer` |

Prüfsumme vor dem Entpacken vergleichen. Systemvoraussetzungen und Prüfbefehle:
[RELEASE.md](RELEASE.md). Installationsarchive enthalten das Programm; portable
Soundboard-ZIP-Pakete enthalten Konfiguration und Medien für den Import in der App.

## Abnahme und Testgrenzen

- Der Anwender bestätigt am 28.12.2026: **v1.1.0-rc2 erfolgreich im Windows-Livebetrieb
  getestet; keine Fehler oder Auffälligkeiten festgestellt.** Dies ist die manuelle
  Windows-Abnahme des rc2-Stands, keine zusätzliche Live-Abnahme der neuen 1.1.0-Archive.
- Vollständige lokale Merge-Testsuite unter Windows / Python 3.13.7:
  **854 bestanden, 2 übersprungen**, eine bestehende pygame/pkg_resources-Warnung.
  Skips: unter Windows unzulässige Dateinamen und POSIX-Backslash-Dateinamen.
  Die vollständige Suite mit finaler Version 1.1.0 bestätigt dasselbe Ergebnis:
  **854 bestanden, 2 übersprungen**, eine Warnung, 94,62 Sekunden.
  `pip check` erfolgreich. Finale Versions-, CI- und Archivprüfungen werden im
  GitHub-Release-Bericht mit exakten Commit- und Laufreferenzen dokumentiert.
- **Manuelle macOS-GUI-/Audio- und Linux-Desktop-/Audiotests stehen aus.**
- Native Builds und Frozen-Smoke-Tests laufen automatisiert auf Windows, Linux
  und macOS arm64/x86_64 mit Offscreen-Qt und SDL-Dummytreibern. Sie ersetzen weder
  echte Audiowiedergabe noch interaktive native Dialogprüfungen.

## Bekannte Einschränkungen

Keine Herausgeber-Codesignierung. macOS ist weder Developer-ID-signiert noch
notarisiert; PyInstaller kann ad-hoc signieren. Gatekeeper kann den Start blockieren.
Nur geprüfte Downloads gezielt über Finder/Sicherheitseinstellungen freigeben;
Gatekeeper nicht pauschal deaktivieren. Die stabile Veröffentlichung erfolgt mit
diesen dokumentierten Plattformgrenzen, ohne manuelle macOS-/Linux-Abnahme.

Keine garantierte vollständige Crash-Durabilität. Recovery enthält Settings,
keine Sicherung zuvor externer Medien. Details: [Benutzerhilfe](HELP.md),
[Presets](PRESETS.md), [portable Soundboards](PORTABLE_SOUNDBOARDS.md).
