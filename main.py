


print("--welcome to student mangement system--")

from result_status import  calulated_marks # imort funtion from student_morks.py
import json

# dictionary to store student marks 

student = {}

# save data by using file I|O in student data

def save_data(filename="students.json"):
  """Save student data to a JSON file."""
  with open(filename, "w") as f:
     json.dump(student, f)
     print(" Student data saved successfully.")

# load data by using file I|O in student data
def load_data(filename="students.json"):
     """Load student data from a JSON file."""
     global student
     try:
         with open(filename, "r") as f:
             student = json.load(f)
         print(" Student data loaded successfully.")
     except FileNotFoundError:
         print(" No saved data found, starting fresh ") 
 # ========== main funtion start ============ 

# help to find sudent result  in simpal way by saying pass or fail 
def search_student():
 name = input("please enter student name : ").lower()
 if name not in student:
  print( f" no student named '{name}' found. Please add them first.")
 else:
  marks = student[name]
  print(f"{name.capitalize()} is ",calulated_marks(marks))


  
  
 
# add student result details in a dictionary 
def add_student():
 name= input("please enter student name : ").lower()

 marks = int(input("Please enter student total marks in subjects :"))
 if name in student:
  print(f"Student '{name}' already exists. Updating marks...")  

 student[name]= marks
 print(f"Added/Updated student '{name}' with {marks} marks.")

# easy to identify name and marks of student   
def view_all_student():
  if not student:
    print("No student is found")
  else:
    print("\n-- student list --")
    for name,marks in student.items():
      print(f"Name: {name.capitalize()}  | Total Marks: {marks}")
    print("--------------------------")

# updating student right  marks in dictionany
def updating_existing_marks():
  name = input("Please enter name of stusent: ")
  if name not in student:
    print(f"No student named '{name}' found.")
  else:
    new_marks = int(input("Enter Total marks of the student: "))
    student[name] = new_marks
    print(f"updating marks for '{name}' to {new_marks}")
  
  # delete student details 
def delete_student():
  name = input("Please enter name of the student ")
  if name not in  student :
    print(" No student named '{name}' found.")
  else:
    del student[name]
    print(f"Student '{name}' has been deleted.")

try:
 load_data()
 
 while True:
    print("\n========== MENU ==========")
    print("1. Search Student")
    print("2. Add Student")
    print("3. View All Students")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")
    print("==========================")
   
    choose = input("please enter your choose: ")

    if  choose == "1":
      search_student()
    elif choose == "2" :
      add_student()
    elif choose == "3":
      view_all_student()
    elif choose == "4":
      updating_existing_marks()
    elif choose == "5":
      delete_student()
    elif choose == "6":
       save_data()
       print("Exiting Student Management System. Goodbye!")
       break
    else:
         print("Invalid choice. Please enter a number between 1 and 6.")
except Exception as e:
    print("An error occurred:", e)
