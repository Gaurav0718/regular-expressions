import re

string = "abc"
pattern = "ab*c"
# character preceding * should be found 0 or more time before 'c'

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
