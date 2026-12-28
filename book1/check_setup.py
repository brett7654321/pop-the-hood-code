import sys

print("Python     ", sys.version.split()[0])
missing = []
for name in ["pandas", "sklearn", "matplotlib"]:
    try:
        library = __import__(name)
        print(f"{name:11} {library.__version__}")
    except ImportError:
        print(f"{name:11} MISSING")
        missing.append(name)

print("Fix the missing ones" if missing else "Ready to race!")
