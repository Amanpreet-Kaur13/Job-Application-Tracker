#Add_application
application = {
    "company_name" : "ABC Technologies",
    "role_name" : "Python Intern",
    "status" : "Applied",
    "application_date" : "02-09-2026"
    }

second_application = {
    "company_name" : "XYZ Technologies",
    "role_name" : "Java Intern",
    "status" : "Interview",
    "application_date": "21-09-2026"
    }
third_application ={
    "company_name" : "PQR Solutions",
    "role_name" : "Web Developer Intern",
    "status" : "Rejected",
    "application_date": "10-09-2026"
    }

#View_application
company_name = input("enter the company name : ")
role_name = input("enter the role name : ")
status = "Applied"
application_date = input("enter the date : ")


new_job_application = {
    "company_name" : company_name,
    "role_name" : role_name,
    "status" : status,
    "application_date" : application_date
    }

tracker = [application,second_application,third_application,new_job_application]

#Count_statuses
count = {
    "Applied" : 0,
    "Interview" : 0,
    "Rejected" : 0
    }

for i in tracker:
    if i["status"] == "Applied":
        count["Applied"] += 1

    elif i["status"] == "Interview":
        count["Interview"] += 1

    elif i["status"] =="Rejected":
        count["Rejected"] += 1

for i in count:
    print(i, ":",count[i])


#Filter_status
status = input("enter status : ")
for i in tracker:
    if i["status"] == status:
        print("Company:", i["company_name"])
        print("Role:", i["role_name"])
        print("Status:", i["status"])


#SEARCH_company
search_company = input("enter company to search : ")
found = False
for i in tracker: 
    if i["company_name"] == search_company:
        found = True
        print("Company : ",i["company_name"])
        print("Role : ",i["role_name"])
        print("Status:",i["status"])

if found == False:
        print("Company not found")

#SEARCH_role
#search_role
search_role = input("enter the search role : ")
found = False
for i in tracker:
    if i["role_name"] == search_role:
        found = True
        print("Company : ",i["company_name"])
        print("Role : ",i["role_name"])
        print("Status:",i["status"])

if found == False:
    print("Role not found")

#application_date

from datetime import date, datetime

today = date.today()

for i in tracker:
    date_object = datetime.strptime(i["application_date"], "%d-%m-%Y").date()
    difference = today - date_object

    print("Company:", i["company_name"])
    print("Days since application:", difference.days)


#Status_update
new_company_name = input("enter company name : ")
new_status = input("enter new status : ")

for i in tracker:
    if i["company_name"] == new_company_name:
        i["status"] = new_status
        print("Company:", company_name)
        print("Updated Status:", new_status)

#Delete_company
delete_company = input("enter company to delete : ")

found = False
for i in tracker:
    if i["company_name"] == delete_company:
        found = True
        tracker.remove(i)
        print("Application deleted successfully")
    
if found == False:
    print("Company not found")


#JSON_SAVE

import json

with open("application.json","w") as file:
    json.dump(tracker,file)