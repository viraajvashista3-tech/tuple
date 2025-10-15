import random
weather = (random.randint(0,1),random.randint(0,1),random.randint(0,1),random.randint(0,1),random.randint(0,1),random.randint(0,1),random.randint(0,1),random.randint(0,1))
rain = 0
sun = 0
for x in range(0, 8):
    if weather[x] == 1:
        rain = rain+1
    else:
        sun = sun+1
if sun > rain:
    print("The weather is going to be sunny (prob)")
elif sun < rain:
    print("Its gonna be rainy ): (maybe)")
else:
    print("WOW. its a 50% chance its gonna rain")