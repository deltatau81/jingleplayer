# Jingleplayer – Benutzerhandbuch

## Übersicht

Jingleplayer ist eine Desktop-Anwendung zum schnellen Abspielen von Jingles über frei konfigurierbare Kacheln. Unterstützt werden MP3- und WAV-Dateien.

Mehrere Jingles können gleichzeitig und unabhängig voneinander abgespielt werden. Für jeden Jingle lassen sich Text, Farbe, Audiodatei und individuelle Lautstärke einstellen.

## Presets

Die Preset-Auswahl im Hauptfenster lädt das zuletzt aktive Soundboard auch nach
einem Neustart. Im Menü **Presets**: **Neu…**, **Duplizieren…**, **Umbenennen…**,
**Löschen…**. Namen müssen eindeutig sein (auch Großschreibung/Unicode-Varianten).
Neue Presets starten ohne Audiozuweisungen. Duplizieren kopiert alle 50 Slots,
aber keine Audiodateien. Löschen entfernt keine Audiodateien; das letzte Preset
ist geschützt und ein aktives Preset braucht einen gewählten Nachfolger.

Vor einem Wechsel werden aktuelle Änderungen gespeichert und alle Audiokanäle
sofort gestoppt, auch Fadeouts. Fadeout und Kachelhöhe gehören zum Preset;
Fenstergröße, Gesamtlautstärke und letzter Audioordner bleiben global.
Bei Fehlern wird nicht automatisch zurückgeschrieben oder Audio erneut gestartet.

Schema-2-Daten werden zunächst nur im Speicher zum Standard-Preset. Vor dem
ersten Schema-3-Save wird eine exakte
`jingleplayer_settings.json.pre-presets.<SHA256>.json`-Sicherung angelegt.
Alte Pre-PySide6-Sicherungen bleiben unverändert. Bei unklarem Speicherzustand
ist Speichern bis zum geprüften Neustart gesperrt. Alle Instanzen schließen,
aktuellen Stand sichern, Backuphash prüfen und nur nach bewusster Entscheidung
die Sicherung an den bestätigten Settingspfad zurückkopieren.

## Hauptfenster

### Audio-Pools und Dateiauswahl

Rechtsklick auf die Kachel → **Jingle bearbeiten**. **Einzeldatei** verwendet die
bisherige Audiodatei. Für mehrere Dateien **Audio-Pool** wählen, mit **Hinzufügen…**
MP3/WAV-Dateien aufnehmen und mit **Nach oben / Nach unten** ordnen. Die Liste ist
scrollbar und zeigt vollständige Pfade, damit gleiche Dateinamen unterscheidbar
bleiben. **Entfernen** nimmt den markierten Eintrag heraus, **Leeren** entfernt
alle Einträge im Entwurf. Speichern eines leeren Pools entfernt die Zuordnung;
keine dieser Aktionen löscht Dateien. **Abbrechen** verwirft sämtliche Änderungen.

**Sequenziell** beginnt bei der ersten Datei und geht nach jedem erfolgreichen
Start weiter; nach der letzten beginnt die Reihenfolge erneut. **Zufällig**
vermeidet direkte Wiederholungen, wenn eine andere Datei abspielbar ist.
**Manuell** verwendet die markierte Datei. Im Hauptfenster gibt es dafür eine
Dateiauswahl auf der Kachel; sie ist auch per Tastatur bedienbar. Ihre Änderung
startet keinen Sound und verändert keine bereits laufende Wiedergabe. Ein normaler
Linksklick startet/stoppt weiterhin; Rechtsklick öffnet weiterhin die Einstellungen.
Die manuelle Auswahl wird gespeichert. Entfernen der markierten Datei wählt den
nachfolgenden, am Listenende den vorherigen Eintrag.

Fehlende Dateien werden nach einer Prüfung im Hintergrund gekennzeichnet. Die
Anzeige bestätigt keine Abspielbarkeit; erst pygame erkennt beschädigte Audiodaten.
Automatische Modi versuchen jeden Kandidaten höchstens einmal pro Start und
überspringen fehlende oder nicht ladbare Dateien. Die Statuszeile nennt Fehler;
wenn keine Datei funktioniert, erscheint eine Fehlermeldung. Manuell gibt es
keinen stillen Ersatz. Gespeicherte Pfade werden bei Fehlern nicht gelöscht.

