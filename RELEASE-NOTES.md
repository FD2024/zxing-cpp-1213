# Remaining EAN/UPC false positives — revised BarBeR evaluation

Before repeating the comparison of `c4075c17` and `90633656`, two evaluation problems were corrected:

- **626 images with incomplete reference information are excluded from scoring**, leaving 8,122 eligible BarBeR images. This includes the 33 images already excluded from the earlier value analysis and 593 additional images. Generic `1D` annotations do not establish that an image is free of EAN/UPC codes.
- **UPC-A/EAN-13 equivalence is applied during scoring:** a 12-digit UPC-A value and its representation with one leading zero match. Other leading zeros are preserved.

The original annotations are unchanged. All 8,748 images were decoded again; excluded images do not contribute TP, FP, FN or TN. Only values are evaluated, with each distinct normalized value counted once per image. Position and IoU are not scoring criteria.

## Effect of the evaluation corrections

These are the remaining FP counts for the same `90633656` decoder results:

| Factor | Previously reported | After excluding incomplete references | After also applying UPC-A/EAN-13 equivalence |
| --- | ---: | ---: | ---: |
| 2 | 562 | 302 | **39** |
| 3 | 543 | 289 | **31** |

## Repeated comparison

| Factor | FP before (`c4075c17`) | FP after (`90633656`) | TP before → after | FN before → after |
| --- | ---: | ---: | --- | --- |
| 2 | 169 | **39** | 4237 → 4237 | 1090 → 1090 |
| 3 | 87 | **31** | 4148 → 4148 | 1179 → 1179 |

No previously confirmed value was lost, and no new FP value was introduced. Both ReaderTests passed on 919 images in 50 groups. The rerun reproduced the previous raw decoded values, and an independent audit checked every new score and total.

## All remaining cases

| Factor | FP images | With both TP and FP | With FP but no TP |
| --- | ---: | ---: | ---: |
| 2 | 39 | 16 | 23 |
| 3 | 31 | 13 | 18 |

There are **48 unique photos** across both factors, including **22 with TP and FP in the same image/factor**. Both categories refer to value matching; the positions are shown for inspection, not used to infer that every such pair is spatially adjacent.

- **`BarBeR-1213-v1.1-remaining-FP.zip`** includes the offline viewer and all 48 original photos, about 35 MB of JPEG data before packaging.
- **`BarBeR-1213-v1.1-viewer.zip`** includes the same viewer and results without photos. Select an existing BarBeR image folder.

Extract the complete ZIP and open `index.html`. Select **Factor 2** and **Factor 3** independently; either or both can be displayed. Browse all remaining FP cases, only TP-plus-FP images, or FP-without-TP images. The photos and viewer work offline.

The packages include the BarBeR summary, per-image scores, remaining-case list, excluded-image list, evaluation profile, manifest and data credits. Original photos and relevant VIA files are unchanged. The included annotation files retain entries for other images; only the 48 listed photos are bundled.

The dataset material remains subject to [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See `DATA.md`, `LICENSE_AND_CITATION.txt` and `BarBeR.bib` in the archive. The historical v1.0 results remain available under their original evaluation rules.
