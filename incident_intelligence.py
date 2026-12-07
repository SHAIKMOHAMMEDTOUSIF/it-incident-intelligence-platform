# AI-Powered IT Operations & Incident Intelligence Platform

# phase -1 ==> Employee & Incident Registration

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








# PHASE 2 — Incident Description Analyzer
"""
"""

print("\n==============================================")
print("     INCIDENT DESCRIPTION ANALYZER")
print("================================================")

problem=input("describe about your IT problem :").strip()

problem_text=problem.lower()

print("\n Original problem")
print(problem)

print("\n Analyzed problem")
print(problem_text)


problem_length=len(problem_text)
print("\nproblen length :",problem_length)


print("\n----------- KEYWORD ANALYSIS ------------")

if problem_text.find("vpn") != -1:
    print("vpn keyword is detected")

if problem_text.find("network") != -1:
    print("network keyword is detected")

if problem_text.find("internet") != -1:
    print("internet keyword is detected")

if problem_text.find("wifi") != -1:
    print("wifi keyword is detected")

if problem_text.find("server") != -1:
    print("server keyword is detected")

if problem_text.find("database") != -1:
    print("database keyword is detected")   

if problem_text.find("password") != -1:
    print("password keyword is detected")

if problem_text.find("email") != -1:
    print("email keyword is detected")

if problem_text.find("printer") != -1:
    print("printer keyword is detected")

if problem_text.find("keyboard") != -1:
    print("keyboard keyword is detected")

if problem_text.find("mouse") != -1:
    print("mouse keyword is detected")

if problem_text.find("monitor") != -1:
    print("monitor keyword is detected")





# ------------------------------------------------------
# COUNT IMPORTANT KEYWORDS
# ------------------------------------------------------

print("\n----------- KEYWORD COUNT ------------")

vpn_count=problem_text.count("vpn")
network_count=problem_text.count("network")
server_count=problem_text.count("server")
internet_count=problem_text.count("internet")
wifi_count=problem_text.count("wifi")
database_count=problem_text.count("database")
password_count=problem_text.count("password")
email_count=problem_text.count("email")
printer_count=problem_text.count("printer")
keyboard_count=problem_text.count("keyboard")
mouse_count=problem_text.count("mouse")
monitor_count=problem_text.count("monitor")


print("vpn mentioned :",vpn_count,"times")
print("network mentioned :",network_count,"times")
print("server mentioned :",server_count,"times")
print("internet mentioned :",internet_count,"times")
print("wifi mentioned :",wifi_count,"times")
print("database mentioned :",database_count,"times")
print("email mentioned :",email_count,"times")
print("password mentioned :",password_count,"times")
print("printer mentioned :",printer_count,"times")
print("mouse mentioned :",mouse_count,"times")
print("monitor mentioned :",monitor_count,"times")



cleaned_problem=problem_text

cleaned_problem=cleaned_problem.replace("not working","unavailable")
cleaned_problem=cleaned_problem.replace("failed","error")
cleaned_problem=cleaned_problem.replace("down","struck")
cleaned_problem=cleaned_problem.replace("slow","performance issue")
cleaned_problem=cleaned_problem.replace("struck","hang")

print("\n----------- CLEANED PROBLEM ------------")
print("cleaned problem :",cleaned_problem)


words=problem_text.split()


print("\n----------- PROBLEM WORDS ------------")

print("the words :",words)

problem_words=set(words)

impotants_words=[
    "vpn",
    "network",
    "internet",
    "wifi",
    "server",
    "database",
    "password",
    "email",
    "laptop",
    "software",
    "monitor",
    "office",

]

print("\n----------- IMPORTANT WORDS FOUND ------------")

for word in words:

    if word in impotants_words:
        print("IT keyword found :",word)
print()



print("\n==============================================")
print("       INCIDENT ANALYSIS COMPLETED")
print("==============================================")





#phase-3 PRIORITY & CATEGORY INTELLIGENCE

print("\n==============================================")
print("     PRIORITY & CATEGORY INTELLIGENCE")
print("================================================")

# Now create different sets for different IT categories.

network_keywords={
    "vpn",
    "network",
    "internet",
    "wifi"
}

server_keywords={
    "server",
    "production",
    "database"
}

hardware_keywords={
    "mouse",
    "monitor",
    "keyboard",
    "laptop",
    "printer"
}

software_keywords={
    "software",
    "application",
    "program"
}

authentication_keywords={
    "login",
    "password",
    "account",
    "authentication"
}

network_match=problem_words.intersection(network_keywords)

server_match=problem_words.intersection(server_keywords)

hardware_match=problem_words.intersection(hardware_keywords)

software_match=problem_words.intersection(software_keywords)

authentication_match=problem_words.intersection(authentication_keywords)


print("\n----------- CATEGORY KEYWORD MATCH ------------")

