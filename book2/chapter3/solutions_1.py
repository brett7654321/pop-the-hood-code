import statistics

times = [12.1, 12.3, 12.2, 12.0, 12.4, 12.2]
average = statistics.mean(times)
spread = statistics.pstdev(times)
print(f"Average {average:.2f}, spread {spread:.2f}")
for run in [12.5, 13.4, 9.8]:
    gap = abs(run - average) / spread
    print(f"{run} seconds: {gap:.1f} spreads,",
          "odd" if gap > 3 else "normal")
