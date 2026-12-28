def identify_pet(weight_lbs, height_inches):
    if weight_lbs < 15 and height_inches < 12:
        return "Cat"
    else:
        return "Dog"

print("House cat: ", identify_pet(9, 9))
print("Labrador:  ", identify_pet(65, 23))
print("Chihuahua: ", identify_pet(6, 7))
print("Maine Coon:", identify_pet(20, 14))
