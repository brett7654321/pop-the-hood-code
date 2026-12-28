def neuron(warm, windy, rainy):
    score = warm * 2.0 + windy * -1.0 + rainy * -4.0 - 0.5
    return round(max(0, score), 2)

print("Sunny and calm:", neuron(warm=0.9, windy=0.0, rainy=0.0))
print("Warm but rainy:", neuron(warm=0.9, windy=0.4, rainy=0.8))
print("Cool and dry:  ", neuron(warm=0.4, windy=0.1, rainy=0.0))
