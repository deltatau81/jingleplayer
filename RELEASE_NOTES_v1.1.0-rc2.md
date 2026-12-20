# Jingleplayer v1.1.0-rc2

## Änderungen gegenüber rc1

Hintergrundbilder werden vollständig und proportional in die tatsächlich verfügbare
Soundboard-Fläche eingepasst (Contain). Das Bild bleibt horizontal und vertikal
zentriert, ohne Beschnitt oder Verzerrung. Freie Flächen verwenden die bestehende
Hintergrundfarbe. Bei Größenänderungen wird erneut vom Originalbild skaliert.

Windows-Dateiversion und macOS-Bundlemetadaten werden ebenfalls aus der zentralen
Anwendungsfassung abgeleitet. Die macOS-Metadaten enthalten 1.1.0 / 1.1.0fc2
und die vollständige Anwendungsfassung 1.1.0-rc2.

Transparenz, Button-Layouts, Presets, Audio-Pools und Audiofunktionen bleiben erhalten.
Neue Regressionstests prüfen quadratische, hochformatige und querformatige Bilder,
alle Bildränder, unverzerrte Kreise, Transparenz, wiederholte Größenänderungen und
Displayskalierungen von 100 %, 150 % und 200 %.

## Kompatibilität

Anwendungsfassung 1.1.0-rc2; Settings-Schema 3 und ZIP-Paketformat 3 bleiben unverändert.
Alte Ordnerpakete (Paketformat 1 / Settings-Schema 2) bleiben unterstützt.
Alle Presets und Medienzuordnungen bleiben erhalten. Version 1.0.0 kann Settings-
Schema 3 weiterhin nicht lesen; für einen Rückwechsel ist die geprüfte Sicherung nötig.

## Installation

Vier separate Installationsarchive: Windows x86_64 (ZIP), macOS arm64 und x86_64
(jeweils ZIP mit `.app`) und Linux x86_64 (tar.gz). Jedes Archiv erhält eine
`.sha256`-Datei. Archive vollständig entpacken; keine separate Python-Installation.
Installationsarchive enthalten das Programm; portable Soundboard-ZIP-Pakete
enthalten Presets und Medien und werden innerhalb der Anwendung importiert.

Windows: `Jingleplayer.exe` starten. macOS: passende Architektur wählen und
`Jingleplayer.app` nach Programme kopieren und öffnen. Linux: aus dem Entpackordner
`./Jingleplayer/Jingleplayer` starten. Systemvoraussetzungen: [RELEASE.md](RELEASE.md).

## Teststatus

- Vollständige lokale Testsuite unter Windows / Python 3.13.7:
  **835 bestanden, 21 übersprungen**, eine bestehende pygame/pkg_resources-Warnung.
- Die Hintergrund-/Audio-Pool-Regressionen wurden vor der Versionsanhebung bei
  100 %, 150 % und 200 % Displayskalierung geprüft: jeweils 76 bestanden.

- Manuelle Windows-Funktionstests einschließlich Hintergrundbildkorrektur:
  laut Anwender vollständig erfolgreich, Funktionsstand `3cbe82c`.
- Dies ist keine gesonderte manuelle Abnahme der anschließend gebauten rc2-Archive.
- **Manueller macOS-GUI-/Audiotest: ausstehend.**
- Native manuelle Linux-GUI-/Audioprüfungen ebenfalls nicht durchgeführt.
- Automatisierte CI- und Frozen-Smoke-Tests verwenden Offscreen-Qt und SDL-Dummytreiber;
  sie ersetzen weder native Dialogprüfungen noch echte Audiowiedergabe.

Die abschließenden CI-Läufe, Archivprüfungen und SHA256-Werte werden im GitHub-
Pre-Release ergänzt. Der Tag `v1.1.0-rc2` bezeichnet den geprüften Release-Commit.

## Bekannte Einschränkungen

Alle Builds ohne Herausgeberzertifikat; macOS nicht Developer-ID-signiert und nicht
notarisiert (PyInstaller kann ad-hoc signieren). Gatekeeper kann den Start blockieren.
Keine pauschale Deaktivierung von Gatekeeper; nur geprüfte Downloads gezielt freigeben.
Keine garantierte vollständige Crash-Durabilität. Recovery enthält Settings, keine
Sicherung zuvor externer Medien. Kein Merge nach `main` für diesen Pre-Release.
