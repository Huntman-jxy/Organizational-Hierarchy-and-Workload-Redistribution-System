organization = {

    1: {
        "name": "Director",
        "designation": "Director",
        "supervisor": None,
        "subordinates": [2,3],
        "skills": ["Management"],
        "workload": 0,
        "capacity": 100,
        "tasks": []
    },

    2: {
        "name": "Head_A",
        "designation": "Department Head",
        "supervisor": 1,
        "subordinates": [4,5],
        "skills": ["Management"],
        "workload": 0,
        "capacity": 60,
        "tasks": []
    },

    3: {
        "name": "Head_B",
        "designation": "Department Head",
        "supervisor": 1,
        "subordinates": [6],
        "skills": ["Management"],
        "workload": 0,
        "capacity": 60,
        "tasks": []
    },

    4: {
        "name": "Leader_A1",
        "designation": "Team Leader",
        "supervisor": 2,
        "subordinates": [7,8],
        "skills": ["Python"],
        "workload": 0,
        "capacity": 40,
        "tasks": []
    },

    5: {
        "name": "Leader_A2",
        "designation": "Team Leader",
        "supervisor": 2,
        "subordinates": [9],
        "skills": ["SQL"],
        "workload": 0,
        "capacity": 40,
        "tasks": []
    },

    6: {
        "name": "Leader_B1",
        "designation": "Team Leader",
        "supervisor": 3,
        "subordinates": [10,11],
        "skills": ["Java"],
        "workload": 0,
        "capacity": 40,
        "tasks": []
    },

    7: {
        "name": "Employee_1",
        "designation": "Employee",
        "supervisor": 4,
        "subordinates": [],
        "skills": ["Python"],
        "workload": 0,
        "capacity": 30,
        "tasks": []
    },

    8: {
        "name": "Employee_2",
        "designation": "Employee",
        "supervisor": 4,
        "subordinates": [],
        "skills": ["SQL"],
        "workload": 0,
        "capacity": 30,
        "tasks": []
    },

    9: {
        "name": "Employee_3",
        "designation": "Employee",
        "supervisor": 5,
        "subordinates": [],
        "skills": ["Java"],
        "workload": 0,
        "capacity": 30,
        "tasks": []
    },

    10: {
        "name": "Employee_4",
        "designation": "Employee",
        "supervisor": 6,
        "subordinates": [],
        "skills": ["Python"],
        "workload": 0,
        "capacity": 30,
        "tasks": []
    },

    11: {
        "name": "Employee_5",
        "designation": "Employee",
        "supervisor": 6,
        "subordinates": [],
        "skills": ["SQL"],
        "workload": 0,
        "capacity": 30,
        "tasks": []
    }

}

tasks={}
unassigned_tasks=[]

def viewsubordinates(emp_id,level=0):
    for i in organization[emp_id]["subordinates"]:
        print("\t"*(level+1),organization[i]["name"],"\n")
        viewsubordinates(i,level+1)

def display_employee_details(emp_id):

    if emp_id not in organization:
        print("Employee not found")
        return

    emp = organization[emp_id]

    print("Employee ID:", emp_id)
    print("Name:", emp["name"])
    print("Designation:", emp["designation"])
    print("Supervisor:", emp["supervisor"])
    print("Skills:", emp["skills"])
    print("Maximum Capacity:", emp["capacity"])
    print("Current Workload:", emp["workload"])

def reporting_chain(emp_id):
    r=[]
    if emp_id not in organization:
        print("Employee not found")
        return
    while emp_id is not None:
        r.append(emp_id)
        emp_id = organization[emp_id]["supervisor"]
        
    for i in r[::-1]:
        print(organization[i]["name"])
    return r

def assign_task():

    task_id = int(input("Enter task ID: "))
    if task_id in tasks:
        print("Task ID already exists")
        return
    
    skill = input("Enter required skills separated by comma: ").split(',')
    workload = int(input("Enter task workload: "))
    
    if workload <= 0:
        print("Invalid workload")
        return

    eligible = []

    for emp_id in organization:
        emp = organization[emp_id]
        if emp["designation"] != "Employee":
            continue
        current_workload=emp["workload"]
        a=True
        for i in skill:
            if i not in emp["skills"]:
                a=False
        if (a and current_workload + workload <= emp["capacity"]):
            eligible.append(emp_id)

    tasks[task_id] = {
        "skill": skill,
        "workload": workload,
        "assigned_to": None}

    if len(eligible) == 0:
        unassigned_tasks.append(task_id)
        print("No eligible employee found.")
        return

    selected = eligible[0]
    for emp_id in eligible:
        if organization[emp_id]["workload"] < organization[selected]["workload"]:
            selected = emp_id

    organization[selected]["tasks"].append(task_id)
    tasks[task_id]["assigned_to"] = selected
    organization[selected]["workload"]+=workload

    print("Task assigned successfully!")
    print("Assigned Employee:--------", organization[selected]["name"]," -------- employee ID : ",selected)

