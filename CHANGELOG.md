# Changelog

## 1.1.0 – 2026-12-28

- Stabile Veröffentlichung des erfolgreich getesteten v1.1.0-rc2 auf `main`.
- Windows-Livebetrieb von rc2 laut Anwender erfolgreich, ohne Fehler oder Auffälligkeiten.
- Zentrale Anwendungsfassung 1.1.0; Windows-Dateiversion 1.1.0.0 ohne Prerelease-Flag,
  macOS-Bundle- und Anwendungsfassung 1.1.0.
- Keine zusätzlichen funktionalen Änderungen gegenüber rc2. Settings-Schema 3,
  ZIP-Paketformat 3 und Unterstützung alter Ordnerpakete bleiben unverändert.
- Release-Build-Workflow zusätzlich für `main` freigegeben; native Plattformbuilds,
  Frozen-Smoke-Tests, Archivprüfungen und SHA256 bleiben erhalten.
- Manuelle macOS- und Linux-GUI-/Audiotests ausstehend; keine Herausgeber-
  Codesignierung oder macOS-Notarisierung. Bestehende Release Candidates erhalten.

Abnahme, Installation und Einschränkungen: [Release Notes 1.1.0](RELEASE_NOTES_v1.1.0.md).

## 1.1.0-rc2 – 2026-12-20

- Hintergrundbilder verwenden Contain statt Cover: vollständig sichtbar,
  proportional und horizontal/vertikal zentriert in der tatsächlichen Soundboard-Fläche.
- Freie Flächen behalten die vorhandene Hintergrundfarbe. Fenstergrößenänderungen
  skalieren erneut vom Originalbild; der Cache bleibt auf die Anzeigefläche begrenzt.
- Regressionstests für quadratische, hochformatige und querformatige Bilder,
  unverzerrte Geometrie, Transparenz, Resize und Displayskalierung 100/150/200 %.
- Benutzerhilfe, Preset- und Paketdokumentation beschreiben die Contain-Darstellung.
- Windows-Dateiversion und macOS-Bundlemetadaten werden aus der zentralen
  Anwendungsfassung erzeugt; PyInstallers macOS-Standardversion 0.0.0 entfällt.
- Manuelle Windows-Funktionstests des korrigierten Funktionsstands `3cbe82c` laut
  Anwender vollständig erfolgreich. Manuelle macOS-GUI-/Audioprüfung ausstehend;
  native Linux-GUI-/Audioprüfung ebenfalls nicht durchgeführt.
- Settings-Schema 3, ZIP-Paketformat 3 und altes Paketformat 1 / Settings-Schema 2
  bleiben unverändert. Transparenz, Button-Layouts, Presets und Audiofunktionen erhalten.

Abnahme, Installation und Einschränkungen: [Release Notes rc2](RELEASE_NOTES_v1.1.0-rc2.md).

## 1.1.0-rc1 – veröffentlicht

Mehrere unabhängige Presets, individuelle Hintergrundbilder, halbtransparente
Buttons mit farbigen Rahmen, Audio-Pools mit sequenzieller/zufälliger/manueller
Auswahl und vollständige portable ZIP-Medienpakete. Plattformbuilds für Windows,
macOS arm64/x86_64 und Linux mit SHA256-Dateien.

Historische Einzelheiten: [Release Notes rc1](RELEASE_NOTES_v1.1.0-rc1.md).
