import pandas as pd

def load_listings():
    cars = pd.read_csv("listings.csv")

    # 1. Remove cars that were listed twice
    cars = cars.drop_duplicates()

    # 2. Fix mileage typed in miles instead of thousands
    typos = cars["thousand_miles"] > 1000
    cars.loc[typos, "thousand_miles"] /= 1000

    # 3. Drop cars with no mileage
    cars = cars.dropna(subset=["thousand_miles"])

    # 4. Turn text into numbers
    cars["price"] = (
        cars["price"]
        .str.replace("$", "")
        .str.replace(",", "")
        .astype(float)
    )
    cars["accident"] = (cars["accident"] == "yes").astype(int)
    return cars.reset_index(drop=True)

if __name__ == "__main__":
    cars = load_listings()
    print("Clean cars:     ", len(cars))
    print("Highest mileage:", cars["thousand_miles"].max())
    print("Average price:  ", round(cars["price"].mean()))
