list1=[1,2,3,4,5,6,7,8,9,10]
even=[]
for i in list1:
    if i%2==0:
        even.append(i)
print(even)
set1={1,2,3,4}
set2={i for i in set1 if i%2==0}
print(set2)