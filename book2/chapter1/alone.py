from sklearn.preprocessing import StandardScaler

from find_twin import scaler, wanted

wrong = StandardScaler().fit_transform(wanted)
right = scaler.transform(wanted)
print("Scaled by itself:   ", wrong[0].round(2))
print("Scaled with the lot:", right[0].round(2))
