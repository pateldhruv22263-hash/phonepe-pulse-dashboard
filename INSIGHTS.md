# Findings from the supplied PhonePe Pulse data

The dataset ends in **2022 Q4**. All figures below refer to that quarter unless stated otherwise.

- India recorded **12.03 billion transactions** worth **₹18.91 trillion**. Transaction count rose **14.1% quarter over quarter** and **81.6% year over year**. Value rose **13.9% quarter over quarter** and **62.8% year over year**.
- The district user file totals **433.95 million registered users** for 2022 Q4, up **4.7% from 2022 Q3** and **23.6% from 2021 Q4**. Registered users are a point-in-time stock, so these figures must not be added over time.
- **Telangana** led state transaction value at **₹2.98 trillion**, followed by **Maharashtra** at **₹2.21 trillion** and **Karnataka** at **₹1.90 trillion**. The geographic concentration is visible in the map and ranking.
- **Peer-to-peer payments** accounted for about **77.1%** of transaction value, and **merchant payments** for about **19.4%**. These are transaction categories in the supplied data, not measures of profit or market share.

## Method

The results sum `aggregated_transaction.csv` over states and payment types. User totals sum `map_user.csv` over districts within each state. Percentage growth uses `(current / comparison - 1) × 100`. The source files are the preprocessed CSVs in the project `data/` folder. These historical aggregates cannot establish current performance or causal explanations.
