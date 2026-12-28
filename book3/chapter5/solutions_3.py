from detector import find_things
from street import get_photo

STREETS = ["6a23839d173029a4", "3b17ab5107bef9bb",
           "e9a622da36f44229", "308467964f386972"]
SIGNS = ["acb0ad30dff621ff", "25301a30e7c9b7d8",
         "cdbfba37f38e4c71"]           # not one real stop sign

print("cutoff  things on 4 streets  false stop signs")
for cutoff in [0.1, 0.3, 0.5, 0.7, 0.9]:
    found = sum(len(find_things(get_photo(s), cutoff))
                for s in STREETS)
    wrong = sum(any(name == "stop sign" for name, _, _ in
                    find_things(get_photo(s), cutoff))
                for s in SIGNS)
    print(f"{cutoff:6} {found:20} {wrong:17}")
