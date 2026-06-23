# Insert list
todo_list = []

todo_list.append("Homework")
todo_list.append("Cleaning")
todo_list.append("Shopping")
todo_list.append("Gaming")

more_tasks = ["Cooking", "Laundry", "Exercise"]
todo_list.extend(more_tasks)
todo_list.insert(1, "Reading")
todo_list.insert(3, "Gardening")

print(todo_list)