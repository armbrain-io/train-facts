# Batch 636 decisions: United States railroad cargo and passengers in the 1880 census

## Source

- Tenth Census (1880), volume 4, Report on the Agencies of Transportation, on the Census Bureau's own site (www2.census.gov, files 1880v4-06.pdf and 1880v4-02.pdf), a United States government publication.
- Printed pages read on the scan: 1 (dates only), 226, 227 (summary table) and 246 (summary table). All figures come from pages 227 and 246.

## Choices

- Batch 635 already has earnings, costs, pay, average freight rates and the ton-mile total for the same year and the same six groups of states. Nothing from it is repeated here.
- Table V gives tons by 12 kinds of cargo and a total, for the country and six groups: 91 rows. Table IV gives passengers: 7 rows.
- Passenger counts are entered as shipments, because an accounts row for the same group and year already exists in batch 635.
- The railroad column holds the census's own group names or "Total United States".
- Money is not involved, so revenue and currency are empty. From and to places are empty because the tables name none.
- The year is entered as 1880. Page 1 says the tables cover the fiscal year ending nearest to June 1, 1880, so each railroad's year may end on a different date.
- The pages read do not say which ton is meant, and no metric conversion is given.
- Page 226 prints "Indian territory" and page 246 "Indian Territory"; the railroad column uses the second form.

## Totals checked

- All 12 cargo columns and the total column add up exactly across the six groups.
- Each group's 12 cargoes add up to its printed total, except the country and Group VI, which are 66,717 tons short. Footnote a on page 246 gives exactly that figure as tons not specified by class.
- Season, local, through and total passengers all add up exactly, both across the groups and along each row.
- Local and through freight tons on page 227 add up across the groups. They fall 220,127 tons short of the total for the country and for Group VI. Footnote c says the country total includes tons not given as local or through; the mark is not printed beside Group VI. These splits were not entered as rows.

## Gaps

- No new train costs or pay: batch 635 covers the summary figures. Tables VI and VII and the tables by single railroad were not read. See leads-635.csv and leads-636.csv.
- No site refused access.

## After the check
- 98 records kept, none removed, none changed. `tools/build.py` must not be rerun for this batch from the old data file.
