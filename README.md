# Organization Management System

A Python-based, menu-driven Organization Management System that simulates an employee hierarchy and provides functionalities for employee management, task allocation, workload tracking, and reporting relationships.

The system uses hierarchical data structures and recursive functions to represent organizational relationships and manage employees efficiently.

## Features

### 1. Organizational Hierarchy
- Maintains a hierarchical structure of employees.
- Displays the complete organizational hierarchy.
- Shows all subordinates under a particular employee.
- Uses recursive traversal to navigate the hierarchy.

### 2. Employee Management
- Displays detailed employee information.
- Maintains employee designations, skills, supervisors, and workload.
- Supports employee transfers between supervisors.
- Prevents invalid transfers and circular organizational hierarchies.

### 3. Reporting Structure
- Displays the reporting chain of an employee, starting from the Director.
- Identifies the common supervisor of two employees.

### 4. Task Management
- Assigns tasks based on required employee skills.
- Considers employee workload and maximum capacity before assigning tasks.
- Selects the eligible employee with the lowest current workload.
- Maintains a list of unassigned tasks when no eligible employee is available.
- Displays tasks assigned to individual employees.
- Supports task completion and workload updates.

### 5. Input Validation
- Handles invalid numeric inputs using exception handling.
- Prevents the program from terminating due to non-numeric menu inputs.
- Checks employee IDs and other relevant inputs.

## Technologies Used

- **Programming Language:** Python
- **Data Structures:** Dictionaries, Lists
- **Concepts Used:** Recursion, Iteration, Exception Handling, Hierarchical Data Representation

## Organizational Structure

The system represents an organization using a hierarchical structure.

Each employee record contains:

- Employee ID
- Name
- Designation
- Supervisor ID
- List of Subordinates
- Skills
- Current Workload
- Maximum Capacity
- Assigned Tasks

The organization is represented using a Python dictionary, where employee IDs act as keys and employee information is stored as nested dictionaries.

## Task Assignment Logic

Task allocation follows a skill-based and workload-aware approach:

1. The required skills and workload of a task are entered.
2. The system identifies employees who possess all the required skills.
3. Employees exceeding their maximum workload capacity are excluded.
4. Among eligible employees, the one with the lowest current workload is selected.
5. If no eligible employee is found, the task is added to the unassigned task list.

## How to Run

### Prerequisites

- Python 3 installed on your system.
- A code editor or terminal (VS Code recommended).

### Execution

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd Organization-Management-System
   ```

3. Run the Python program:

   ```bash
   python main.py
   ```

   Replace `main.py` with the actual Python filename if it is different.

## Sample Execution

Screenshots demonstrating the execution and functionality of the system will be added here.

### 1. Organization Hierarchy

<!-- Screenshot to be added --><img width="1280" height="1402" alt="02_view_hierarchy" src="https://github.com/user-attachments/assets/daecabb4-5819-4f72-b695-00da8cfc1402" />


### 2. Employee Details

<!-- Screenshot to be added --><img width="1280" height="1066" alt="03_employee_details" src="https://github.com/user-attachments/assets/125b132e-8446-471b-a7e7-b0e78c838ae1" />


### 3. Reporting Chain

<!-- Screenshot to be added --><img width="1280" height="1042" alt="04_reporting_chain" src="https://github.com/user-attachments/assets/6a36fb47-ef82-49c9-b179-1aef31c401d9" />


### 4. Task Assignment

<!-- Screenshot to be added --><img width="1280" height="1474" alt="06_unassigned_task" src="https://github.com/user-attachments/assets/194e01c4-34bf-4185-9e9a-eca478e973ac" />
<img width="1280" height="1522" alt="05_assign_and_view_task" src="https://github.com/user-attachments/assets/ca9a6258-89a3-4667-810b-65771520c27b" />


### 5. Unassigned Tasks

<!-- Screenshot to be added -->![Uploading 06_unassigned_task.png…]()


### 6. Task Completion

<!-- Screenshot to be added --><img width="1280" height="1426" alt="07_complete_task" src="https://github.com/user-attachments/assets/9127db4b-c43c-43af-b668-01416308e1d2" />


### 7. Employee Transfer

<!-- Screenshot to be added --><img width="1280" height="1474" alt="08_transfer_employee" src="https://github.com/user-attachments/assets/8c265955-64e2-40fb-bacf-117dbff1d82a" />


### 8. Common Supervisor Identification

<!-- Screenshot to be added --><img width="1280" height="970" alt="09_common_supervisor" src="https://github.com/user-attachments/assets/ffab4005-351f-446a-ac12-be6642d89479" />


### 9. Input Validation

<!-- Screenshot to be added --><img width="1280" height="922" alt="10_invalid_employee" src="https://github.com/user-attachments/assets/d8b78a03-0689-45a6-b4a0-0ce832feee81" />


## Future Improvements

- Implement persistent data storage using a database or file-based storage.
- Introduce employee addition and removal functionalities.
- Add more advanced task prioritization and allocation strategies.
- Develop a graphical user interface.
- Generate employee workload and organizational performance reports.

## Author

**Rahul Ghosh**
