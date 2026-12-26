user = ""
tasks = {}


def addTask(name, desc, mins):
    tasks[name] = [desc, mins]


while True:
    taskName = input("What do you want to add?: ")
    taskDesc = input("briefly describe your task: ")
    taskTime = int(input("How long will this task approx take you (mins): "))
    if taskName in tasks: # delete previous instance of task and add the new version of it
        replace = input("That task already exisit. Overwite it? [y/n] ")
        if replace == "y":
            tasks[taskName] = [taskDesc, taskTime]
    else:
        addTask(taskName, taskDesc, taskTime)
    user = input("Do you want to quit? [y/n] ").strip().lower() 
    if user == "y":
        break
    print(list(tasks))

