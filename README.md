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
<img width="1280" height="1402" alt="02_view_hierarchy" src="https://github.com/user-attachments/assets/83e59b24-0955-4ad8-897e-21819a89d01b" />

### 2. Employee Details
<img width="802" height="544" alt="03_employee_details" src="https://github.com/user-attachments/assets/de015986-943c-4b07-823b-d44e0682ddbf" />



### 3. Reporting Chain
<img width="621" height="532" alt="04_reporting_chain" src="https://github.com/user-attachments/assets/216e0656-2b28-4361-816d-ad66472139f8" />


### 4. Task Assignment
<img width="838" height="1027" alt="05_assign_and_view_task" src="https://github.com/user-attachments/assets/4b033810-82ca-4181-a2d9-125a455615d9" />


### 5. Unassigned Tasks

<img width="927" height="966" alt="06_unassigned_task" src="https://github.com/user-attachments/assets/dc50109a-c776-47a3-a5e2-8179b0fe2314" />


### 6. Task Completion

<img width="890" height="921" alt="07_complete_task" src="https://github.com/user-attachments/assets/517a54b5-b851-498d-aa66-09ecdc270c63" />


### 7. Employee Transfer

<img width="652" height="960" alt="08_transfer_employee" src="https://github.com/user-attachments/assets/d7230633-f4e2-4c68-b018-b9428c734b01" />


### 8. Common Supervisor Identification

<img width="729" height="472" alt="09_common_supervisor" src="https://github.com/user-attachments/assets/25d17af8-236f-4e80-bed3-d2e300d4f197" />


### 9. Input Validation

<img width="587" height="397" alt="10_invalid_employee" src="https://github.com/user-attachments/assets/da3fc4b9-7376-4c91-b9b8-d664c1767ddd" />


## Future Improvements

- Implement persistent data storage using a database or file-based storage.
- Introduce employee addition and removal functionalities.
- Add more advanced task prioritization and allocation strategies.
- Develop a graphical user interface.
- Generate employee workload and organizational performance reports.

## Author

**Rahul Ghosh, Purba Ray, Puja Kumari**
