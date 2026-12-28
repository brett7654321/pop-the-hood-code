import matplotlib.pyplot as plt

from first_ai import df

for species, marker in [("Cat", "o"), ("Dog", "s")]:
    group = df[df["species"] == species]
    plt.scatter(group["weight_lbs"], group["height_inches"],
                marker=marker, label=species)

# The two troublemakers
plt.scatter([6], [7], marker="*", s=200, label="Chihuahua")
plt.scatter([20], [14], marker="^", s=120, label="Maine Coon")

plt.xlabel("Weight (pounds)")
plt.ylabel("Height (inches)")
plt.title("Cats and dogs by size")
plt.legend()
plt.savefig("pets.png", dpi=200)
plt.show()