Pools werden pro Preset gespeichert und beim Duplizieren übernommen. Neue Presets
haben keine Pools; das Löschen eines Presets löscht keine Audiodateien. Reihenfolge
und Zufallshistorie starten nach Wechsel/Neustart oder Pooländerung neu. Natürliches
Soundende startet nie die nächste Datei automatisch. Fadeout, Buttonlautstärke,
globale Lautstärke und parallele Wiedergabe bleiben verfügbar.

Pools sind im normalen ZIP-Export vollständig enthalten, einschließlich Reihenfolge,
Modus und manueller Auswahl. Alle Presets und versteckten Slots werden übertragen.
Fehlende oder unlesbare Medien brechen den vollständigen Export ab.

### Hintergrundbild des aktiven Presets

Im Menü **Presets → Hintergrundbild auswählen…** eine lokale PNG- oder JPEG-Datei
wählen. Der Bildpfad wird im Menü angezeigt. Auswahl speichert sofort und zeigt das
Bild hinter den Kacheln; Abbruch des Dateidialogs ändert nichts.
**Hintergrundbild entfernen** leert nur diese Einstellung, nicht die externe Datei.

Jedes Preset hat seine eigene Zuordnung. Duplizieren übernimmt sie; neue Presets
beginnen ohne Bild. Beim Wechsel und Neustart wird die passende Zuordnung geladen.
Das gesamte Bild wird proportional in die tatsächlich verfügbare Kachelfläche
eingepasst (Contain), ohne Beschnitt oder Verzerrung und horizontal sowie vertikal
zentriert. Freie Flächen zeigen die bestehende Hintergrundfarbe. Bei jeder
Fenstergrößenänderung wird erneut vom geladenen Originalbild aus skaliert.
Alle Kacheln haben eine neutrale, dunkle Innenfläche mit etwa 35 % Deckkraft.
Eigene Buttonfarben bleiben gespeichert und färben nur den deckenden, 3 Pixel
breiten Rahmen. Das Bild scheint durch die Buttonreihen hindurch. Weiße Texte
mit dunklem Schatten bleiben lesbar. Hover macht den Rahmen heller und breiter;
Fokus zeigt einen helleren Rahmen, Drücken dunkelt die Fläche ab. Wiedergabe
zeigt einen breiten Doppelrahmen, bei Fokus einen breiten gestrichelten Rahmen.
Buttonfarben, Texte und Klicks bleiben erhalten; der Spielindikator kontrastiert
mit der Buttonfarbe. Lautstärkeregler, Menüs und Dialoge werden nicht überlagert.

Ist ein gespeichertes Bild nicht erreichbar oder beschädigt, erscheint der normale
Hintergrund und eine Statusmeldung. Die Zuordnung bleibt erhalten und kann über
das Menü korrigiert oder entfernt werden. Eine ungültige neu gewählte Datei wird
nicht gespeichert. Unterstützte Grenzen: 32 MiB, 40 Megapixel, höchstens 16384 Pixel
je Dimension. Sehr große Bilder können beim ersten Laden kurz Rechenzeit benötigen.

Der normale ZIP-Export enthält auch sämtliche Hintergrundbilder. Bei Import werden
sie dauerhaft nach `imported_soundboards/<paketname>-<uuid>/backgrounds/` im
Jingleplayer-Datenordner kopiert. Auch importierte Bilder werden vollständig und
zentriert mit Contain dargestellt.
Nur das alte Ordnerformat enthält keine Bilder.

### Jingle-Kacheln

Jingleplayer verwaltet 50 dauerhafte Jingle-Plätze in fünf Reihen. Für jede Reihe kann eingestellt werden, wie viele Kacheln sichtbar sind:

- 0 bis 10 Kacheln pro Reihe
- maximal 50 sichtbare Kacheln insgesamt
- genau fünf konfigurierbare Reihen

Weniger sichtbare Kacheln löschen keine Konfigurationen. Wird die Anzahl später wieder erhöht, erscheinen die zuvor ausgeblendeten Plätze mit ihren gespeicherten Einstellungen erneut.

### Jingle starten und stoppen

Ein Linksklick auf eine inaktive Kachel startet den zugeordneten Jingle. Die aktive Umrandung der Kachel zeigt an, dass dieser Jingle läuft.

Ein weiterer Linksklick auf dieselbe aktive Kachel stoppt beziehungsweise blendet nur diesen Jingle mit der eingestellten Fadeout-Dauer aus. Andere laufende Jingles werden nicht beeinflusst.

