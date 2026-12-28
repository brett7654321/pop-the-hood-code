import statistics

# Oil pressure on a healthy engine, in psi
healthy = [41, 43, 42, 40, 44, 42, 41, 43, 42, 42]
average = statistics.mean(healthy)
spread = statistics.pstdev(healthy)
print(f"Average {average:.1f}, spread {spread:.1f}")

for reading in [43, 45, 28]:
    gap = abs(reading - average) / spread
    verdict = "ALARM" if gap > 3 else "ok"
    print(f"{reading} psi is {gap:4.1f} spreads away: {verdict}")
