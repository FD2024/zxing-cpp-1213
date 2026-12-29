# ZXing-C++ #1213 · Remaining EAN/UPC false positives

This repository compares [`90633656`](https://github.com/axxel/zxing-cpp/commit/90633656368776cfd36e43bb39d1c73763d67349) with its parent [`c4075c17`](https://github.com/axxel/zxing-cpp/commit/c4075c17) on BarBeR v02, following the discussion in [issue #1213](https://github.com/zxing-cpp/zxing-cpp/issues/1213).

## Evaluation corrections — 29 December 2026

Before repeating the tests, two problems in the earlier evaluation were corrected:

1. **Incomplete annotations:** 626 of 8,748 images are excluded from the scored test set, leaving 8,122 eligible images. The old value analysis already excluded 33 of these; 593 are additional exclusions. Most of the newly excluded cases have generic `1D` annotations that cannot confirm either the target symbology or its value. Excluded images are reported separately, not counted as negatives or accepted as correct detections.
2. **Equivalent representations:** a 12-digit UPC-A and its 13-digit representation with a leading zero now compare equal during scoring. The original values and annotations are preserved.

For `90633656`, excluding incomplete references reduces the earlier remaining FP counts from 562 to 302 at factor 2 and from 543 to 289 at factor 3. Applying UPC-A/EAN-13 equivalence reduces them further to **39 and 31**. These changes concern the evaluation, not an additional decoder modification.

## Repeated test results

All 8,748 BarBeR images were decoded again with both builds and factors 2 and 3. The same 8,122 eligible images, containing 5,327 distinct expected values counted per image, are scored in each configuration. Position and IoU do not affect value matching.

| Downscale factor | FP before | FP after | Correct values lost | New FP introduced |
| --- | ---: | ---: | ---: | ---: |
| 2 | 169 | **39** | 0 | 0 |
| 3 | 87 | **31** | 0 | 0 |

True positives remain 4,237 at factor 2 and 4,148 at factor 3. Both builds passed ReaderTest on 919 images in 50 groups. An independent audit verified the scores and totals; the raw decoded values agree with the historical run.

Both builds use `ReadBarcodes()` with `EAN13 | EAN8 | UPCA | UPCE`, `tryDownscale(true)`, factor 2 or 3, and otherwise the commit defaults. The original Release executables were reused.

## Inspect all remaining FP images

| Factor | Images with TP and FP | Images with FP but no TP | Total FP images |
| --- | ---: | ---: | ---: |
| 2 | 16 | 23 | 39 |
| 3 | 13 | 18 | 31 |

Across both factors there are **48 distinct FP images**, including **22 containing both TP and FP at a factor**. TP-plus-FP means that a correct and an unmatched value were returned in the same image/factor; it does not by itself establish spatial adjacency. Positions are available in the viewer for inspection.

- [Viewer with all 48 original photos](https://github.com/FD2024/zxing-cpp-1213/releases/download/v1.1/BarBeR-1213-v1.1-remaining-FP.zip)
- [Viewer without photos](https://github.com/FD2024/zxing-cpp-1213/releases/download/v1.1/BarBeR-1213-v1.1-viewer.zip)

Extract the ZIP and open `index.html`. **Factor 2** and **Factor 3** are independently selectable; both can be shown at the same time. The viewer has filters for all remaining FP images, TP-plus-FP images and FP-without-TP images. See [Viewer.md](Viewer.md).

## Data and history

The release includes `summary.csv`, `scores.csv`, `remaining-fp-cases.csv`, `excluded-images.csv`, `profile.json` and a file manifest. Barcode values are text; CSV files use semicolons and JSON lists to preserve leading zeros. Scores are based on distinct normalized values per image, not the number of drawn polygons.

The [v1.0 release](https://github.com/FD2024/zxing-cpp-1213/releases/tag/v1.0) retains the historical results and their original criteria. Its FP totals use a different reference selection and exact text matching, so they should not be compared directly with v1.1 as a decoder improvement.

[BarBeR v02](https://ditto.ing.unimore.it/barber/) is from the University of Modena and Reggio Emilia. Dataset photos and annotation material remain under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [DATA.md](DATA.md) and [BarBeR.bib](BarBeR.bib) for sources, processing and required references.
