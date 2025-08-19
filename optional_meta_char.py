import re

string = "python-file"
pattern = "python?file"


if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