Wenn ein Jingle natürlich endet, entfernt Jingleplayer seine aktive Umrandung automatisch.

### Mehrere Jingles gleichzeitig

Mehrere Jingles können gleichzeitig abgespielt und unabhängig voneinander gestoppt werden. Auch dieselbe Audiodatei kann über unterschiedliche Kacheln auf getrennten Wiedergabekanälen laufen.

Eine globale Funktion zum gleichzeitigen Stoppen aller Jingles ist nicht vorhanden.

## Lautstärke

### Globale Lautstärke

Der Regler im oberen Bereich des Hauptfensters steuert die Gesamtlautstärke von 0 bis 100 Prozent. Die Änderung wirkt sofort und wird gespeichert.

### Individuelle Jingle-Lautstärke

Jeder Jingle besitzt im Bearbeitungsdialog eine zusätzliche Einstellung von -10 dB bis +10 dB. Damit können unterschiedlich laute Audiodateien angeglichen werden.

Die globale und die individuelle Lautstärke werden gemeinsam berücksichtigt. Änderungen wirken auch auf einen bereits laufenden Jingle.

## Jingle bearbeiten

Ein Rechtsklick auf eine Jingle-Kachel öffnet den Bearbeitungsdialog. Dort können geändert werden:

- Name beziehungsweise Text
- MP3- oder WAV-Datei
- Kachelfarbe
- individuelle Lautstärke von -10 dB bis +10 dB

Die Schaltfläche **Durchsuchen...** öffnet den nativen Dateidialog. Der zuletzt verwendete Audioordner wird für die nächste Dateiauswahl automatisch vorgemerkt.

Mit **Speichern** werden die Änderungen übernommen. **Abbrechen**, Escape oder das X des Fensters schließen den Dialog ohne Übernahme.

## Einstellungen

Die Schaltfläche **Einstellungen** öffnet den Einstellungsdialog.

### Fadeout-Dauer

Die Fadeout-Dauer bestimmt in Millisekunden, wie lange ein Jingle beim manuellen Stoppen ausgeblendet wird. Der Standardwert beträgt 1000 ms. Der Fadeout betrifft nur den gestoppten Jingle.

### Kacheln pro Reihe

Für jede der fünf Reihen kann ein Wert von 0 bis 10 festgelegt werden. Mindestens eine Kachel muss insgesamt sichtbar bleiben.

Alle 50 Jingle-Plätze bleiben gespeichert, auch wenn über die fünf Reihen momentan weniger Kacheln angezeigt werden.

### Kachelhöhe

Die Höhe der Jingle-Kacheln kann im Einstellungsdialog angepasst werden.

Nach einem erfolgreichen Speichern werden Änderungen an Reihen und Kachelhöhe sofort sichtbar. Ein Neustart ist nicht erforderlich.

### Hilfe

Die Schaltfläche **Hilfe** öffnet dieses mit der Anwendung ausgelieferte Handbuch direkt im Jingleplayer.

Der Einstellungsdialog enthält keine Felder zum Ändern des Settings-Speicherorts oder zum Festlegen eines Standard-Audioordners. Der beim Durchsuchen zuletzt verwendete Audioordner wird automatisch gemerkt.

## Einstellungen und Datensicherheit

Die Konfiguration liegt auf allen Plattformen unter `~/.jingleplayer/jingleplayer_settings.json`, unter Windows normalerweise hier:

```text
C:\Users\<Benutzer>\.jingleplayer\jingleplayer_settings.json
```

Jingleplayer 1.1.0-rc2 verwendet lokal Settingsschema 3. Der normale ZIP-Export verwendet Paketversion 3; nur das alte Ordnerformat verwendet Paketversion 1 mit Board-Schema 2. Gespeichert werden unter anderem:

- Texte, Farben und Audiodateien aller 50 Jingle-Plätze
- individuelle Jingle-Lautstärken
- fünf Werte für die sichtbaren Kacheln pro Reihe
- globale Lautstärke
- Fadeout-Dauer
- Kachelhöhe
- Fenstergröße
- zuletzt verwendeter Audioordner

### Ältere Einstellungen

Ältere Einstellungen werden beim Laden für die aktuelle Anwendung aufbereitet. Reines Starten und unverändertes Schließen schreibt die vorhandene Datei nicht um.

Beim ersten tatsächlichen Speichern einer Änderung wird vor der Umstellung eine exakte Sicherung der bisherigen Datei angelegt:

```text
jingleplayer_settings.json.pre-presets.<SHA256>.json
```

