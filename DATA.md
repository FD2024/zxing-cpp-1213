# BarBeR data and credits

[BarBeR v02](https://ditto.ing.unimore.it/barber/) is a dataset from the University of Modena and Reggio Emilia. Credit for the photographs and source annotations remains with their respective contributors.

## License and processing

The dataset documentation identifies the license as [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Preserve attribution, the license reference and original contributor notices; use the material for noncommercial purposes and identify adaptations. Adapted dataset material is distributed under the same license. No endorsement is implied. See the original `LICENSE_AND_CITATION.txt` for the dataset's license and citation links.

The full v1.1 archive contains 48 selected, **unchanged original JPEGs**, under `dataset/images/` with their original filenames. Relevant **unchanged original VIA JSON files** are included under `Annotations/VIA/`. These JSON files also contain records for photos not selected for this archive. File checksums are recorded in `manifest.json`. The viewer-only archive includes the same metadata and original annotation files without photos.

The selection consists of all images with at least one remaining unmatched EAN/UPC value in `90633656` under the revised value-only profile at downscale factor 2 or 3. It is not a new annotation of the photos. The evaluation excludes images with incomplete reference information and treats UPC-A and its zero-prefixed EAN-13 representation as equivalent. Original annotation values are retained alongside comparison values.

When multiple VIA records refer to one photo, records matching its file size take priority; otherwise the first record in alphabetical source-file order is used. The viewer overlays use reference data and stored decoder positions from the historical comparison, whose decoded values were verified against the repeated run. EXIF orientation is accounted for in the overlay coordinates, including the reference-coordinate transformations on the affected SKUU DSP Lab images. Photos and source JSON files are not changed by these transformations. Neither position nor IoU is used in the revised value score.

`evaluation-cases.json`, the viewer payload and CSV files are extracted or derived representations. They do not replace the original VIA files. Test results, viewer code and dataset material are identified separately; this package does not relicense the photographs as ZXing-C++ software test fixtures.

## Required BarBeR references

1. Enrico Vezzali, Federico Bolelli, Stefano Santi and Costantino Grana. [BarBeR: A Barcode Benchmarking Repository](https://doi.org/10.1007/978-3-031-78447-7_13). In A. Antonacopoulos, S. Chaudhuri, R. Chellappa, C.-L. Liu, S. Bhattacharya and U. Pal (eds.), *Pattern Recognition*, 27th International Conference, ICPR 2024, Kolkata, India, 1–5 December 2024, Proceedings, Part XVII. Lecture Notes in Computer Science **15317**, pp. 187–203. Springer, Cham, 2025 (online 3 December 2024). DOI 10.1007/978-3-031-78447-7_13.
2. Enrico Vezzali, Federico Bolelli, Stefano Santi and Costantino Grana. [State-of-the-art review and benchmarking of barcode localization methods](https://doi.org/10.1016/j.engappai.2025.110259). *Engineering Applications of Artificial Intelligence* **147**, article 110259, May 2025. Elsevier. DOI 10.1016/j.engappai.2025.110259.

See `BarBeR.bib` for BibTeX entries and the [official citation list](https://ditto.ing.unimore.it/barber/cite/) for the dataset's current instructions.
