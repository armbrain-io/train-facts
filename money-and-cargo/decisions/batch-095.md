# Batch 095 - railway pay since 1970

## Choices
- Most rows come from six kinds of source: a US Bureau of Labor Statistics bulletin (shop crafts, 1970-77), its May 2018 rail industry table, Statistics Canada's Rail in Canada for 1998 and 2008, the Hungarian statistics office's occupation tables for 2004 and 2005, and Hansard answers for Britain.
- US shop rates: three dates only (1 January 1970, 1 January 1975, 1 July 1977) and six jobs, to avoid padding. The bulletin prints $7.07 for blacksmiths on 30 June 1977 where every matching craft has $7.04; that date was not used.
- US 2018: the mean hourly wage is the amount; the yearly figure and the middle wage are in the summary. Table note 2 says yearly pay is the hourly mean times 2,080 hours.
- Canada 1998 figures come from the running text, which gives round hundreds of dollars.
- Canada 2008 was read in the French edition, so job names are French with English in brackets.
- Hungary: figures are for an occupation across the whole economy, from a May survey, and are not limited to one railway. Conductors include sleeping-car conductors.
- Britain 1993: the July 1994 answer prints the same percentiles without a money sign; the October 1994 answer heads them "Average gross weekly pay (£)", so that one is cited. Hansard pages from 1981 and 1994 name no country in the tables; they cite the New Earnings Survey, and the October 1989 answer says those surveys were made in Great Britain and Northern Ireland, so the country fact cites that answer.
- Comparison pay for non-railway jobs is in the costs file, kind "everyday price", and each row says it is not railway pay.
- South Africa 1988: one figure from a labour journal article, not a pay table. It covers most of the strikers, not a named job.

## Totals checked
- Canada 2008: the seven job groups add to 31,347 employees, as printed. Pay adds to 2,341,831 thousand dollars against 2,341,832 printed, a difference of 1. Pay divided by employees gives each average used within one dollar.
- US 2018: hourly mean times 2,080 matches each yearly figure within about 20 dollars.

## Sources skipped
- bankier.pl (Polish rail pay, 2012): showed a security check in the browser; left alone.
- paperspast.natlib.govt.nz: bot-protection page; left alone.
- webarchive.library.unt.edu (1999 US rail pay table): access was refused; not opened by any other route.
- indianrailways.gov.in, eparlib.sansad.in and fipeco.fr: connection timed out in the browser, so figures could not be read from the page. The page reader's figures were not used.
- questions.assemblee-nationale.fr (2006 answer on driver pay): came only as a file download, not readable here.
- rsdebate.nic.in: sends every request to a general page.
- publications.gc.ca (Canadian books for 1970-1994): the page reader gets only an "archived" notice, so a checker could not reopen the figures.

## Gaps
- No rows for Germany, Japan, India, Brazil, Poland or France: the pages found either had no railway figures or could not be read. German civil service pay books were opened but name no railway jobs.

## After the check
- 78 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
