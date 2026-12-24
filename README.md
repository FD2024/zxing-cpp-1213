# ZXing-C++ #1213 · EAN/UPC false positives

In [issue #1213](https://github.com/zxing-cpp/zxing-cpp/issues/1213), @axxel asked whether the new heuristic reduces false positives and whether it misses previously readable symbols. This test compares [`90633656`](https://github.com/axxel/zxing-cpp/commit/90633656368776cfd36e43bb39d1c73763d67349) with its parent [`c4075c17`](https://github.com/axxel/zxing-cpp/commit/c4075c17).

## Results

**The heuristic removed 134 false positives at factor 2 and 60 at factor 3 on BarBeR.** On ETB it removed the only false positive at each factor. Both datasets retained every previously correct value, and neither gained a new false positive.

| Dataset | Downscale factor | False positives before | After | Reduction | Correct values lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| BarBeR | 2 | 696 | 562 | 19.25% | 0 |
| BarBeR | 3 | 603 | 543 | 9.95% | 0 |
| ETB | 2 | 1 | 0 | 100% | 0 |
| ETB | 3 | 1 | 0 | 100% | 0 |

The table counts each distinct EAN/UPC value once per image. A value counts as correct if it appears in the image annotations, regardless of position. Each row represents a separate run.

Both builds also passed ZXing ReaderTest (919 images in 50 groups). Unexpected symbols dropped from two to one.

## Test configuration

- **BarBeR v02** — 8,748 images. The value comparison covers 8,715 images. The remaining 33 contain regions with unknown values and contribute only to localization.
- **ETB** — 57 annotated images from FD2024’s personal test collection, including 11 without a target barcode.
- **Decoder** — Both builds used `ReadBarcodes()` with `EAN13 | EAN8 | UPCA | UPCE`, `tryDownscale(true)` and `downscaleFactor(2)` or `downscaleFactor(3)`. All other options kept their defaults.

## Localization

BarBeR lost one localization match per factor. This separate check requires an intersection over union (IoU) of at least 0.5 between the detected and annotated regions, regardless of the decoded value.

| Factor | Image | Correct value retained (IoU) | Incorrect value removed (IoU) |
| ---: | --- | --- | --- |
| 2 | `4056800563081-01_N95.jpg` | `4056800563081` (0.445) | `0016822563081` (0.663) |
| 3 | `4005808811519-01_N95.jpg` | `4005808811519` (0.489) | `7105148811419` (0.733) |

In both images, only the incorrect value cleared the overlap threshold. The correct value and its polygon stayed unchanged. **Every detection that previously matched both value and location was retained.**

## Interactive comparison

The offline viewer shows the two builds side by side with reference polygons, detected values and overlap scores. Start with either image above to see why the localization score changed.

- [Download the viewer with all 177 affected BarBeR photos](https://github.com/FD2024/zxing-cpp-1213/releases/download/v1.0/BarBeR-1213.zip) (143 MB)
- [Download the viewer without photos](https://github.com/FD2024/zxing-cpp-1213/releases/download/v1.0/BarBeR-1213-Viewer.zip) (346 kB) if you already have BarBeR v02.

Extract the entire archive and open `index.html` in a desktop browser. Both packages contain results for all 8,748 BarBeR images. See the [viewer instructions in English](Viewer.md#english) or [German](Viewer.md#deutsch).

## Detailed results

The CSV files use semicolons as separators. Import barcode values as text to preserve leading zeros.

- [Results by dataset, factor and scoring method](ZXing-1213-summary.csv)
- [Changes by image](ZXing-1213-changes.csv)
- [True negatives and specificity](ZXing-1213-TN.csv)
- [ETB overlap measurements](ETB-IoU.csv)

## Credits and license

[BarBeR v02](https://ditto.ing.unimore.it/barber/) is a dataset from the University of Modena and Reggio Emilia. The BarBeR images and adapted annotations are subject to [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [data sources, processing and credits](DATA.md) and [BibTeX references](BarBeR.bib). The downloads exclude ETB photos.
