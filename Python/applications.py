from helper_functions import (confirmation)


from database import (insert_application, 
                     get_all_applications, 
                     search_for_applications, 
                     remove_application,
                     get_companies,
                     get_applications_by_company,
                     update_application_db,
                     remove_application_edgecase
                     )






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


    valid_statuses = ["Interview", "Rejected", "Offer", "Withdrew", "Applied"]
    application_status = input("(interview,rejected,offer,withdrew) Status: ").strip().title()
    while application_status not in valid_statuses:
        print("Invalid status please try agian.")
        application_status = input("(interview,rejected,offer,withdrew,applied) Status: ").strip().title()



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
    apps = get_all_applications()

    for app in apps:
        print(f"Company: {app[1]}\n"
              f"Position: {app[2]}\n"
              f"Date: {app[3]}\n"
              f"Status: {app[4]}\n")
        print("#############################")
    
     
        
    input("\nPress Enter >>")






def update_application():
    print("=== Update application status ===\n"
          "#################################")

    companies = get_companies()

    if not companies:
        print("No applications found.")
        return

    # DISPLAY COMPANIES
    print("\nCompanies:")
    for i, company in enumerate(companies, start=1):
        print(f"{i}. {company}")

    choice1 = input("\nSelect a company number (0 to cancel): ")
    

    if not choice1.isdigit():
        print("Invalid input.")
        return
    
    choice1 = int(choice1)

    if choice1 == 0:
        return

    if choice1 < 1 or choice1 > len(companies):
        print("Invalid company selection.")
        input("\nPress enter >>>")

    company = companies[choice1 - 1]

    # GET APPLICATIONS FOR THE COMPANY
    applications = get_applications_by_company(company)

    if not applications:
        print("No applications found for this company.")
        return

    if len(applications) == 1:
        selected = applications[0]
        print(f"\nFound one application: {selected[2]}")
    
    # More then one application at company
    else:
        print(f"\nApplications at {company}:")

        for i, app in enumerate(applications, start=1):
            print(f"{i}. {app[2]} - {app[4]}")

        choice2 = input("\nSelect an application (0 to cancel): ")


        if not choice2.isdigit():
            print("Invalid input.")
            return

        choice2 = int(choice2)

        if choice2 == 0:
            return

        if choice2 < 1 or choice2 > len(applications):
            print("Invalid selection.")
            return

        selected = applications[choice2 - 1]

    # GET APPLICATION ID
    application_id = selected[0]

    # CHOOSE THE FIELD
    fields = {
        "1": ("company", selected[1]),
        "2": ("position", selected[2]),
        "3": ("date", selected[3]),
        "4": ("status", selected[4])
    }

    print("\nWhat would you like to update?")
    print("1. Company")
    print("2. Position")
    print("3. Date")
    print("4. Status")
    print("5. Cancel")

    choice3 = input("\nChoose an option: ")

    if choice3 == "5":
        return

    if choice3 not in fields:
        print("Invalid selection.")
        return

    field, old_value = fields[choice3]

    # UPDATE SELECTED FIELD
    print(f"\nCurrent {field}: {old_value}")
    new_value = input(f"(interview,rejected,offer,withdrew,applied) Enter new {field}: ").strip()

    if not new_value:
        print("New value cannot be empty.")
        return

    updated = update_application_db(
        application_id, field, new_value
    )

    if updated:
        print("\nApplication updated successfully!")
        input("\nPress enter >>>")
    else:
        print("\nApplication could not be found.")





#SEARCH FOR SPEICIFIC APPILCATIONS
def search_applications():
    print("=== Search for applications ===\n"
          "###############################")
    
    company = input("Companys name: ")
    print("\n#############################")
    print("\n")

    results = search_for_applications(company)

    if len(results) == 0:
        print("No applications found.")


    else:
        for app in results:
            print(f"Company: {app[1]}\n"
                  f"Position: {app[2]}\n"
                  f"Date: {app[3]}\n"
                  f"Status: {app[4]}\n")
        print("#############################")
    
    input("Press enter >>")





#DELETE APPLICATIONS
def delete_application():
    print("=== Delete an application ===\n"
          "#############################\n")
    

    company = input("Companys name: ")
    position = input("Position: ")
    print("#############################\n")

    edgecase = remove_application_edgecase(company, position)
    if len(edgecase) >= 2:
        for case in edgecase:
            print(f"ID: {case[0]}\n"
                  f"Company: {case[1]}\n"
                  f"Position: {case[2]}\n"
                  f"Date: {case[3]}\n"
                  f"Status: {case[4]}\n")
            print("#############################\n")

        valid_ids = {case[0] for case in edgecase}
            
        application_id = input("Multiple applications found identify the exact unique ID: ").strip()

        if not application_id.isdecimal() or int(application_id) not in valid_ids:
            print("Wrong ID")
            input("\nPress enter >>>")
            return
        id = int(application_id)

    
        if confirmation():
            remove_application(application_id)
            print("Application Deleted")
        else:
            print("Deletion cancelled")
        
        input("\nPress enter >>")

    elif len(edgecase) == 1:
        if confirmation():
            apps = remove_application_edgecase(company, position)
            for app  in apps:
                remove_application(app[0])
            print("Application Deleted")
        else:
            print("Deletion cancelled")
        input("\nPress enter >>")
    
    else:
        print("No company found")
        input("\nPress enter >>")
    


