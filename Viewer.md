# BarBeR · Remaining EAN/UPC false positives

[English](#english) · [Deutsch](#deutsch)

## English

Extract the entire archive and open `index.html` in a desktop browser. No server, installation or internet connection is needed.

The full package contains all **48 original BarBeR photos** with a remaining value FP in `90633656` at factor 2 or 3. The smaller package contains the same results without photos. Click **Select image folder** and choose your existing `dataset/images` directory if needed. Files are read locally and are not uploaded. The folder must be selected again after reloading the page.

**Factor 2** and **Factor 3** are separate checkboxes. Select either factor or both. With both selected, the viewer shows a before/after pair for each factor. Browsing never changes the factor selection. If neither is selected, select at least one to display cases.

The filters apply to the selected factors and the results after the change:

- **All remaining FP images:** 48 unique images across both factors; 39 at factor 2, 31 at factor 3.
- **TP and FP in the same image:** 22 unique images across both factors; 16 at factor 2, 13 at factor 3.
- **FP without TP:** 26 unique images across both factors; 23 at factor 2, 18 at factor 3.

An image appears once in navigation, even if affected at both factors. Factor-specific FP counts are shown separately. Search by original filename or barcode value. Use the arrow buttons or the keyboard left/right arrows to browse.

The left panel is `c4075c17`, the right panel `90633656`. Dashed cyan outlines are reference regions, green detections have a confirmed value, and red detections have an unmatched value. Original values remain visible. UPC-A/EAN-13 equivalence was applied during scoring and is always active in this viewer. Position and IoU do not determine the colors or case selection.

Disable **Zoom to barcode** to see the whole photo. The reference and result positions let you inspect whether a wrong reading is spatially close to a correct one. TP-plus-FP classification alone does not establish that relationship. A factor can show no FP for a photo selected because of the other factor; both factor panels remain available for comparison.

This viewer contains the 48 remaining-case photos, not all 8,748 dataset images. The accompanying CSV files cover the revised BarBeR evaluation. **626 images with incomplete reference information are not scored.** Their exclusion list is supplied separately. The original annotations have not been corrected or replaced by decoder output.

## Deutsch

Das vollständige Archiv entpacken und `index.html` im Desktop-Browser öffnen. Server, Installation und Internetverbindung sind nicht nötig.

Das Fotopaket enthält alle **48 unveränderten BarBeR-Originalfotos** mit verbliebenem Wert-FP bei Faktor 2 oder 3. Beim Paket ohne Fotos über **Bildordner wählen** den eigenen Ordner `dataset/images` auswählen. Die Dateien werden lokal gelesen und nicht hochgeladen. Nach dem Neuladen muss der Ordner erneut gewählt werden.

**Faktor 2** und **Faktor 3** sind unabhängige Kontrollkästchen. Ein Faktor oder beide können ausgewählt werden. Für jeden ausgewählten Faktor erscheinen Vorher und Nachher nebeneinander. Beim Blättern bleibt die Auswahl unverändert. Ohne ausgewählten Faktor werden keine Fälle angezeigt.

Die Filter beziehen sich auf die ausgewählten Faktoren und die Ergebnisse nach der Änderung:

- **Alle verbliebenen FP-Bilder:** zusammen 48 Bilder; Faktor 2: 39, Faktor 3: 31.
- **TP und FP im selben Bild:** zusammen 22 Bilder; Faktor 2: 16, Faktor 3: 13.
- **FP ohne TP:** zusammen 26 Bilder; Faktor 2: 23, Faktor 3: 18.

Jedes Bild wird beim Blättern nur einmal gezählt. FP-Zahlen werden je Faktor separat angezeigt. Dateinamen oder Barcodewerte suchen und mit den Pfeiltasten bzw. Pfeilschaltflächen blättern.

Links steht `c4075c17`, rechts `90633656`. Cyan gestrichelt sind die Sollregionen; grüne Funde sind im Wert bestätigt, rote Funde unbestätigt. Originalwerte bleiben sichtbar. Die UPC-A/EAN-13-Gleichsetzung wurde bereits bei der Auswertung angewendet und ist in diesem Viewer immer aktiv. Position und IoU beeinflussen weder Wertfarben noch Fallauswahl.

**Ausschnitt** ausschalten, um das ganze Foto zu sehen. An den Fundpositionen lässt sich prüfen, ob der Fehlwert räumlich nahe am korrekten Fund liegt. Die Einordnung als TP-plus-FP allein sagt dies noch nicht aus. Ein Bild kann bei einem Faktor keinen FP aufweisen und wegen des anderen Faktors in der Auswahl stehen.

Der Viewer zeigt die 48 verbliebenen Fälle. Die beigefügten CSV-Dateien enthalten die neue BarBeR-Auswertung; **626 Bilder mit unvollständiger Referenz wurden nicht bewertet** und stehen in einer separaten Ausschlussliste. Originalannotation und Originalbilder bleiben unverändert.
