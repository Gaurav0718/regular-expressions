import re

string = "abbc"
pattern = "ab+c"
# character preceding + should be found at least once

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
