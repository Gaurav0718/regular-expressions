import re

#Python python

string = "yython"
pattern = r"^[a-zA-Z]ython"
# matches all the strings that starts with pattern

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
