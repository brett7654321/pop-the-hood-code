from driver import best_move, practice
from track import TURN

table = practice()
states = {seen for seen, _ in table}
print("Situations seen:", len(states), "of 64 possible")
print("\nLeft Ahead Right   left  straight  right   Choice")
for seen in [(3, 3, 3), (1, 1, 3), (3, 1, 1), (0, 3, 2),
             (2, 3, 0), (1, 3, 1)]:
    scores = [round(table.get((seen, m), 0)) for m in TURN]
    print("{:4} {:5} {:5}".format(*seen),
          "{:6.0f} {:9.0f} {:6.0f}".format(*scores),
          "  " + best_move(table, seen))
