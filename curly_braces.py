import re

string = "abc"
pattern = "ab{2}"
# let's say you want to repeat a particular char at least x times. A curly braces tells computer to repeat the preceding character
# as many number of times as the value inside the bracket.
#Pattern = "ab{2}"
#Matching strings: abb, abbb, abbbb
#Non-Matching Strings: ab

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
