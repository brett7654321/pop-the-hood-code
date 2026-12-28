import math

# (age in years, miles on the clock)
mine = (2, 30000)
twin = (3, 34000)      # a year older, 4,000 more miles
relic = (24, 31000)    # 22 years older, 1,000 more miles

print(f"Mine to the twin:  {math.dist(mine, twin):,.1f}")
print(f"Mine to the relic: {math.dist(mine, relic):,.1f}")
