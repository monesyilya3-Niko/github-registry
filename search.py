import sys
q = sys.argv[1] if len(sys.argv) > 1 else ""
for line in open("README.md", encoding="utf-8"):
    if q.lower() in line.lower() and line.strip():
        print(line.rstrip())
