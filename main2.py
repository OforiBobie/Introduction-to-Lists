#given list of string
string=['abc','xyz','aba','1221','aa','a']
#Inialize counter
count=0
#iterate through the list
for s in string:
    if len(s) >= 2 and s[0]==s[-1]:
        count+=1
#Display the result
print("Number of matching string",count)