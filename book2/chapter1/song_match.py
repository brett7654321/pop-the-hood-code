import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

from songs import songs

def most_like(title, table, count=3):
    """Return the closest songs, leaving out the song itself."""
    finder = NearestNeighbors(n_neighbors=count + 1).fit(table)
    _, rows = finder.kneighbors(table.loc[[title]])
    names = [table.index[i] for i in rows[0]]
    return [name for name in names if name != title][:count]

scaled = pd.DataFrame(
    StandardScaler().fit_transform(songs),
    index=songs.index, columns=songs.columns,
)

if __name__ == "__main__":
    for title in ["Redline", "Slow Sunday"]:
        print(f"More like {title}:")
        print("  Raw:   ", ", ".join(most_like(title, songs)))
        print("  Scaled:", ", ".join(most_like(title, scaled)))