def transfer_employee(emp_id, new_supervisor):
    if emp_id not in organization or new_supervisor not in organization:
        print("Invalid employee ID")
        return
    if emp_id == 1:
        print("Director cannot be transferred")
        return
    if emp_id == new_supervisor:
        print("Employee cannot supervise themselves")
        return
    current = new_supervisor
    while current is not None:

        if current == emp_id:
            print("Circular Heirarchy")
            return
        current = organization[current]["supervisor"]

    old_supervisor = organization[emp_id]["supervisor"]
    organization[old_supervisor]["subordinates"].remove(emp_id)
    organization[new_supervisor]["subordinates"].append(emp_id)
    organization[emp_id]["supervisor"] = new_supervisor
    print("Employee transferred successfully!")

def complete_task():

    task_id = int(input("Enter Task ID to complete: "))
    if task_id not in tasks:
        print("Task not found")
        return

    emp_id = tasks[task_id]["assigned_to"]
    if emp_id is None:
        unassigned_tasks.remove(task_id)
        del tasks[task_id]
        print("Unassigned task removed successfully!")
        return

    organization[emp_id]["tasks"].remove(task_id)
    organization[emp_id]["workload"] -= tasks[task_id]["workload"]
    del tasks[task_id]
    print("Task completed successfully!")
    print("Employee:", organization[emp_id]["name"])

def view_employee_tasks(emp_id):

    if emp_id not in organization:
        print("Employee not found")
        return

    emp = organization[emp_id]

    if len(emp["tasks"]) == 0:
        print("No tasks assigned")
        return

    print("\nTasks assigned to", emp["name"])

    for task_id in emp["tasks"]:

        print("\nTask ID:", task_id)
        print("Required Skills:", tasks[task_id]["skill"])
        print("Workload:", tasks[task_id]["workload"]) 

def view_unassigned_tasks():

    if len(unassigned_tasks) == 0:
        print("No unassigned tasks")
        return

    print("\nUnassigned Tasks:")

    for task_id in unassigned_tasks:

        print("\nTask ID:", task_id)
        print("Required Skills:", tasks[task_id]["skill"])
        print("Workload:", tasks[task_id]["workload"])

def common_supervisor(emp_id1,emp_id2):
    x,y=emp_id1,emp_id2
    a=[]
    b=[]
    if x not in organization or y not in organization:
        print("Employee not found")
        return
    while x is not None:
        a.append(x)
        x = organization[x]["supervisor"]
    while y is not None:
        b.append(y)
        y = organization[y]["supervisor"]
    for i in a:
        if i in b:
            return i


while True:

    print("\n========== ORGANIZATION MANAGEMENT SYSTEM ==========")
    print("0. View Organization Heirarchy")
    print("1. View Subordinates")
    print("2. Display Employee Details")
    print("3. View Reporting Chain")
    print("4. Assign Task")
    print("5. Transfer Employee")
    print("6. Find Common Supervisor")
    print("7. View Employee Tasks")
    print("8. View Unassigned Tasks")
    print("9. Complete Task")
    print("10. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("Invalid input! Please enter a numeric choice.")
        continue

    if choice == 0:
        print(organization[1]["name"], "\n")
        viewsubordinates(1)

    elif choice == 1:
        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("Invalid Employee ID! Please enter a number.")
            continue

        if emp_id in organization:
            print("\nSubordinates of", organization[emp_id]["name"], ":")
            viewsubordinates(emp_id)
        else:
            print("Employee not found")

    elif choice == 2:
        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("Invalid Employee ID! Please enter a number.")
            continue

        display_employee_details(emp_id)

    elif choice == 3:
        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("Invalid Employee ID! Please enter a number.")
            continue

        print("\nReporting Chain:")
        reporting_chain(emp_id)

    elif choice == 4:
        assign_task()

    elif choice == 5:
        try:
            emp_id = int(input("Enter Employee ID to transfer: "))
            new_supervisor = int(input("Enter New Supervisor ID: "))
        except ValueError:
            print("Invalid input! Employee IDs must be numeric.")
            continue

        transfer_employee(emp_id, new_supervisor)

    elif choice == 6:
        try:
            emp_id1 = int(input("Enter First Employee ID: "))
            emp_id2 = int(input("Enter Second Employee ID: "))
        except ValueError:
            print("Invalid input! Employee IDs must be numeric.")
            continue

        result = common_supervisor(emp_id1, emp_id2)

        if result is not None and result in organization:
            print("Common Supervisor:", organization[result]["name"])
            print("Supervisor ID:", result)
        else:
            print("No common supervisor found.")

    elif choice == 7:
        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("Invalid Employee ID! Please enter a number.")
            continue

        view_employee_tasks(emp_id)

    elif choice == 8:
        view_unassigned_tasks()

    elif choice == 9:
        complete_task()

    elif choice == 10:
        print("Exiting Organization Management System...")
        break

    else:
        print("Invalid choice. Please try again.")
