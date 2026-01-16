# Urgent Task Stack using Python List
# LIFO: Last In, First Out

task_stack = []

def push(task):
    task_stack.append(task)
    print(f'"{task}" added to urgent tasks')

def pop():
    if len(task_stack) == 0:
        print("No urgent tasks to complete!")
    else:
        removed_task = task_stack.pop()
        print(f'"{removed_task}" completed and removed')

def view_top():
    if len(task_stack) == 0:
        print("No urgent tasks available")
    else:
        print("Most urgent task:", task_stack[-1])

def display_all():
    if len(task_stack) == 0:
        print("Task stack is empty")
    else:
        print("All urgent tasks:")
        for task in reversed(task_stack):
            print("-", task)

# Example
push("Task A")
push("Task B")
push("Task C")

view_top()
pop()
display_all()
