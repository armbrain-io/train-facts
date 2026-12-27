# Batch 332 decisions

- Area: railway pay by job in Denmark, the Netherlands and Spain, all from one open scan, the US government report "Labor in Europe", volume II (consuls' reports of 1884, archive.org item laborineurope00unkngoog). None of these pages was used by batches 299, 300, 311, 319 or 325.
- Money: every table prints US dollars. Averages are recorded (or the one rate printed); the summary gives the lowest and highest. No averages were worked out here.
- Year: 1884 from the date line that closes each consul's report (Copenhagen 4 August, Rotterdam 3 June, Cadiz 4 June, Madrid 9 September, Malaga 27 May). The tables print no date.
- Country: the pages say Holland; the country field uses Netherlands.
- Western Andalusia: the consul turned yearly or daily pay into weekly pay; each summary says which.
- Railway names: only the Rio Tinto Company and the Southern Railroad Company (Madrid yearly table) are named. The Madrid daily table names none, so the field is empty; page 1437 shows its jobs under Madrid.
- Cross-check: Western Andalusia, Madrid and Malaga averages were compared with the all-Spain statement on pages 1437 and 1438 (images n558 and n559), which repeats most of them per month (weekly pay times 4; Madrid daily pay times 28, or times 30 for subchiefs of stations and station watchmen). Two do not fit and the district table was kept: Western Andalusia clerks 3.71 a week against 13.84 a month, and Malaga chiefs of trains 27.50 on pages 1418 and 1438 against conductors 25.00 on page 1437. Rio Tinto and the Madrid yearly table are not repeated there. The Santander, Denia and Barcelona columns were not used.
- Left out, Denmark: chiefs of departments and chief conductor (unclear digits), civil engineers (average above the highest), assistants of the engine department and chief superintendent of the general department (not needed).
- Left out, Madrid: firemen (0.67 a day here, 21.56 a month on page 1437, which does not fit), other classes of workmen (0.31, same problem), chiefs of stations, workmen at depots.
- Left out, Malaga: averages with blotted digits, secretary (66.66 on page 1418, 46.66 on page 1437), carpenters.
- Left out, Rotterdam: assistants to laborers.
- Madrid rows that print cents only are marked, because the dollar sign stands on the first row.
- No totals are printed, so none were checked.
- Gaps: Barcelona, Santander, Denia, Italy, Portugal, Turkey, England and the rest of the Austrian page went to leads.
- Sites: only archive.org page images were opened; nothing refused the browser.
- Check: all 92 rows were compared again with the scan; changes are in batch-332-check.csv.

## After the check
- 92 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
