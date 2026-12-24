# BarBeR · ZXing-C++ #1213

[Deutsch](#deutsch) · [English](#english)

## Deutsch

1. Das ZIP vollständig in ein beliebiges Verzeichnis entpacken. Die HTML-Datei direkt aus der ZIP-Vorschau zu öffnen kann das Laden der Bilder verhindern.
2. **index.html** in einem aktuellen Desktop-Browser öffnen. Es werden weder ein Server noch Python, ZXing oder eine Internetverbindung benötigt. Die Sprache lässt sich oben rechts wechseln.

Das Paket **BarBeR-1213.zip** enthält die 177 Originalfotos mit geänderten Erkennungsergebnissen. **BarBeR-1213-Viewer.zip** enthält nur die Ansicht, Ergebnisse und Dokumentation. Beide enthalten die EAN/UPC-Referenzdaten und gespeicherten Ergebnisse für alle 8.748 Bilder von BarBeR v02.

### Eigene Bilder

- **Ohne Kopieren** auf „Bildordner wählen“ klicken und bevorzugt den Ordner `dataset/images` des vorhandenen BarBeR-Datensatzes auswählen. Auch der übergeordnete Ordner funktioniert. Falls der Browser nach dem Hochladen fragt, bezieht sich das auf die Auswahl für die lokale Seite. Die Anwendung sendet keine Daten. Nach einem Neuladen den Ordner erneut auswählen.
- **Dauerhaft** die gewünschten JPEGs mit unveränderten Dateinamen nach `images/` neben `index.html` kopieren. Alternativ den vorhandenen Verzeichnisbaum als `dataset/images/` oder `BarBeR/dataset/images/` neben `index.html` ablegen. Es ist keine Konfigurationsdatei nötig.
- Der ausgewählte Ordner hat Vorrang. Fehlende Dateien werden in den drei genannten Unterordnern in dieser Reihenfolge gesucht. „Lokale Unterordner“ hebt die Ordnerauswahl auf. `changed-images.txt` nennt die 177 benötigten Originaldateien.
- Für „Alle 8.748 Bilder“ den vollständigen Bildbestand bereitstellen. Die Suche bezieht sich auf den aktiven Filter. Nur unveränderte BarBeR-v02-Originale verwenden, da die gespeicherten Koordinaten Originalgröße und Ausrichtung voraussetzen.

### Vergleich lesen

Der Browser zeigt die Fotos gemäß EXIF an. Die Fundkoordinaten sind auf diese Ansicht umgerechnet. Die IoU-Anzeige ist auf drei Nachkommastellen gerundet. Für den Grenzwert 0,5 gilt der ungerundete Wert.

Links steht der Vorgänger `c4075c17`, rechts die Heuristik `90633656`. Die Ansicht zeigt gespeicherte Ergebnisse von `ReadBarcodes()` für EAN-13, EAN-8, UPC-A und UPC-E. Sie startet mit dem ersten IoU-Beispiel. In beiden Beispielen überdeckt der falsche Fund die Sollregion besser als der richtige.

- Mit ← und → blättern oder nach Dateiname bzw. Barcodewert suchen. „Geänderte Bilder“ enthält jedes Bild einmal, wenn sich der Fund bei Faktor 2 oder 3 geändert hat. Beim Blättern wird ein betroffener Faktor gewählt. Über „Änderung beim gewählten Faktor“ lässt sich ein Faktor festhalten.
- Cyan gestrichelt markiert die Sollregion. Grün zeigt einen im Bild bestätigten Wert, Rot einen unbestätigten und Gelb einen unbekannten Referenzwert. Der Vergleich erfolgt exakt einschließlich führender Nullen. Die Farbe ist unabhängig von der Position.
- S1, S2 usw. sind Sollregionen, F1, F2 usw. sind Funde. IoU ist Schnittfläche geteilt durch Vereinigungsfläche. 1 bedeutet deckungsgleich, 0 bedeutet keine gemeinsame Fläche. „–“ steht für eine fehlende oder nicht messbare Region. „Ausschnitt“ abschalten, um das ganze Foto zu sehen.

## English

1. Extract the entire archive into any folder. Opening the page inside the ZIP preview can prevent images from loading.
2. Open **index.html** in a current desktop browser. No server, Python, ZXing installation or internet connection is needed. Use the language button at the top right.

**BarBeR-1213.zip** includes the 177 original photos with changed detections. **BarBeR-1213-Viewer.zip** contains the viewer, results and documentation only. Both include EAN/UPC references and saved results for all 8,748 BarBeR v02 images.

### Use your own images

- **Without copying**, click “Select image folder” and select the existing BarBeR `dataset/images` folder. Its parent folder also works. The browser may call this an upload. The page reads files locally and sends nothing. Select the folder again after reloading the page.
- **For persistent access**, copy the JPEGs with their original filenames into `images/` next to `index.html`. Alternatively place the existing directory tree under `dataset/images/` or `BarBeR/dataset/images/` next to `index.html`. No configuration is required.
- The selected folder takes priority. Missing files fall back to the three relative folders in the order above. “Use local subfolders” clears the selection. See `changed-images.txt` for the 177 original filenames.
- To browse “All 8,748 images”, provide the full image set. Search operates within the active filter. Keep BarBeR v02 images at their original size and orientation so the coordinates align.

### Read the comparison

The browser displays photos using their EXIF orientation. Detection coordinates are mapped to that view. IoU is displayed to three decimal places. The 0.5 threshold uses the unrounded value.

The left panel shows the parent commit `c4075c17` and the right panel the heuristic in `90633656`. The viewer displays saved `ReadBarcodes()` results for EAN-13, EAN-8, UPC-A and UPC-E. It opens on the first IoU example. The two example buttons show cases where an incorrect value had higher overlap than the correct one.

- Use ← and → or search by filename or barcode. “Changed images” lists each image once if detections changed at factor 2 or 3. Browsing selects an affected factor. Choose “Changed at selected factor” to keep the factor fixed.
- Dashed cyan marks reference regions. Green means a value matched a reference in the image, red means unmatched and yellow means unknown. Exact matching preserves leading zeros. Color is independent of position.
- S1, S2 etc. are references and F1, F2 etc. are detections. IoU is intersection area divided by union area. 1 means perfect overlap, 0 means no shared area. A dash means no measurable reference. Uncheck “Zoom to barcode” for the entire photo.

## Lizenz und Literatur / License and references

[BarBeR · CC BY-NC-SA 4.0 · Quellen und Publikationen / Credits and publications](DATA.md) · [BibTeX](BarBeR.bib)
