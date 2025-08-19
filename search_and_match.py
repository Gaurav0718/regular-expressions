import re

string = "abc"
pattern = "a"

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
