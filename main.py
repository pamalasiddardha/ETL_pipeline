import csv
import json

raw_emp=[]

with open("raw_employees.csv","r")as f:

    obj=csv.DictReader(f)

    for row in obj:
        # print(row)
        raw_emp.append(row)
    # print("raw_data:",raw_emp)

    cleaned_employees=[]

    for row in raw_emp:

        id=row["id"]
        name=row["name"]

        if row["salary"] =="":
            salary=0

        elif row["salary"]=="invalid":
            salary=0
        elif row["salary"].isdigit():
            salary=int(row["salary"])
        else:
            salary=0

         

        if row["department"] == "":
            department="not assigned"
        else:
            department=row["department"]

        cleaned_employees.append(
            {
                "emp_id":id,
                "name":name,
                "salary":salary,
                "department":department
            }
        )

    # print(cleaned_employees)

    transformed_employees=[]
    annual_payroll=0

    for row in cleaned_employees:
    
        if row["salary"]>0:
            emp_id=row["emp_id"]
            name=row["name"]
            department=row["department"]
            annual_salary=row["salary"]*12
            annual_payroll+=annual_salary
            
            transformed_employees.append({
            "emp_id":emp_id,
            "name":name,
            "department":department,
              "annual_salary":annual_salary
            })
        else:
            annual_salary=0


with open("final_employees.json","w")as f:
    json.dump(transformed_employees,f,indent=4)


with open("final_employees.json","r") as r:
    data=json.load(r)
    print(data)

 
        