# Batch 679 - Ireland, 1997 to 2013: rail passengers, goods by kind and tonne-kilometres

Checked 2 January 2027.

- Licence: Creative Commons Attribution 4.0. The Central Statistics Office's copyright policy (https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/) says "Statistical information on this website is accessible free of charge and licensed under" that licence. It was read through a page reader, not on a page image. Name the Central Statistics Office as the source.
- Licence conflict found by the checker: the front pages of both yearbooks (2003: https://www.cso.ie/en/media/csoie/releasespublications/documents/statisticalyearbook/2003/flyleafcopyright.pdf; 2006: front matter of the complete edition) print "Reproduction is authorised, except for commercial purposes, provided the source is acknowledged." The current site policy, headed "CSO Publications: Rights and Permissions", puts statistical information on the website under Creative Commons Attribution 4.0 and does not mention the older notices. The 78 rows for 1997 to 2005 rest on the yearbooks; they are kept but need a decision before commercial use. The 38 rows for 2007 to 2013 rest on Transport Omnibus 2013, whose page shows no such notice (only their country quote comes from the 2003 yearbook).
- Sources: Statistical Yearbook of Ireland 2003 (PDF pages 7, 10, 22, 23), Statistical Yearbook of Ireland 2006 (PDF pages 25, 26) and Transport Omnibus 2013 (Tables 8.13 and 8.14). All figures were read on the page image.
- No earlier batch cites cso.ie. Batch 439 already has 2005 tonnes and passengers from Eurostat (1,820 and 37,655 thousand, the same as here), so no 2005 accounts row was added; 2005 goods by kind and the full tonne-kilometre figure are new.

Totals:
- Goods by kind add up to the printed total in every year, 1997 to 2005 and 2007 to 2013, and match the tonnes in the traffic tables.
- Passengers by service add up to the printed total in every year that prints the parts. The parts for 2005 are printed "n/a".
- The 2003 and 2006 yearbooks agree for 1998 to 2002.

Choices:
- Railway name: each table gives Iarnród Éireann as its source. The 2003 yearbook (PDF page 7) says the railway tables "refer to services by Iarnród Éireann which is the only concern operating a rail service in this country".
- The tables do not print "Ireland". The country quote comes from Table 14.3 in the 2003 yearbook.
- Kinds of goods printed as 0 were not made into rows: fertiliser in 2004 and 2005; ale, beet, fertiliser and petrol in 2007 to 2013; cement in 2010 to 2013.
- Kildare, Navan and Wicklow passengers moved from mainline to Dublin suburban in 2013, by the table's own footnotes. The 2013 row says so.

Gaps: 2006, everything before 1997 and after 2013, and all money: no passenger revenue, operating cost, subsidy, fares, staff or pay in the tables used. 2014 to 2019 is in leads-679.csv. No site refused access.

## After the check
- 116 records kept, none removed or changed. The 1997-2005 rows (78) are flagged in reuse-terms.csv because the yearbooks print a non-commercial reproduction notice while the current site policy is CC BY 4.0. `tools/build.py` must not be rerun for this batch from the old data file.
