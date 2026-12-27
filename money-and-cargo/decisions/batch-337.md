# Batch 337 - Colombia, railway pay, running costs and accounts, 1900 to 1975

## Choices
- No pay rows. The one good pay source, the December 1952 railway pay scale in the Colombian statistics office's bulletin 30, could not be opened (see below).
- All records come from one book on Colombian railways, printed in 1923 (University of Toronto scan on archive.org). Batches 071 and 267 used it for tariffs and a few account years; this batch adds the yearly accounts they left. Every number was read on the page image.
- Where only "$" is printed, the currency is "$ (as printed; Colombian book)", as in batches 071 and 267. The La Dorada accounts for 1905 and 1909 are in pounds.
- "Toneladas" is kept beside "tons" because the book does not say in these tables which ton it means. Tariffs per ton use the tonne-kilometer unit, as in batches 071 and 267.
- fiscal_year_end is empty: the tables print only a year.
- Lengths without a year are in the summary only. Lengths tied to a year (Caldas 1917 and 1919, Pacífico 1919 and 1920) are in route_length.
- Fares and rates have no year: the book calls them current but gives no date.
- The Cúcuta tariff was converted to gold by the book's author. Its accounts say "reduced to gold", but the fare row is marked silver money.
- Antioquia Nus and Porce sections are separate rows, as the company counted them.

## Figures that do not add up (kept as printed, explained in the summaries)
- Net result differs from income minus costs: Antioquia 1913, Nus 1919 (total income misprinted), Caldas 1919, Cartagena 1918, La Dorada 1916, Girardot 1911, Pacífico 1919, Sabana 1920, Sur 1920 (cost looks misprinted), Santa Marta 1916 (loss printed without a minus sign). Differences of 1 to 4 also occur in some rows.
- Income parts do not match the total: Nus 1914, 1915, 1916 and 1918, Porce 1915, Cartagena 1915 and 1917, La Dorada 1914, 1916 and 1917, Santa Marta 1916 and 1917, Sur 1910, 1917 and 1918.
- The Southern and Tolima railways print the same passenger number for 1917 (172,389). Both are kept.

## Left out
- Girardot: a column between 1916 and 1918 has no year printed over it.
- La Dorada third-class fare, printed 0,050, three times the first-class fare: looks like a misprint.
- Barranquilla 1915: traffic only, no money.

## Sources not used
- biblioteca.dane.gov.co: the browser could not connect in three page loads (both files and the home page, December 27, 2026). This is a connection failure, not a refusal. The office's terms allow use of its information if it is named as the source.
- repositorio.cepal.org: its terms say that reproducing content needs permission. The study of the Nordeste and Norte railways was not opened.
- repositorio.banrep.gov.co: skipped, as in batch 324. A machine text of the same book taken from HathiTrust was not opened.
- One slip: the archive.org search address was asked for twice through the page fetcher. Earlier batches had been told not to use it; that was seen only afterwards. It led to a 1918 United States government report on Colombia, whose pages were read, but no row uses it. It is in the leads file.

## After the check
- 97 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
