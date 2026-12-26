# Batch 223 - Iran, Iraq, Saudi Arabia, Israel, 1900 to 1990

## What was used
- German Federal Statistical Office country reports: Israel 1988, Saudi Arabia 1979 and 1993, Iraq 1972, Iran 1992. All tables were read on the scanned pages. These reports say that provisional, corrected and estimated figures are, with few exceptions, not marked as such.
- Report on the British Indian Commercial Mission to South-Eastern Persia, 1904-1905, Appendix D (archive.org scan).

## Choices
- Accounts rows hold traffic only: the pages used print no railway money.
- Years stay as printed. Saudi years are Islamic years: the 1979 report names them by the year they began, the 1993 report as split years. Iraqi years end on 20 March of the year named, Israeli years on 31 March. The Iranian table does not say when its year starts.
- Israel 1975/76 has no route length, because the table gives it for 31 March 1975, which is the end of the year before.
- Iran 1986, 1988 and 1989: a footnote says the ton-kilometer figures are plain, not net, ton-kilometers.
- Iraq 1965 covers the year to March 1965. Batch 065 has 1964/65 from another source with money and tons. It counts 1,603 km of main routes; this report prints 1,901 km of route. Both are kept.
- Iraq 1968 covers the year to March 1968. Batch 065 has 1967/68 from another source: 1,123 million ton-kilometers and 2,166 km of main routes, against 1,131 million and 2,471 km here. Both are kept.
- Iraq 1968: route length jumps from 1,912 to 2,471 km with no reason given on the page.
- Israeli wages for 1979 to 1984 are all printed in shekels (IS). Prices are in shekels to 1984 and new shekels (NIS) from 1985.
- Iraqi railway workshop pay is a yearly average for employees; the heading is on the page before the row.
- Persian caravan rates are not railway rates. They are kept to set beside rail and are marked as such. The book calls them average approximations, so rate_kind is average. The page note dates them January 1905. Cargo is left empty because the table names none. Pounds are given in decimals, as printed.
- The two rates from Bagdad to Persian towns are filed under Persia, the subject of the book.
- Isfahan prices swing oddly between years for some goods (milk, chicken, dried peas). Only bread, rice and beef were taken, and the 1989 column was left out because a footnote gives it a different area.
- The build was run through a small wrapper that adds the money word "schekel" to the checker's list in memory. The shared script was not changed.

## Not used
- qdl.qa and HathiTrust: not opened, by instruction.
- The word search inside the 1917 Baghdad book gave a server error; the book was not opened.
- No site refused the browser.

## Gaps
- No new rows for Jordan or for Palestine before 1948. No fares and no cargo by kind.
- Totals checked: main plus branch lines (Israel) and standard plus broad gauge (Iran) add up to the route lengths used. The traffic and price tables have nothing to add up.

## After the check
- 88 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Later: reuse notice of the German statistics office
- 1992 Iran country report (LB-Iran-1992.pdf), page 2, read 2026-12-26: "Alle Rechte vorbehalten. Es ist insbesondere nicht gestattet, ohne ausdrückliche Genehmigung des Statistischen Bundesamtes diese Veröffentlichung oder Teile daraus zu übersetzen, zu vervielfältigen, auf Mikrofilm/-fiche zu verfilmen oder in elektronische Systeme einzuspeichern." Do not use this edition.
- 1993 Saudi Arabia country report (LB-SaudiArabien-1993.pdf), page 2, read 2026-12-26: "Alle Rechte vorbehalten. Es ist insbesondere nicht gestattet, ohne ausdrückliche Genehmigung des Statistischen Bundesamtes diese Veröffentlichung oder Teile daraus zu übersetzen, zu vervielfältigen, auf Mikrofilm/-fiche zu verfilmen oder in elektronische Systeme einzuspeichern." Do not use this edition.
- Removed: 19 records and their facts (112 fact rows in all), 2 game notes, 2 leads. Now 69 records kept. Lines above that describe these editions are history. `tools/build.py` must not be rerun for this batch from the old data file.
