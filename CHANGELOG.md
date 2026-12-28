# Changelog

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
