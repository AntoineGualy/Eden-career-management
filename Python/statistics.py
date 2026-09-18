




# VIEW STATISTICS 
def view_statistics(submitted_applications_list):
    print("=== View application statistics ===\n"
          "#############################")

    interview = 0
    rejection = 0
    offer = 0
    withdraw = 0

    # GOES TROUGH EACH APPLICATION STATUS
    for ap in  submitted_applications_list:
        status = ap["Status"].lower()

        if status == "interview":
            interview += 1

        elif status == "rejected":
            rejection += 1

        elif status == "offer":
            offer += 1

        elif status == "withdrew":
            withdraw += 1
            
    
        # BECASUE YOU CAN NOT DIVIDE BY 0 
    if len(submitted_applications_list) == 0:
        interview_rate =  0
    else:
        interview_rate = (interview/len(submitted_applications_list))* 100
        

    print(f"Total Applications:{len(submitted_applications_list)} \n"
          f"\n"
          f"Interview: {interview}\n"
          f"Rejected: {rejection}\n"
          f"Offer: {offer}\n"
          f"Withdrawn: {withdraw}\n"
          f"Interview rate: {interview_rate}%")
    input("\nPress enter >>")
    