def update(old, reward, ahead, patience=0.95, speed=0.5):
    target = reward + patience * ahead
    return old + speed * (target - old)

print("Finished:  ", update(old=20, reward=50, ahead=0))
print("Oil slick: ", update(old=4, reward=-50, ahead=0))
print("Plain step:", update(old=0, reward=-1, ahead=20))
