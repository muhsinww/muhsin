str="hello world"
vowels="aeiouAEIOU"
result=""
for i in str:
    if i not in vowels:
        result=result+i
print(result)