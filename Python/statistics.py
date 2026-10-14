from database import (
    statistics
)




# VIEW STATISTICS 
def view_statistics(submitted_applications_list):
    print("=== View application statistics ===\n"
          "#############################")
    
    stats = statistics()

    interview = 0
    rejection = 0
    offer = 0
    withdraw = 0

    # GOES TROUGH EACH APPLICATION STATUS
    for s in  stats:
        st = s[0].lower()

        if st == "interview":
            interview += 1

        elif st == "rejected":
            rejection += 1

        elif st == "offer":
            offer += 1

        elif st == "withdrew":
            withdraw += 1
            
    
        # BECASUE YOU CAN NOT DIVIDE BY 0 
    if len(stats) == 0:
        interview_rate =  0
    else:
        interview_rate = (interview/len(stats))* 100
        

    print(f"Total Applications:{len(stats)} \n"
          f"\n"
          f"Interview: {interview}\n"
          f"Rejected: {rejection}\n"
          f"Offer: {offer}\n"
          f"Withdrawn: {withdraw}\n"
          f"Interview rate: {interview_rate}%")
    input("\nPress enter >>")
    