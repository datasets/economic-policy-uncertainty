The global index of economic policy uncertainty hit 621 in April 2025, about six times its average before 2016 and the highest since it began in 1997. Before 2025 the highest was 411, in May 2020. This dataset has the monthly index for the world and 20 countries, with the United States, Canada and Ireland going back to 1985. It counts newspaper articles that mention the economy, policy and uncertainty together.

## What stands out

- **April 2025 was the record month in six countries at once**: the United States, Germany, France, Brazil, Australia and Ireland. Canada peaked a month earlier, in March. The US announced sweeping new tariffs on 2 April.
- **The world index has halved since**, to 308 in November 2026. That is still about three times its average before 2016. In March 2026 it was back up to 447.
- **The UK's record is July 2016**, the month after the Brexit vote, at 1,142. April 2025 reached 804.
- **Records are not all recent.** Japan's is December 1997, Mexico's March 2003 and Greece's November 2011. India's is February 2026.

## Data

- `data/countries.csv`: one row per country and month, with the index and whether it was estimated.
- `data/global.csv`: the world index since 1997, in two versions. One weights countries by GDP at current prices (used here), the other by GDP adjusted for purchasing power (PPP), which also peaked in April 2025, at 576.
- `data/country-records.csv`: each country's record month, average and latest index.
- `data/china-scmp.csv`: a second index for China, from the South China Morning Post. It stops in January 2026.

## Caveats

- **Never compare levels between countries.** Each index is scaled to its own past, so Germany at 899 and Japan at 107 says nothing about which is more uncertain.
- **It measures talk in newspapers**, not uncertainty itself.
- **Some months are estimates**, marked `estimated`. Counts stop in July 2024 for Chile, December 2025 for Ireland, January 2026 for Pakistan, July 2026 for South Korea and September 2026 for Russia. Record months leave estimates out.
- **Another choice of newspapers can move the record.** China's is November 2020 in the mainland papers used here but April 2025 in the South China Morning Post. Spain's is May 2020 here but April 2025 in the source's older European file.
- **Singapore has no newspaper count.** Its index is a trade-weighted average of 17 other countries.
- **The world index always covers the same 18 countries**, about three quarters of world output, with gaps filled by estimates. Sweden is in it but not in the country file.
- **The latest two months are often revised.**

## Source and licence

Scott Baker, Nick Bloom and Steven Davis, [Economic Policy Uncertainty](https://www.policyuncertainty.com/all_country_data.html), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The global index is Davis (2016).

Other teams made some series, so credit them too: Chile (Cerda, Silva and Valente), China (Davis, Liu and Sheng for the mainland papers; Baker, Bloom, Davis and Wang for the South China Morning Post), Greece (Hardouvelis et al.), Ireland (Rice, 2023; the source file still names Zalla, but the figures are [Rice's](https://www.policyuncertainty.com/ireland_rice.html)), Japan (Arbatli, Davis, Ito and Miake), Pakistan (Choudhary, Pasha and Waheed) and Spain (Ghirelli, Pérez and Urtasun).

## Upkeep

Updated monthly. A job checks the source twice a month. Figures here are from the file of 10 December 2026.
