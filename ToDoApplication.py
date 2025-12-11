
# Write a python program using OOPs concepts to create a To Do Application.

# Goals
# ----------
# 1) Add task with a name
# 2) Display tasks with number
# 3) Update a task status with it's number.
# 4) Display completed task 
# 5) Display pending task 
# 6) Exit


# For every task , there is a name and its status as properties.
class Task:
	def __init__(self,name):
		self.name = name
		self.status = False

	def taskCompleted(self):
		self.status = True

# -------------------------------------------------------------------------------------


class ToDo:

	def __init__(self):
		self.tasks = []
		self.tasksWithStatus = {}


	# Generator function to create unique number to task.
	def taskIdGenerator(self):
		for i in range(1,100):
			yield i



	# Method to add a task with a name.
	def addTask(self,name):
		t = Task(name)
		self.tasks.append(t)
		self.tasksWithStatus.update({t.name:t.status})
		print(f"Task - {t.name} added.")


	# Method to display tasks with its number
	def showTasks(self):
		if not self.tasks:
			print("No tasks added.")
			return
		num = self.taskIdGenerator()
		for i in self.tasks:
			print(f"Task {next(num)} - '{i.name}' ")
			


	# Method to update the status of task
	def updateTaskStatus(self,n):
		if n<=0 or n>len(self.tasks):
			print("Invalid operation.")
			return
		
		itemIndex = n-1
		self.tasks[itemIndex].taskCompleted()
		self.tasksWithStatus[self.tasks[itemIndex].name] = True
		status = "completed" if self.tasks[itemIndex].status==True else "pending"
		print(f"Task '{self.tasks[itemIndex].name} with status {status}'")



	# Method to show completed tasks
	def showCompletedTasks(self):
		for key,val in self.tasksWithStatus.items():
			if val == True:
				print(f"Task '{key}' -  completed.")



	# Method to show pending tasks
	def showPendingTasks(self):
		for key,val in self.tasksWithStatus.items():
			if val == False:
				print(f"Task '{key}' -  pending.")

#------------------------------------------------------------------------------------------------ 

	
def main():

	try:

		ob_toDo = ToDo()

		while True:

			print("\n-------------Welcome to To Do Application---------------\n")
			print("\n1.Add Task \n2.Show tasks \n3.Update tasks\n4.Show completed task\n5.Show pending task\n6.Exit")
			ch = int(input("\nEnter your choice : "))

			if ch == 1:

				task_name = input("Enter the task name to add : ")
				ob_toDo.addTask(task_name)

			elif ch == 2:

				print("\nTasks added are : \n")
				ob_toDo.showTasks()

			elif ch == 3:

				task_no = int(input("Enter the task number to update status : "))
				ob_toDo.updateTaskStatus(task_no)

			elif ch == 4:

				print("\nThe completed tasks are : \n")
				ob_toDo.showCompletedTasks()

			elif ch == 5:

				print("\nThe pending tasks are : \n")
				ob_toDo.showPendingTasks()

			elif ch == 6:

				print("Exited successfully!!")
				break

			else:
				print("Invalid choice!!")
	except Exception as e:
		print(f"Error : {repr(e)}")

# -------------------------------------------------------------------------------------------

# Calling main function
main()

			

