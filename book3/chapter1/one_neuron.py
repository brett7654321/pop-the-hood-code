# Should we go to the track today? Each clue runs from 0 to 1.
warm, windy, rainy = 0.9, 0.4, 0.1

# The dials: how much this neuron cares about each clue
score = warm * 2.0 + windy * -1.0 + rainy * -4.0

# The head start: how keen it is before it sees any clues
score += -0.5

print(f"Score: {score:.1f}")
print("Signal sent on:", round(max(0, score), 1))
