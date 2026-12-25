# Batch 154 - Canada, 1980 to 2026

Sources used (all opened in the browser on December 25, 2026): Statistics Canada, Rail in Canada 2009; VIA Rail Canada annual report 2003; Canada Gazette Part II, March 13, 2013 (interswitching rates); Statistics Canada service bulletin 50-002, Vol. 1 No. 3, October 1985.

## Choices
- Money is written as printed: "dollars (as printed)", "$ (as printed)" or "cents (as printed)". No conversions.
- Interswitching rates are charges set by regulation for handing a car to a competing railway, not charges for a whole trip. The 2004 set is dated by the Gazette's own words (effective November 5, 2004). The 2013 set was registered February 28, 2013 and came into force 30 days later. rate_kind is "published" because they are a legal schedule.
- VIA yield is an average for all passengers, not a ticket price, and is unaudited.
- VIA cash operating expenses leave out amortization, reorganization charges, pensions and employee future benefits, so no net result is entered for 1999 to 2003.
- Net result for 2009 is net income after taxes and other items, not running profit.
- Statistics Canada changed how it counts revenue and costs in 2009; the summary of the 2009 total row carries the warning.
- Track operated (2006 to 2008) is not route length, so route length is left empty for those years; 2009 uses first main track.
- 2005 revenue, fuel, wheat and coal were already held by batch 051 and 2008 pay by batch 095, so they were not repeated.
- The report's average fuel prices per litre (89.6 cents in 2009, 125.1 cents in 2008) were not used: its footnote points to a public price survey, and they do not match the railways' own fuel cost divided by litres.
- VIA's working foremen (3 people) were left out.

## Sums checked
- Revenue and expense parts for 2006 to 2009 add up to the printed totals, except 2006 revenue, where the parts are 1 thousand dollars below the total.
- Hourly and yearly pay were divided out from total pay, hours and staff; all agree to the last printed digit or within 1 dollar.
- The 35 cargoes of 1983 add up exactly to 192,695,803 tonnes; the ten cargoes of 2008 and 2009 add up exactly.

## Sites skipped
- otc-cta.gc.ca (grain revenue entitlement table and current interswitching rates): the browser timed out twice. The page fetcher read it, but fetcher answers are not a source for numbers.
- negotech.service.canada.ca (collective agreements): the browser got error 504 once; not used.
- tdih-cdit.tc.canada.ca (Transport Canada tables) and laws-lois.justice.gc.ca: browser check page. Left untouched, nothing used from them.
- publications.gc.ca shows an "archived" notice first; its own "Continue to publication" button opens the PDF. The page fetcher sees only that notice. The page number in our links is kept in the address but the notice comes first.

## Gaps
- Nothing after 2013. No ticket prices, no collective-agreement pay, no grain revenue rows, and only cargo for the 1980s. One French search was run at the end; it found the yearly Rail in Canada books for 1987 to 1994 and a 1980 cargo volume, listed in the leads file and not opened.

## Independent check (December 25, 2026)
- All 92 records were compared with the reopened sources. No number was wrong and none was removed. Fourteen records and one game note were changed (footnotes, wording, unit quotes); see batch-154-check.csv.
- The 14,000 kilometres for VIA in 2003 is printed as track its trains run on, so the value now says "of track".

## After the check
- 92 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
