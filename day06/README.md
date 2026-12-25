# ARGUS Day 6 - 2026-12-25

Three multi-agent proofs, 7 named agents each, 10 thinking skills, 3-industry fusion, real public datasets. Simulated deployments only.

## P1 - CHARTERJET
- Industries: Aerospace, Oil, Surveillance / Flight Tracking. Fusion: shared data (one Kuwait flight feed).
- Dataset: Jonty/airline-route-data airline_routes.json, KWI entry, 98 destinations, 173 carrier entries.
- Result: 56 single-carrier legs (57.1 percent), 33 long-haul legs, 2 crew rest flags, longest flight 800 min, 253,885 km.
- Pricing: KWD 2,200 audit plus KWD 180 per aircraft per month.

## P2 - REFITSLOT
- Industries: Yacht / Car-Yacht Dealing, Resorts, Civil Architecture / Engineering. Fusion: shared buyer (one Mediterranean refit desk).
- Dataset: NGA World Port Index Pub 150, 3,807 ports, 242 in four countries, 163 refit-capable.
- Result: 75 yards with dry dock, 31 with 100-ton lifts, 48 with electrical repair, 88 at risk.
- Pricing: EUR 3,000 audit plus EUR 250 per yard per month.

## P3 - WATCHAUDIT
- Industries: Manufacturing, Fashion, E-Commerce. Fusion: shared record (one watch listing feed).
- Dataset: philmorefkoung/Webscrapped-Watch-Dataset vacheron.csv, 3,932 listings, MIT licence.
- Result: 2,812 with ref, 2,426 with year, 1,363 with movement, 1,306 with case, 626 complete (15.9 percent), median USD 19,500.
- Pricing: EUR 4,000 audit plus EUR 12 per watch audited.

## Run

```
bash fetch_data_d06.sh
python3 test_d06.py -v
```

Real result: Ran 3 tests, OK.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work. No live hosted link. All buyers are archetypes and every deployment is simulated.