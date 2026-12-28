from detector import find_things
from street import get_photo

SIGNS = {"STOP": "76d7d9a132c3c1d6",
         "STOP, in Arabic": "1af769a9e200a9e3",
         "WHOA": "acb0ad30dff621ff",
         "YIELD": "25301a30e7c9b7d8",
         "WRONG WAY": "cdbfba37f38e4c71"}

for says, name in SIGNS.items():
    things = find_things(get_photo(name), cutoff=0.3)
    sure = [s for kind, s, _ in things if kind == "stop sign"]
    answer = f"stop sign, {max(sure):.0%}" if sure else "nothing"
    print(f"{says:16} -> {answer}")
