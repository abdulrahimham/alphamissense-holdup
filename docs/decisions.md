# Decision log

## 001. Compare the September 2023 and December 2026 ClinVar files

- **Date:** 2026-12-10
- **Decision:** Use the September 2023 monthly ClinVar file as "old" and the December 2026 monthly file as "new", both downloaded from ClinVar's dated archive.
- **Alternatives:** The August or October 2023 file as "old". The current variant_summary.txt.gz file instead of a dated one.
- **Why:** The September 2023 file is dated Sept 7, 2023, before AlphaMissense came out on Sept 19, 2023, so none of its labels could have used AlphaMissense. It's the latest file from before that date, so it keeps as many old labels as possible. The August file would push a month of pre-AlphaMissense labels into the "new" group, and the October file could include labels made after AlphaMissense was public. I use dated archive files because ClinVar keeps updating the current file, so my results would change every time I reran the code.
- **Tradeoff:** Labels added between Sept 7 and Sept 19, 2023 count as "new" even though they came before AlphaMissense. That's a small 12-day gap. Also, NCBI moves old files into year folders (the 2023 file is already in a 2023/ folder), so the hardcoded 2026-12 URL may need updating later.