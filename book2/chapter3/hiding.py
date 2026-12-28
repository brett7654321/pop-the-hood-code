import statistics

# The bad reading is mixed in with the good ones
readings = [41, 43, 42, 40, 44, 42, 41, 28]
average = statistics.mean(readings)
spread = statistics.pstdev(readings)
gap = abs(28 - average) / spread
print(f"Average {average:.1f}, spread {spread:.1f}")
print(f"28 psi is {gap:.1f} spreads away:",
      "ALARM" if gap > 3 else "ok")
