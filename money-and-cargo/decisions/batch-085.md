# Batch 085 - Ghana, the Congo, Angola and French West Africa, 1890 to 1980

## Choices

- Main sources: World Bank reports on the Congo's transport (1968), Senegal railways (1972), the Abidjan-Niger railway (1977), Zaire's railways (1979), Ghana (1973) and the Gold Coast (1953); two country reports of the German Federal Statistical Office (Ghana 1978, Angola 1977); the UK Parliament debates of July 27, 1904; a Belgian colonial journal of April 1922; a Belgian book of 1922 and a French book on Dahomey of 1900.
- Where the scans come from: the World Bank reports are on the Bank's own documents site. Older covers say "restricted", but the pages carry the Bank's stamp "Public Disclosure Authorized". The German reports are on the joint library site of the German statistical offices. The Belgian journal and the Dahomey book are Smithsonian Libraries scans on archive.org, the Belgian book is a University of Toronto scan. None has a Google or HathiTrust mark.
- Money: Congo figures for 1959 to 1967 are printed in zaires, although the zaire only came in after June 23, 1967 (1 zaire = 1,000 Congolese francs). Nothing was converted. Senegal, Ivory Coast and Upper Volta are in CFA francs. Ghana wages are in pesewas and new cedis, the grower's cocoa price of 1973 is printed in pounds sterling. Angola is in escudos.
- Country names follow the time of the source: Belgian Congo (1920s), Democratic Republic of the Congo (1968 report, also for 1959), Zaire (1970s), Gold Coast and Ghana.
- Senegal accounts use the ending year of the financial year. Rates and wages keep the split year as printed.
- Senegal rates and fares are average income per ton-km or passenger-km, not tariff prices. The table says "unit-km".
- Losses printed in brackets or in a "Deficit" column are written with a minus sign, with "_words" set only on those rows. It is also set on ranges, on the three 1904 rates (the web transcription prints the figure 1 as the letter l) and on one row for rice, whose French word has only three letters.
- The 1904 class rates come from a member's question; the minister's answer did not dispute them.
- Years left empty: the 15 franc export rate on the Matadi line (the page says "recently"), the Dahomey buying prices and the porter cost before the Gold Coast railway.
- Katanga prices of 1921 come from a report on that year; the year is quoted from its page 641.
- Forecast, budget and provisional columns were not used, except where the summary says "preliminary" or "provisional" (Matadi-Kinshasa 1967, Abidjan-Niger traffic 1976). Track costs of 1968-69 and 1977 are plans and say so.
- The build tool's money check does not know zaire, CFAF, the cedi sign or Esc; these were added in a wrapper outside the repo. The tool is unchanged. The wrapper also sets some English translations.

## Totals checked

- Matadi-Kinshasa 1966: 2,697 less 1,885 is 812, the page prints 802. 1961: 125 against 124 printed (rounding).
- Katanga traffic table 1959: 183.0 and 12.3 make 195.3, the page prints 185.3 for goods to Port Francqui. Not used. The columns that are used add up.
- Zaire freight 1968 to 1977, Senegal income 1966 to 1970, Abidjan-Niger income and costs 1970 to 1976, Ghana rail ton-miles 1969 and Katanga food of 1921 (11,618 tonnes) all add up.
- Senegal 1968/69: 1,776.0 thousand tons does not fit the ton-km and average haul on the same page, so tons are left out for that year.
- Abidjan-Niger tons: the table by goods plus own goods gives 748.5 for 1970 (748 in the traffic table), but 885.5 against 955 in 1973, 724.3 against 787 in 1974 and 660.7 against 717 in 1975. Said in the summaries.
- Senegal averages checked by division (for example 288 / 112 = 2.57).
- Ghana 1974: 1,132 thousand tonnes in the German report; a World Bank report says about 1.2 million tons.

## Gaps

- No railway rows for 1905 to 1920 or 1923 to 1946. No fares except Senegal averages. Angola has no railway money. Nothing for the Congo-Ocean line.
- Railway pay by job was found only for Ghana.

## Sites skipped

- www.loc.gov: a security check for robots came up; left alone. It holds the 1920 British handbooks on Angola and the Belgian Congo.
- libsysdigi.library.illinois.edu: shut down on December 21, 2026; the Gold Coast annual reports went to HathiTrust, which is not used.
- archive.org item blue-book-gold-coast-1919: a private upload of a Google Books scan; not used.
- www.lachambre.be, document K30811846: the page fetcher got a client error; not opened in the browser.
- cia.gov reading room: the page fetcher shows only a general page.
- HathiTrust, gallica.bnf.fr and openknowledge.worldbank.org were not opened, as instructed.

## For the checker

- The page fetcher opens the World Bank, German and Parliament pages, and the archive.org records and searches. It got a server error on the one single archive.org page image tried; those images were read in the browser.
- The German PDFs load slowly in the browser: open the page, then take a second screenshot.
- Run the wrapper, not `tools/build.py` alone, if the batch has to be rebuilt before the check.

## After the check
- 115 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 5 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
