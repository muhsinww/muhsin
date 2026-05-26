list1=[1,2,3,4,5,6,7,8,9,10]
even=[]
for i in list1:
    if i%2==0:
        even.append(i)
print(even)
students={"name":"abc","mark":15}
stud_details={i.upper():j for i,j in students.items()}
print(stud_details)