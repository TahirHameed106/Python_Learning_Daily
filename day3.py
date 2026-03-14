
# Problem:
# Write a Python function that takes a list of numbers and returns the sum of all even numbers in the list.

a=[1, 2, 3, 4, 5, 6]
def sumofeven():
    count = 0  
    for i in a:
        if(i%2==0):
         count+=i
    print(f"{count}") 
sumofeven()        

# Problem:
# Write a Python function that takes a list of integers and returns a new list where:
# Duplicate elements are removed
# The original order of elements is preserved
# [3, 5, 3, 7, 2, 5, 9, 7]
 
ba=[3, 5, 3, 7, 2, 5, 9, 7]
def problem2():
    c=[]
    for i in ba:
        if(i not in c):
          c.append(i)  
    print(c)
problem2() 