# AI-Powered IT Operations & Incident Intelligence Platform

# phase -1 ==> Employee & Incident Registration

"""
It collects employee details and initial incident information from the user, 
stores them in a tuple and a dictionary respectively, and prints formatted confirmation records before ending.
"""

print("\n==============================================")
print("     IT INCIDENT INTELLIGENCE PLATFORM")
print("==============================================")

print("\n----------- EMPLOYEE INFORMATION ------------")

employee_id=input("enter your id number :").upper().strip()
employee_name=input("enter your name :").strip().title()
employee_department=input("enter your department :").strip().title()
employee_phone_number=int(input("enter your phone number :"))
email=input("enter your mail :").strip().lower()
Location=input("enter your location :").strip().title()


print("\n .....Employee information.....")
print("employee id :",employee_id)
print("employee name :",employee_name)
print("employee department :",employee_department)
print("employe phone number :",employee_phone_number)
print("employee email :",email)
print("employe Location :",Location)
# now store employee information in a tuple

employee=(
    employee_id,
    employee_name,
    employee_department,
    employee_phone_number,
    email,
    Location
)

print("\n Employee Record")
print(employee)



# create the incident

print("\n----------- INCIDENT INFORMATION ------------")

incident_id=input("enter your incident id :").strip().upper()
Problem=input("Describe your IT problem :").strip()

assigned_IT_team=input("enter the assigned team according to your problem :").strip().title()
# like:Network Team Database Team Software Team Hardware Team
Problem_Category=input("enter your category :").strip().title()
priority=input("enter your priority :").strip().title()
status="open"

print("\n .....Incident information.....")
print("incident id :",incident_id)
print("incident Problem :",Problem)
print("assigned_IT_team :",assigned_IT_team)
print("Problem_Category :",Problem_Category)
print("priority :",priority)
print("status :",status)
# now create a dictionry

incident={
    "incident_id":incident_id,
    "employee_id":employee_id,
    "problem":Problem,
    "assigned_team":assigned_IT_team,
    "problem category":Problem_Category,
    "priority":priority,
    "status":status
}


print("\n Incident Record")
print(incident)


print("\n======================================================")
print("                 EMPLOYEE RECORD")
print("========================================================")

print("\nEmployee id :",employee[0])
print("Employee Name :",employee[1])
print("Employee Department:",employee[2])
print("Employee Phone Number :",employee[3])
print("Employee Email :",employee[4])
print("Employee Location :",employee[5])


print("\n======================================================")
print("                 INCIDENT RECORD")
print("========================================================")

print("\nIncident id :",incident["incident_id"])
print("Employee id :",incident["employee_id"])
print("Incident problem :",incident["problem"])
print("Incident problem category :",incident["problem category"])
print("Incident priority :",incident["priority"])
print("Incident status :",incident["status"])

print("\nIncident successfully registered.")



