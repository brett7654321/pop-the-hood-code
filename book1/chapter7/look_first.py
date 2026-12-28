import pandas as pd

listings = pd.read_csv("listings.csv")
print(listings.head(3).T.to_string(header=False))
print()
print("Rows:           ", len(listings))
print("Repeated rows:  ", listings.duplicated().sum())
print("Blank mileage:  ",
      listings["thousand_miles"].isna().sum())
print("Highest mileage:", listings["thousand_miles"].max())
print(f"Lemons:          {listings['lemon'].mean():.0%}")
