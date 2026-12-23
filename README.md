# PhonePe Pulse geographic dashboard

This project uses the six preprocessed CSVs linked in the internship brief. The interactive dashboard provides a state map, 16 selectable measures, quarterly trends, top states, KPI cards, and quarter-over-quarter and year-over-year growth. Data spans **2018 Q1 to 2022 Q4** and is historical; refreshing the browser does not fetch new PhonePe data.

## Run

Open `index.html` directly, or publish the repository with GitHub Pages using **Deploy from a branch → main → / (root)**. The generated `dashboard_data.js` and `india_states.js` files let the page work from a local `file://` URL and from GitHub Pages. An internet connection is needed for Plotly's chart library. To refresh the supplied data after changing the CSVs, run `python build_data.py` and commit the regenerated JavaScript files.

## Data and calculations

`aggregated_transaction.csv` is the source for transaction volume and value by payment type. `map_user.csv` is summed across districts to calculate registered users for each state and quarter. The device-brand file ends at 2022 Q1, so it cannot support later user KPIs. The other four CSVs are retained as source data for district or top 10 extensions, but are not added to state totals because that would double count. Average ticket = transaction value / transaction count. Per user ratios divide by registered users. Growth compares the same measure for the preceding quarter or corresponding quarter a year earlier. Missing or zero denominators display N/A.

The map boundary file is from [India GeoJSON Assets](https://github.com/Hari31416/india-geojson-assets). Boundaries are a third party visualization aid; the dashboard's figures come from the supplied PhonePe files. The source folder is [here](https://drive.google.com/drive/folders/1Qr3rIQhl3JJlx4Ea-8ag6GNbkPziKNtb). PhonePe's [Pulse repository](https://github.com/PhonePe/pulse) explains the underlying data.

## Interpretation notes

Registered users are measured as a quarterly stock, so do not sum them across quarters. The provided CSVs end in 2022; no claim about present day activity or business performance follows from this dashboard. The map boundary source has 37 features and separates Daman & Diu from Dadra & Nagar Haveli, while the data combines them; both areas receive the combined value on the map.

## Platform note

The brief specifically requests Power BI or Tableau. This deliverable is a self-contained browser dashboard because a native `.pbix` or Tableau workbook cannot be faithfully authored and validated from this environment. The prepared `dashboard_data.json` and original CSVs remain available for import into either platform.
