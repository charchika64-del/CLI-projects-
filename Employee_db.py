import json
import os

data=[]
if os.path.exists("employee_data.json"):
    with open("employee_data.json", "r", encoding="utf-8") as file:
        data = json.load(file)#load the old data in the variable
        
        
        
def helper(prompt,non_negative=False):
    while True:
        try:
           int_data = int(input(prompt))
        except ValueError:
           print("Invalid data given.")
           continue
        if non_negative:
            if int_data<0:
                print("This can't be in negative")
                continue
        return int_data #if int value was given exit loop

def collect_skills():
    all_skills = []
    while True:
        skill = input("Type skills or n to escape_").strip()
        if not skill:
            print("Don't hit enter type a skill or n to escape.")
            continue
        if skill.lower() == "n":
            break
        all_skills.append(skill)
    return all_skills

def write_file(content):
     with open("employee_data.json", "w", encoding="utf-8") as file:
        json.dump(content, file, indent=4)  # indent=4 formats the file nicely  
                
def view_all():
    if not data:#list is empty
        print("The data is empty.")
        return
    with open("employee_data.json", "r", encoding="utf-8") as file:
        employee_data = json.load(file)
        print(f"{'Name':<10} {'Age':<5} {'Exp':<5} {'Skills'}")
        print("-" * 45)
        for emp in employee_data:
            skills_str = ", ".join(emp["skills"]) if emp["skills"] else "None"#makes it in string
            print(f"{emp['name']:<10} {emp['age']:<5} {emp['experience']:<5} {skills_str}")

def specific_data():
    employee_name = input("Enter employee name_").lower().strip()
    found = False
    for dicts in data:
        if dicts["name"].lower()==employee_name:
            found=True #sets to True if name matches
            matched_emp = dicts#stores location
    if found:
        print(f"Name: {matched_emp['name']} Age: {matched_emp['age']} Exp: {matched_emp['experience']} Skills: {matched_emp['skills']}")
        return matched_emp
    else:
         print("No employee found")
         return None        
           
def add():
    employee_dict = {}
    
    name = input("Enter employee name_").strip()
    while not name.strip(): #if name is empty
        print("You can not leave name empty.")
        name = input("Enter employee name_").strip()
          
    age = helper("Enter your age_",True)    
    experience = helper("Enter experience(in years)_",True)        
    employee_dict.update({"name":name,"age":int(age),"experience":int(experience)})  
    employee_dict["skills"] = collect_skills()  
    data.append(employee_dict)
    write_file(data)
    print("[Record Added]")

def update():
    while True:
        new_data = specific_data()#takes the dictionary's location
        if new_data:
            field = input("Which data you want to update? ").lower()
            if field in new_data and field != "name":
                if field == "skills":
                    skills = collect_skills()
                    new_data["skills"]=skills
                else:
                    new_value = helper("Enter new value_")
                    new_data[field] = new_value 
                write_file(data) #directly updates it by rewriting
                print("[Data updated]")
                return
            else:
               result =  "Field not found" if field not in new_data else "Name cannot be changed" 
               print(result)
               continue
        else: #if employee is not found
            continue
            
def delete_record():
        while True:
            target = specific_data()
            if target:
                data.remove(target)
                write_file(data)
                print("[Record deleted]")
                return
            else:
                continue
                
print("Welcome to employee database-")
print("Type 1 to view all data.")
print("Type 2 for a specific employee.")
print("Type 3 to add. ")
print("Type 4 to update.")
print("Type 5 to delete record.")
print("Type 6 to exit.")

operations={1:view_all,2:specific_data,3:add,4:update,5:delete_record}

while True:
    try:
        num = int(input("Enter a number_"))
        if num in operations:
            operations[num]()
        elif num == 6:
            break
        else:
            print('Type a valid number in the given choices.')
    except ValueError:
        print('Type a number.')      
