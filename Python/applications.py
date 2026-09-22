from helper_functions import enumerated_app, comfirmation
from database import insert_application




submitted_application_list = []

# MAIN MENU FUNCTION
def main_menu():
    return input("\n"
    "##########################\n"
    "=== Internship Tracker ===\n" 
    "##########################\n"
    "\n"
    "1. Add application\n"
    "__________________\n"
    "\n"
    "2. View applications\n"
    "____________________\n"
    "\n"
    "3. Update application status\n"
    "____________________________\n"
    "\n"
    "4. Search application\n"
    "_____________________\n"
    "\n"
    "5. Delete application\n"
    "_____________________\n"
    "\n"
    "6. View statistics\n"
    "__________________\n"
    "\n"
    "7. Quit\n"
    "_______\n"
    "\n"
    "Choose an option (1, 2, 3, 4, 5, 6, 7): ")





# HOW TO ADD AN APPLICATION
def add_application():
    #submitted_applications = {"Company" : None,
    #                      "Position" : None,
    #                      "Date" : None,
    #                      "Status" : None}
    
    print("=== Complete this form ===\n"
          "##########################")
    company_name = input("Company: ")
    position = input("Position: ")
    application_date = input("Date: ")
    application_status = input("Status: ")


    insert_application(company_name, position, application_date, application_status)

    


    #submitted_applications.update(Company = company_name)
    #submitted_applications.update(Position = position)
    #submitted_applications.update(Date = application_date)
    #submitted_applications.update(Status = application_status)

    # Adds each appilcation to a list
    #submitted_application_list.append(submitted_applications)





# HOW TO VIEW APPLICATIONS
def view_applications():
    print("=== View all applications ===\n"
          "#############################\n")
    for item in submitted_application_list:
          print(f"Company: {item['Company']}\n"
                f"Position: {item['Position']}\n"
                f"Date: {item['Date']}\n"
                f"Status: {item['Status']}\n")
        
    input("\nPress Enter >>")





#HOW TO UPDATE APPLICATIONS
def update_application():
    print("=== Update application status ===\n"
          "#################################")
    enumerated_app(submitted_application_list)
        

    list_index = int(input("Which company application would you like to change: "))
    category = input("(1 = Company), (2 = Position), (3 = Date), (4 = Status): ")

    valid_category = False

    while not valid_category:
        if category == "1":
            category = "Company"
            valid_category = True

        elif category == "2":
            category = "Position"
            valid_category = True

        elif category == "3":
            category = "Date"
            valid_category = True

        elif category == "4":
            category = "Status"
            valid_category = True
        else:
            category = input("INVALID INPUT! Choose 1, 2, 3, or 4: ")
            

    update = input(" Update to: ")

    submitted_application_list[list_index][category] = update
    input("\nPress Enter >>")





#SEARCH FOR SPEICIFIC APPILCATIONS
def search_applications():
    print("=== Search for applications ===\n"
          "###############################")
    enumerated_app(submitted_application_list)

    selected_app = int(input("Which Application would you like to see (1, 2, 3, 4 ...): \n"))

    item = submitted_application_list[selected_app]
    print(f"Company: {item['Company']}\n"
          f"Position: {item['Position']}\n"
          f"Date: {item['Date']}\n"
          f"Status: {item['Status']}\n")
    
    input("Press enter >>")





#DELETE APPLICATIONS
def delete_application():
    print("=== Delete an application ===\n"
          "#############################\n")
    
    enumerated_app(submitted_application_list)

    list_index = int(input("Which application would you like to delete: "))

    item = submitted_application_list[list_index]
    print(f"Company: {item['Company']}\n"
          f"Position: {item['Position']}\n"
          f"Date: {item['Date']}\n"
          f"Status: {item['Status']}\n")


    if comfirmation():
        submitted_application_list.pop(list_index)
        print("Application Deleted")
    else:
        print("Deletion cancelled")
    
    input("\nPress enter >>")
    