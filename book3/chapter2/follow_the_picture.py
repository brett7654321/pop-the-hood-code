from vision import build_eyes

model = build_eyes(shape=(32, 32, 1), choices=4)
for layer in model.layers:
    print(f"{layer.__class__.__name__:13}"
          f"{str(layer.output.shape[1:]):14}"
          f"{layer.count_params():7,} dials")
