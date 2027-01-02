# Batch 561 decisions: India 1877 and 1878

147 records: 76 shipments, 54 goods rates and 17 fares. All numbers were read on page images on January 1, 2027.

## Source

- Report to the Secretary of State for India in Council on Railways in India for the year 1878-79, printed 1879, as an open Google scan on archive.org (reportonindianr00boargoog). Pages used: title page (scan page 8), page 34 (scan page 41) and page 37 (scan page 44).
- Rights: the details page shows NOT_IN_COPYRIGHT, with no restrictive licence and no "Original from" line.
- Opened and not recorded: page 32 (scan 39), page 33 (scan 40), page 36 (scan 43), page 38 (scan 45) and page 39 (scan 46).

## Choices

- The data had only two shipment rows for India in the 1870s and no goods rates for 1877 to 1879, so this batch went there.
- Quantities are "tons" as printed. Page 37 does not say which ton.
- Page 37 has no totals, so its columns could not be added up as a check.
- On the Bombay, Baroda and Central India line, rice is included in grain. On the East Indian, cloth is included in piece goods and coconuts in dried fruits; those cargoes are not recorded.
- Money is pies, as printed. Page 34 notes that 8 pies is about equal to 1d.
- Goods rates are the class rates "in use" during 1878. The page does not say published, paid or average, so rate_kind is empty. Special rates are quoted in the summaries.
- Batch 358 already has some 1878 fares. Those were not repeated.

## Left out

- Figures where a 3 and an 8 could not be told apart, or where two views seemed to differ. Examples: Great Indian Peninsula cotton 1877, East Indian sugar 1877, Madras coffee 1878, Sind, Punjab and Delhi salt 1878, the Tirhut lowest class rate and the Nalhati highest class rate.
- Station to station rates (Holkar and Neemuch, Rajputana, Indus Valley, Sindia), because they are not per mile.
- Rows for the Rangoon and Irrawaddy Valley, Dhond and Manmad, Nizam's, Wardha Valley, Khamgaon and Amraoti railways.

## Gaps

- No railway pay, no 1860s figures and no earnings by line were added.
- The guidebooks named in the brief (Murray, Newman, Caine) were not opened.

## After the check
- 147 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
