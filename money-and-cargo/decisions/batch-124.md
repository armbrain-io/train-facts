# Batch 124 - Central Asia, Mongolia, Libya and Eritrea, 1890 to 2026

## Sources used (all read on the page itself in the browser, and all open to the page fetcher)
- Japanese lender's 2004 evaluation of the Mongolian railway: cargo by item 1993-2002, income statement 1997-2001, passengers 1999-2002. PDF pages 8, 9, 19.
- Three CAREC railway sector reports (Mongolia, Tajikistan, Kyrgyz Republic; 2020-2021 files): cargo by item and accounts 2014-2018. PDF page = printed page + 9 (Mongolia), + 8 (Tajikistan), + 7 (Kyrgyz Republic).
- Travel book on the Central Asian Railway, London 1890, and The Heart of Asia, London 1899 (archive.org scans from the University of Toronto).
- L'Eritrea economica, Novara-Rome 1913 (archive.org scan).

## Choices
- Rows for 1887, 1888 and 1889 come from a book dated 1890. They are just before the batch years but no other batch has this railway.
- Country is "Russian Empire" for the Central Asian (Transcaspian) Railway, as in earlier batches, and "Bokhara" for prices in that city. The 1899 book uses both railway names; each row keeps the name on its page.
- The 1993 column of the Mongolian cargo table is headed "Appraisal", so it is not used as a record. The 1994 and 2002 columns are.
- Undated prices keep an empty year: Eritrean rates, fares and camel hire (book dated 1913), construction wages, rails per verst, sugar at Bokhara, and the two Tajik wagon prices.
- The Eritrean page prints money only as "L.", so rates, fares and accounts all say "L. (as printed)". Page 153 of the same essay writes "lire", but about savings deposits, not these charges.
- The 1899 book prints Russian money in pounds, shillings and pence. Kept as printed, not turned back into roubles.
- Forecast and base-case tables in the three CAREC reports are left out. The average rows are left out too.
- Road haulage prices between Asmara and Nefasit are left out (carriers, not the railway). The camel freight price by Orenburg is left out for the same reason.
- Eritrean financial year 1906-07 is kept as printed.

## Sums and conflicts
- Mongolian cargo 1993-2002, income and spending 1997-2001: all columns add up.
- Mongolia Table 2.4 (exports): items add to the totals. The four minerals listed under "Mining goods" add up to less than that line in 2016, 2017 and 2018 (2018: 6,983.9 against 7,011.8). Not explained by the report.
- Mongolia Table 2.6 (imports): 2015 items add to 2,158.2, printed total 2,188.2. The 2018 column used here adds up.
- Mongolia Table 4.1: the printed average transport revenue (392.4) does not match the five years, and the text's 66% rise does not match 427.9 to 616.0.
- Tajikistan Table 2.5: only the 2015 columns and the 2018 export column add up (within 1), so only those are used. The 2014 export column and the 2016, 2017 and 2018 import columns do not. The report itself warns of a conflict with its Table 2.3.
- Kyrgyz Table 2.2: 2015 items add to 5,911, printed total 5,872. Not used. 2014 and 2018 add up.
- Central Asian Railway 1888: page 283 prints receipts of 1,965,218 roubles against expenses of 2,264,563. Pages 416-417 report a claimed surplus of 109,000 roubles over 2,500,000 of expenses. Net result left empty; the two conflicting figures are kept as facts.
- Central Asian Railway goods: 350,674 tons in 1889 (1890 book) against 185,000 in 1893 and 249,000 in 1897 (1899 book). The two books may count differently. Both kept, with the first author's own doubt noted.
- 1897 exports add to 109,000 tons, and imports to about 70,000 with the tea turned into tons.
- Eritrea 1906-07: expenses less receipts equals the printed loss.

## Sites skipped
- ebiblio.istat.it (Italian yearbooks): browser got 403 Forbidden. Not tried again or elsewhere.
- journals.rudn.ru: page fetcher refused (client error).
- qdl.qa (British military report on Russian Turkistan): the pages holding the railway appendix gave the fetcher a client error. No figures taken.
- documents1.worldbank.org, "Libya - The economy" (1958): server error 500 in both browser and fetcher.
- digitallibrary.un.org, report on Libya (A/1970, 1951): blank page in the browser, so nothing taken from the fetcher's text.

## Gaps
- Libya: no rows. Every source found was refused, blank or broken.
- Turkmenistan as a modern country, Mongolia before 1994, and all of Central Asia between 1899 and 1991: no rows here.
- No passenger fares for Mongolia or Central Asia.

## Check
- All 99 records were read again on the page. Changes are in batch-124-check.csv. No record was removed.
- The two Tajik wagon prices are kept as rates, but the report calls them the cost of shipping for the whole trip, not a tariff.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
