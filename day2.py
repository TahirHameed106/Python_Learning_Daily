# 🛠 Today's Challenge: The FYP Task Manager
# Let's combine Lists, Inputs, and Loops. Write a script that:

# Asks the user how many tasks they want to add to their project.

# Uses a for loop (with range()) to ask the user for each task name and adds it to a list.

# After the loop finishes, uses another for loop to print the final list in a nice format.

# Example of range():
# range(5) creates a sequence from 0 to 4. You can use it like this: for i in range(5):

# How to Run:
# Remember to use your full path command:
# & "D:\Java\python\python.exe" Day1.py

# Give it a try! If you get stuck on how to add inputs inside a loop, let me know.

task_List = []

tasks = int(input(" Enter the num of tasks in the FYP :"))
for i in range(tasks):
    name = input(f"Enter the {i+1} task name :  ")
    task_List.append(name)
print("----The FYP List----")
for task in task_List:
    print(task)

