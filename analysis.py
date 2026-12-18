from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("restaurant_data.csv")
rated = df[df["Aggregate rating"] > 0]
Path("charts").mkdir(exist_ok=True)
print(f"{len(df):,} listings across {df.City.nunique()} cities")

def chart(series, title, filename):
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(series.index.astype(str), series, color="#087f79")
    ax.bar_label(bars, padding=5)
    ax.invert_yaxis()
    ax.set_xlim(0, series.max()*1.18)
    ax.set_title(title, loc="left", weight="bold", pad=14)
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig("charts/"+filename+".png", dpi=140)
    plt.show()
    plt.close(fig)

known = df.Cuisines.dropna()
labels = known.str.split(",").explode().str.strip().reset_index().drop_duplicates()
counts = labels.Cuisines.value_counts()
print(pd.DataFrame({"Listings": counts, "Share (%)": counts/len(known)*100}).head(3).round(2))
chart(counts.head(8), "Most listed cuisines", "cuisines")

city = df.City.value_counts().to_frame("Listings")
city["Rated"] = rated.City.value_counts()
city["Mean rating"] = rated.groupby("City")["Aggregate rating"].mean()
print(city.head(10).round(2))
print(city.nlargest(5, "Mean rating").round(2))
chart(city.Listings.head(6), "Cities with the most listings", "cities")

prices = df["Price range"].value_counts().sort_index()
print(pd.DataFrame({"Listings": prices, "Share (%)": prices/len(df)*100}).round(2))
chart(prices, "Listings by price category", "prices")

delivery = "Has Online delivery"
summary = df[delivery].value_counts().to_frame("Listings")
summary["Share (%)"] = summary.Listings / len(df) * 100
summary["Rated"] = rated[delivery].value_counts()
summary["Mean rating"] = rated.groupby(delivery)["Aggregate rating"].mean()
print(summary.round(2))

print("Unrated listings:", len(df)-len(rated))
print("Average votes per listing:", round(df.Votes.mean(), 2))
bands = pd.cut(rated["Aggregate rating"], [0,1,2,3,4,5])
print(bands.value_counts().sort_index())

def combination(text):
    return ", ".join(sorted(set(part.strip() for part in text.split(","))))

combos = df.dropna(subset=["Cuisines"]).copy()
combos["Pair or group"] = combos.Cuisines.map(combination)
combos = combos[combos["Pair or group"].str.contains(",")]
combos["Score"] = combos["Aggregate rating"].replace(0, float("nan"))
table = combos.groupby("Pair or group").Score.agg(["size","count","mean"])
print(table.nlargest(10,"size").round(2))
print(table[table["count"] >= 10].nlargest(5,"mean").round(2))

geo = df.dropna(subset=["Longitude","Latitude"])
geo = geo[(geo.Longitude != 0) | (geo.Latitude != 0)]
fig, ax = plt.subplots(figsize=(9,4))
ax.scatter(geo.Longitude, geo.Latitude, s=8, alpha=.35, color="#087f79")
ax.set(xlabel="Longitude", ylabel="Latitude", title="Restaurant locations in the dataset")
fig.tight_layout()
fig.savefig("charts/locations.png", dpi=140)
plt.show()
plt.close(fig)

name = "Restaurant Name"
chains = df.groupby(name).agg(Outlets=("City","size"), Average_votes=("Votes","mean"))
chains["Average_rating"] = rated.groupby(name)["Aggregate rating"].mean()
chains = chains[chains.Outlets > 1]
print(chains.nlargest(10,"Outlets").round(2))