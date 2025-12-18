def task():
    task=[]
    print("---->WELCOME TO YOUR TASK REMINDER")
    T_task=int(input("total number of tasks you have to perform-->"))
    for i in range(1,T_task+1):
        T_name=input(f"Enter tasks {i} =")
        task.append(T_name)
    print(f"Todays tasks are\n{task}")  
    while True:
        operation=int(input("Enter 1-Add\n2-update\n3-Delete\n4-view\n5-Exit/Stop/"))  
        if operation==1:
            add=input("Enter the task you want to add = ")
            task.append(add)
            print(f"task {add} has been successfully added....")
        elif operation == 2:
            updated_T=input(f"Enter the task you want to update = ") 
            if updated_T in task:
                up= input("enter new task = ")
                ins= task.index(updated_T)
                task[ins]=up
                print(f"Updated task {up}")   
        elif operation == 3:
            del_v=input("which task you want to delete = ")     
            if del_v in task:
                ins = task.index(del_v)
                del task[ins]
                print(f"Task {del_v} has been deleted....")   
        elif operation ==4:
            print(f"Total tasks = {task}")        
        elif operation++5:
            print("WE'VE CAME TO THE END.....")    
            break
        else:
            print("invalid input")
task()            