### Beschädigte oder neuere Einstellungen

Eine beschädigte oder strukturell ungültige Settingsdatei wird nicht automatisch überschrieben. Dasselbe gilt für eine Datei aus einer neueren, noch nicht unterstützten Formatversion. Jingleplayer zeigt in diesem Fall eine Fehlermeldung und beendet den Start kontrolliert.

Auch Fehler beim späteren Speichern werden in einem Fehlerdialog angezeigt.

## Portable Soundboards exportieren und importieren

### Vollständiges ZIP-Medienpaket

**Soundboard → Soundboard exportieren...** wählen, vorhandenen Ziel-Elternordner
auswählen und einen neuen Paketnamen eingeben. Es entsteht eine ZIP-Datei;
vorhandene Ziele werden niemals überschrieben. Sie enthält alle Presets, alle
50 Slots einschließlich versteckter Belegungen, vollständige Audio-Pools mit
Reihenfolge/Modus/manueller Auswahl sowie Hintergrundbilder. Fehlende oder
unlesbare Medien brechen diesen Export vollständig ab; es gibt keinen Teil-Export.
Originaldateien und aktive Einstellungen bleiben unverändert.

Für bisherige relative Einzeldatei-Zuweisungen wird ausdrücklich ein Basisordner
abgefragt, der zur bisherigen Wiedergabe passen muss. Relative Pool- und Bildpfade
verwenden weiterhin den Settingsordner. Es wird kein Arbeitsverzeichnis geraten.

**Soundboard → Soundboard importieren...** wählen und eine ZIP-Datei auswählen.
Die Vorschau nennt Paketname, Presetanzahl, Audio-/Bildanzahl und den dauerhaften
Zielordner `imported_soundboards/` unter dem bestehenden Datenverzeichnis.
Nach Bestätigung werden alle Presets hinzugefügt, IDs neu vergeben und
Namenskonflikte nummeriert. Das im Paket aktive Preset wird ausgewählt.
Fenstergröße, globale Lautstärke und letzter Audioordner bleiben lokal.
Die bestätigte Aktivierung stoppt laufende Wiedergaben; danach wird die Oberfläche
ohne unnötigen Neustart aktualisiert.

Jeder Import bekommt einen eigenen Ordner:
`imported_soundboards/<bereinigter-paketname>-<uuid>/` mit `manifest.json`,
`audio/` und `backgrounds/`. Wiederholter Import überschreibt keine früheren
Medien. Nach erfolgreichem Import sind ZIP-Datei und ursprüngliche Quellen
nicht mehr erforderlich, auch nach Neustart. Das Löschen eines Presets löscht
keine importierten Dateien.

Beschädigte Archive, unsichere Pfade, Links, falsche Prüfsummen, ungültige Bilder
und übergroße Archive werden zurückgewiesen. Bei sicher fehlgeschlagenem Commit
bleiben bisherige Presets erhalten und eigene neue Mediendaten werden bereinigt.
Wenn Bereinigung oder Commit-Ausgang unklar sind, nennt die Fehlermeldung
behaltene Pfade; möglicherweise aktive Dateien werden nicht blind gelöscht.

### Bisheriges Ordnerformat

**Alten Paketordner importieren...** erhält die bisherige Wahl zwischen Hinzufügen
und ausdrücklichem Ersetzen des aktiven Presets. Das Format ist Paketversion 1 mit
Settings-Schema 2 und Dateien unter `Musik/`. Auch diese neuen Importe liegen
unter `imported_soundboards/import-<uuid>/`; ihre innere Struktur bleibt zur
Kompatibilität erhalten. Bereits vorhandene Library-Zuweisungen werden nicht migriert.

**Einzelboard exportieren (altes Format)...** exportiert weiterhin ausschließlich
das aktive Board. Bei fehlenden Dateien kann ausdrücklich nur die Exportkopie
bereinigt werden. Bilder und Mehrdatei-Pools enthält nur das vollständige ZIP-Format.

### Fehler und Wiederherstellung

Vor dem Settingswechsel entsteht eine separate Kopie unter
`~/.jingleplayer/import-recovery/media3-<uuid>/` (ZIP) beziehungsweise
`import-recovery/import-<uuid>/` (altes Format). Die dortige
`jingleplayer_settings.json` enthält die ursprünglichen Bytes; `recovery.json`
nennt unter anderem ursprünglichen Settingspfad, Größe und SHA-256. Das bestehende
Pre-PySide6-Migrationsbackup wird nicht überschrieben. Erfolgreiche Vorbereitungen
und unsichere Restdaten können erhalten bleiben; die Meldung nennt ihre Pfade.

