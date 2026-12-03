import json, sys

d = json.load(open(sys.argv[1]))
print("sections:", len(d["sections"]))
n = 0
words = 0
for s in d["sections"]:
    print(" ", s["name"], len(s["articles"]))
    for a in s["articles"]:
        n += 1
        w = sum(len(p.split()) for p in a["body"])
        words += w
        print("   %4d  %s" % (w, a["title"][:70]))
print("items:", n, "body words:", words, "total words:", words + len(d["intro"].split()))
