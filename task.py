tasks=[]
while True:
    print("1. Add task")
    print("2. View task")
    print("3. Remove task")
    print("4. Exist task")
    print("\n")
    

    choice= input("Enter choice: ")
    if choice =="1":
     task=input("Enter task here: ")
    
     tasks.append(task)
     print("Task added! ")
     print("\n")
    
    elif choice=="2":
     for i, task in enumerate(tasks, start=1):
        print(i, task)

     print("\n") 

    elif choice=="3":
      dele= int(input("Enter number to delete "))
      for i, task in enumerate(tasks, start=1):
       if i==dele:
        tasks.pop()
        print("\n")
       else:
        print("invalid input")
        print("\n")
    elif choice=="4":
        break
    else:
      print("invalid choice")