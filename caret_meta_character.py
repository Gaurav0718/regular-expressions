import re

string = "16362802013"
pattern = "^1"
# matches all the strings that starts with pattern

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
