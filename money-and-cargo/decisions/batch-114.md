# Batch 114 - Russia and other former Soviet states, 1992 to 2026

## Sources used (all read on the page itself in the browser)
- World Bank: transport sector review of Kazakhstan (30 September 1996); transport sector review of Armenia, volume II (30 May 1997); consultants' report on the Armenian Railway (15 October 2006); Pap-Angren railway appraisal for Uzbekistan (22 January 2015); conference paper on transport in the CIS 7, Kazakhstan and Turkmenistan (January 2003). The Kazakhstan cover says restricted; the same scan is stamped "Public Disclosure Authorized" and the Bank publishes it, so it is used, as in batch 113.
- European Bank for Reconstruction and Development (EBRD) working paper on Russian railway reform, June 2014.
- Belarus antimonopoly ministry decree No. 82 of 3 December 2020, on the Belarusian Railway site.
- State Statistics Service of Ukraine yearbook, Transport of Ukraine 2019.

## Choices
- Belarus: only annexes 1, 2, 9, 15 and 21 are used. Annexes 11 and 13 split the price into ticket and berth and are not the full fare. The decree takes effect five days after official publication; the portal dates it 15 December 2020, so the year is 2020. Decimal commas are written as dots in the amount and kept in the quotes. The class of a long-distance fare joins two things on the page: the line type is in the table title, the car type in the column heading. The quote shows the car type. City fares apply in either direction.
- Kazakhstan: the report prints 1992 results in tenge although tenge began in November 1993; kept as printed. The 1990 and 1991 columns are outside this batch's years.
- Almaty corridor rates: the table gives no load size and no year, so both are empty. A cotton wagon to Moscow at up to US$5,000 was left out: one page calls it an upper level, the other names no country. A container from Tajikistan at US$400 or US$3,000 was left out: the page does not name the mode.
- Armenia 1995: the account row uses the column marked actual. Later columns are projections and are not used. Transport wages cover the whole sector, so the railroad is empty.
- Armenia 2000 and 2005: the checker removed every row taken from Tables B-3, B-4 and B-7, because their titles say forecast and the pages do not mark a year as actual. One row stays (ore, 2005), now taken from the report's text on PDF page 29.
- Uzbekistan: the oil tank cost was removed by the checker; it is the calculated baseline of a project target table. The taxi fare and minimum wage have no year; the taxi fare is an everyday road price, not a rail fare.
- Russia: currency is kept as "Rb billion (as printed)". The build script's list of money words knows neither "Rb" nor "dram", so the checker line for these tables is a sentence from page 37 (rouble bonds) or page 102 (Drams). The currency facts themselves quote "Rb billion" and "dram".
- Everyday prices are few: no source here lists food prices.

## Totals checked
- Kazakhstan 1993 cargo adds to 218.4. Revenue less expenses equals profit in 1992 and 1993.
- Ukraine: all five years add up exactly (350, 343, 339, 322, 313).
- Russia: revenue less operating expenses does not equal net income because the table leaves out other items. The page reader gave the 2013 net income as 9; the page prints 94.

## Sources skipped
- rosstat.gov.ru, fs.moex.com (Russian Railways annual report) and www.ukrstat.gov.ua: the page reader opens them, but the browser cannot connect, so no figure was taken.
- parlam.kz fare note (Kazakhstan, 2023): the reader holds a stored copy, but the live page is a server error. Not used.
- Russian passenger fare orders: found only on private law websites, not on an official portal. Not opened.

## Gaps
- No Russian rates, fares or wages; nothing for Georgia, Azerbaijan, the Baltic states, Moldova, Kyrgyzstan or Turkmenistan. No seasonal figures.

## After the check
- 76 records kept, 16 removed (forecast and baseline figures are not real records). `tools/build.py` must not be rerun for this batch from the old data file.
