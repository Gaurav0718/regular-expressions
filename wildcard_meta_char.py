import re

string = "a+bc"
pattern = "a.b"
#Wildcard Meta char : It states that the . symbol can take place of any other symbol.
#Example "a.b" means that we can place any character between a and b.
#Matching strings: acb, acbb
#Non-Matching Strings: ab, acab

if re.match(pattern, string):   # pattern first, string second
    print("matched")
else:
    print("not matched")
