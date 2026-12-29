Hi @axxel,

Before repeating the comparison, I corrected two problems in my evaluation that had inflated the number of remaining false positives:

1. **Incomplete reference annotations:** 626 of the 8,748 BarBeR images are now excluded from the scored test set because their annotations do not provide enough information for an EAN/UPC value comparison. Most have a generic `1D` annotation without a known barcode value. The earlier value evaluation already excluded 33 images with unknown target values, so this adds 593 exclusions. The original annotations remain unchanged.
2. **UPC-A/EAN-13 equivalence:** a 12-digit UPC-A value and its 13-digit representation with one **leading** zero are now treated as the same value during scoring. Previously, these equivalent representations could be counted as a false positive and a missed expected value.

These two evaluation corrections already reduce the remaining FP counts for `90633656` substantially:

| Downscale factor | Previously reported FP | After excluding incomplete references | After also applying UPC-A/EAN-13 equivalence |
| --- | ---: | ---: | ---: |
| 2 | 562 | 302 | **39** |
| 3 | 543 | 289 | **31** |

This reduction comes from correcting the evaluation, not from an additional change to your heuristic.

I then repeated the comparison of `c4075c17` and `90633656`. All 8,748 images were decoded again with both versions and both factors; scoring uses the same 8,122 eligible images for every configuration. Only barcode values are compared; position and IoU do not affect the result.

| Downscale factor | FP before (`c4075c17`) | FP after (`90633656`) | Correct values lost | New FP introduced |
| --- | ---: | ---: | ---: | ---: |
| 2 | 169 | **39** | 0 | 0 |
| 3 | 87 | **31** | 0 | 0 |

To answer your specific question: **the remaining wrong readings are not all lone detections.**

| Downscale factor | Images with both a confirmed value and an FP | Images with an FP but no confirmed value |
| --- | ---: | ---: |
| 2 | **16** | 23 |
| 3 | **13** | 18 |

Across both factors, there are **22 distinct images with both a confirmed and an incorrect value**, and **48 distinct images with remaining FP cases altogether**. Since the set is small, I have included all 48 original photos rather than limiting the download to ten examples.

The [v1.1 release](https://github.com/FD2024/zxing-cpp-1213/releases/tag/v1.1) contains the updated offline viewer and the full photo set. Factor 2 and Factor 3 can be selected independently, including displaying both together. The viewer separates images containing both TP and FP from those containing FP without TP.

The TP-plus-FP category means that both values were returned for the same image and factor. Their positions remain visible so you can inspect which are nearby conflicting readings relevant to this heuristic. I have not used a proximity threshold to classify all 22 as failures of that particular rule.

Both builds also passed ReaderTest on 919 images in 50 groups. The independently checked rerun reproduced the earlier raw decoded values; the changes above are in the evaluation.
