# Restaurant Data Analysis
**Suseendar Hari Krishnan · Cognifyz Technologies · Data Analysis Internship**

How do cuisine choices, pricing and delivery availability vary across 9,551 restaurant listings in 141 cities? This revised Python analysis combines eight internship tasks from Levels 1 and 2.

![Most listed cuisines](charts/cuisines.png)

## Findings
- New Delhi accounts for 5,473 listings (57.3%). Overall patterns therefore reflect a strong geographic imbalance.
- North Indian leads with 3,960 listings, followed by Chinese (2,733) and Fast Food (1,986). Each listing can contribute to several cuisines.
- 2,451 listings (25.7%) offer online delivery. The comparison of ratings by delivery status is descriptive.
- Price category 1 contains 4,444 listings (46.5%), the largest group.

[City counts](charts/cities.png) · [Price categories](charts/prices.png) · [Location plot](charts/locations.png)

## Explore the work
Open [the notebook](analysis.ipynb) for the eight tasks or run [the equivalent script](analysis.py). Level 1 covers cuisines, cities, prices and delivery. Level 2 covers rating bands, cuisine combinations, location and repeated restaurant names.

## Run locally
Use Python 3.11 or 3.12. Place an authorized copy of the Cognifyz dataset beside the script as restaurant_data.csv. The raw dataset is excluded from this repository. All eight original tasks used identical copies.

Required columns are Restaurant Name, City, Cuisines, Price range, Has Online delivery, Aggregate rating, Votes, Latitude and Longitude.

```bash
python -m pip install -r requirements.txt
python analysis.py
```

Alternatively run `jupyter lab` and execute the notebook in order. The script prints tables and saves four charts.

## Interpretation
Zero ratings are treated as unrated. Cuisine shares use listings with known cuisines. Combinations ignore ordering and exclude single cuisines. The highest-rated combinations require ten rated listings. Repeated names approximate chains and may include unrelated businesses. Average rating uses rated outlets, while average votes includes all outlets. The location plot excludes missing coordinates and (0, 0).