print("Network keywords found :", network_match)
print("Server keywords found :", server_match)
print("Hardware keywords found :", hardware_match)
print("Software keywords found :", software_match)
print("Authentication keywords found :", authentication_match)

#Automatically determine the category


if network_match:
    category="network"
elif server_match:
    category="server"
elif hardware_match:
    categeory="hardware"
elif software_match:
    category="software"
elif authentication_match:
    category="authentication"

else:
    category="Genral IT"

#Determine the IT team

if category=="network":
    assigned_team="Network Team"
elif category=="server":
    assigned_team="Server Team"
elif category=="hardware":
    assigned_team="Hardware Team"
elif category=="software":
    assigned_team="Software Team"
elif category=="authentication":
    assigned_team="Authentication Team"
else:
    assigned_team="IT support_Team"

# Now determine PRIORITY
# This is where your project becomes more realistic.
# Create priority keyword sets.



# critical priority keywords
critical_keywords={
    "production",
    "server",
    "database",
    "outage",
    "down"
}

# high priority keywords
high_keywords={
    "vpn",
    "network",
    "internet",
    "login",
    "password",
    "error"
}

# medium priority keywords
medium_keywords={    
    "software",
    "application",
    "printer",
    "email"
}

# low priority keywords
low_keywords = {  
    "mouse",
    "keyboard",
    "monitor"
}

# finding the priority matches

critical_match =problem_words.intersection(critical_keywords)

high_match = problem_words.intersection(high_keywords)

medium_match = problem_words.intersection(medium_keywords)

low_match = problem_words.intersection(low_keywords)


print("\n----------- PRIORITY KEYWORD MATCH ------------")

print("Critical keywords found :", critical_match)
print("High keywords found :", high_match)
print("Medium keywords found :", medium_match)
print("Low keywords found :", low_match)


# Automatically determine priority

if critical_match:
    priority="Critical"
elif high_match:
    priority="High"
elif medium_match:
    priority="Medium"
elif low_match:
    priority="Low"
else:
    priority="Normal"






# ============================================================
# PHASE 4 — INCIDENT MANAGEMENT SYSTEM
# ============================================================

print("\n==============================================")
print("        INCIDENT MANAGEMENT SYSTEM")
print("================================================")

# ------------------------------------------------------------
# STORE THE FINAL INCIDENT INFORMATION
# ------------------------------------------------------------

incident["problem"]=problem
incident["problem category"]=categeory
incident["assigned_team"]=assigned_team
incident["priority"]=priority
incident["status"]="open"

print("\n----------- UPDATED INCIDENT RECORD ------------")

print("Incident ID :", incident["incident_id"])
print("Employee ID :", incident["employee_id"])
print("Problem :", incident["problem"])
print("Category :", incident["problem_category"])
print("Assigned Team :", incident["assigned_team"])
print("Priority :", incident["priority"])
print("Status :", incident["status"])


print("\n----------- INCIDENT SEARCH ------------")

search_id=input("Enter the Incident to search : ").strip().upper()
if search_id == incident["incident_id"]:
    print("\n Incidident Found")

    print("Incident ID :", incident["incident_id"])
    print("Employee ID :", incident["employee_id"])
    print("Problem :", incident["problem"])
    print("Category :", incident["problem_category"])
    print("Assigned Team :", incident["assigned_team"])
    print("Priority :", incident["priority"])
    print("Status :", incident["status"])

else:
    print("\n Incident not found")

# ------------------------------------------------------------
# INCIDENT STATUS MANAGEMENT
# ------------------------------------------------------------

print("\n----------- INCIDENT STATUS MANAGEMENT ------------")

print("Current Status :", incident["status"])

print("\nAvailable Status:")
print("1. Open")
print("2. In Progress")
print("3. Resolved")
print("4. Closed")

status_choice = input("Enter the new status : ").strip().title()


if status_choice == "Open":

    incident["status"] = "Open"
    print("\nIncident status updated to Open.")

elif status_choice == "In Progress":

    incident["status"] = "In Progress"
    print("\nIncident status updated to In Progress.")

elif status_choice == "Resolved":

    incident["status"] = "Resolved"
    print("\nIncident status updated to Resolved.")

elif status_choice == "Closed":

    incident["status"] = "Closed"
    print("\nIncident status updated to Closed.")

else:

    print("\nInvalid status entered.")
    print("Incident status remains :", incident["status"])


# ------------------------------------------------------------
# FINAL INCIDENT RECORD
# ------------------------------------------------------------

print("\n======================================================")
print("             FINAL INCIDENT RECORD")
print("======================================================")

print("Incident ID :", incident["incident_id"])
print("Employee ID :", incident["employee_id"])
print("Problem :", incident["problem"])
print("Category :", incident["problem_category"])
print("Assigned Team :", incident["assigned_team"])
print("Priority :", incident["priority"])
print("Status :", incident["status"])


print("\n==============================================")
print("       INCIDENT MANAGEMENT COMPLETED")
print("==============================================")