Bei **unklarem Importstatus** oder **aktiviert, aber Oberfläche nicht neu geladen**
bleibt Speichern gesperrt. Schließen Sie Jingleplayer und prüfen Sie zuerst den
Datenträgerstand; es erfolgt kein automatisches Restore. Andere Instanzen können
Settings parallel verändern; die Fingerprintprüfung beseitigt nicht jedes
Zeitfenster. Es gibt keine garantierte Crash-Durabilität.

Manuelles Restore: alle Instanzen schließen, aktuelle Settings und Librarydaten
separat sichern, Größe/Hash der Recoverydatei gegen die Metadaten prüfen und den
aktiven Settingspfad unabhängig bestätigen. Nur nach ausdrücklicher Entscheidung
die geprüfte Kopie dorthin zurückkopieren und neu starten. Die Recovery enthält
keine Sicherung alter externer Audiodateien; deren Pfade müssen weiter erreichbar
sein. Library-, Recovery- und Vorbereitungsordner nicht ungeprüft löschen.

## Fenstergröße und Beenden

Die gespeicherte Fenstergröße wird beim nächsten Start wiederhergestellt. Eine geänderte Fenstergröße wird beim Schließen gespeichert; bei unveränderter Größe ist kein zusätzlicher Speichervorgang nötig.

Die Anwendung wird über das X des Hauptfensters geschlossen. Es gibt keine separate Beenden-Schaltfläche im Hauptfenster.

## Unterstützte Audioformate

Jingleplayer unterstützt:

- MP3 (`.mp3`)
- WAV (`.wav`)

Andere Formate werden nicht als Jingle-Dateien unterstützt.

## Fehlerbehebung

### Ein Jingle startet nicht

Prüfen Sie:

1. Ist der Kachel eine Audiodatei zugeordnet?
2. Existiert die Datei noch am gespeicherten Speicherort?
3. Handelt es sich um eine MP3- oder WAV-Datei?
4. Ist die globale Lautstärke größer als 0?
5. Ist die individuelle Lautstärke passend eingestellt?

Wiedergabefehler werden direkt in einem Fehlerdialog angezeigt.

### Einstellungen werden nicht gespeichert

Prüfen Sie, ob das Benutzerverzeichnis und der Ordner `.jingleplayer` beschreibbar sind. Fehler beim Speichern werden direkt in der Anwendung angezeigt.

Die Standarddatei befindet sich unter:

```text
C:\Users\<Benutzer>\.jingleplayer\jingleplayer_settings.json
```

### Audiodateien werden nicht angezeigt

Prüfen Sie den im Dateidialog geöffneten Ordner, die Dateiendung und ob es sich tatsächlich um eine `.mp3`- oder `.wav`-Datei handelt.

### Ein Jingle ist zu laut oder zu leise

Öffnen Sie den Jingle mit einem Rechtsklick und passen Sie seine individuelle dB-Einstellung an. Andere Jingles werden dadurch nicht verändert.

### Aktive Umrandung bleibt sichtbar

Normalerweise wird die aktive Umrandung beim Stoppen oder natürlichen Ende automatisch entfernt. Prüfen Sie bei Problemen, ob die Audiodatei korrekt abgespielt werden kann und ob die Anwendung einen Fehlerdialog anzeigt.

## Tipps

1. Verwenden Sie unterschiedliche Farben für verschiedene Jingle-Gruppen.
2. Verwenden Sie kurze, eindeutige Kacheltexte.
3. Gleichen Sie unterschiedlich laute Jingles über ihre individuellen dB-Einstellungen an.
4. Nutzen Sie die fünf Reihen, um Jingles thematisch zu gruppieren.
5. Sichern Sie bei wichtigen Konfigurationen regelmäßig `jingleplayer_settings.json` und vorhandene Migrationsbackups.

## Technische Kurzinfo

Jingleplayer verwendet pygame für die Audiowiedergabe und PySide6 für die Benutzeroberfläche. Laufende Jingles werden über getrennte Mixer-Kanäle verwaltet, sodass sie gleichzeitig abgespielt und unabhängig voneinander gestoppt oder ausgeblendet werden können.

**Stand:** Dezember 2026

**Anwendung:** Jingleplayer 1.1.0-rc2
