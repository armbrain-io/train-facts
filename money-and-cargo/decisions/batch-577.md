# Batch 577: Korea (Chosen) and Taiwan, 1910-1920

123 records: 29 fares and 94 everyday prices. No yearly accounts, freight rates, shipments or staff pay were found on the pages opened. No new rows for Japan proper.

## Sources
- An Official Guide to Eastern Asia, vol. 1, second edition, Department of Railways, Tokyo, 1920 (archive.org item chosen-manchuria-siberia-2). The item record gives Public Domain Mark 1.0. The pages say only "Digitized by Google". Batch 576 used the Manchuria part of the same book; this batch uses the Chosen part.
- Terry's Japanese Empire, copyright 1914 (archive.org item terrysjapaneseem00terr, Brigham Young University copy). The item page prints no licence or rights line and no HathiTrust mark.

## Choices
- No price is dated in either book, so year is empty on every row. Each summary gives the year printed in the book.
- Money is kept as printed: ¥ (yen) or sen.
- Place names are the guide's Japanese readings; summaries add today's name for the larger towns.
- Railway name is filled only where a page names the line's owner. The Chosen Railways name for the Keijo-Shingishu line comes from page 137 (scan n277).
- Price ranges (Japanese inns, some rickshaw fares, the Fusan Station Hotel's American plan) were left out because the amount field takes one number. "And upward" prices are entered as the lowest price.
- Coast and ocean steamer fares are entered as everyday prices, except the Fusan-Shimonoseki steamer, which the Department of Railways ran.
- Travel times with a small printed fraction that could not be read for certain were left out.

## Mismatches
- Taikyu to Keishu by light railway, first class: page 12 prints 2.16 yen, page 25 prints 2.58. Both are kept (field amount_conflicting).
- Tram to Fusan-chin: page 1 prints 6 sen, page 6 prints 9 sen from Fusan Station to the castle ruins. Both are kept.
- Main-line fares were divided by the printed miles as a reading check: about 7 sen a mile first class and 4.5 sen second class on every route with a printed distance.

## Skipped
- Official Guide, vol. 4 (archive.org item b-17-e.-asia-guide-book-vol.-4-china-wm): batch 576 found a non-commercial, no-derivatives licence. Not opened. A vol. 1 copy with a similar item name (b-16-e.-asia-guide-book-vol.-1-manchuria-wm) was not opened either.
- Volumes 2 and 3 of the guide (Japan) were used by batches 481 and 527 and were not reopened.
- Steamer fares in the same sentence of Terry's book to Takao, Tamsui and other ports were left out.

## Gaps
- Earnings and traffic for Korea, Japan and Taiwan in these years were not looked for beyond one text search for "receipts" in the guide, which found nothing. Earlier batches hold many such rows.

`tools/build.py` must not be rerun for this batch: two amount_conflicting facts were added by hand afterwards.

## After the check
- 123 records kept, none removed (112 Korea, 11 Taiwan). `tools/build.py` must not be rerun for this batch from the old data file.
