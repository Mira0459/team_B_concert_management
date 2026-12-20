import time


def main_menu():
    print("""
                                  WELCOME TO
    
                            ♫★YEAR END FESTIVAL 2026★♫
                                CIS COMPANY © 2026
    """)
    print("         SOOBIN HOANG SON - 7UPPERCUTS - PHUNG KHANH LINH - DAM VINH HUNG")
    print("""
                             ------------------------------
    
                        30 DEC 2026 | START FROM 19.00 - 23.00
    
                        NONE STADIUM 123 ANYWHERE ST., ABC CITY
    
    """)
    print("    |                    |                      |                  |")
    print("    |  1 - CHECK TICKET  |  2 - GET TICKET NOW  |    3 - VENDOR    |")
    print("    |                    |                      |                  |")
    print("    |                    |                      |                  |")
    print("    |     4 - STAFF      |  5 - ENTER THE SHOW  |     0 - END      |")
    print("    |                    |                      |                  |")
        
    print()
    
def check_ticket(allow_attended=False):
    
    print("\n========== CHECK TICKET ==========")

    ticket = input("ENTER TICKET ID: ").upper().strip()
    seat = input("ENTER SEAT NUMBER: ").strip().upper()
    
    print("\nCHECKING TICKET...")
    time.sleep(2)

    tickets = load_ticket ()
    
    
    for t in tickets:
        if t[0].strip().upper() == ticket and t[2].strip().upper() == seat and t[5].strip().upper() == "PAID":
            
            print("\n========== TICKET VERIFIED ==========")
            print("TICKET ID:", t[0])
            print("NAME:", t[1])
            print("SEAT:", t[2])
            print("TICKET TYPE:", t[3])
            print("PRICE: $", t[4])
            print("STATUS: VALID")
            print("WELCOME TO YEAR END FESTIVAL 2026!")
            print("=====================================")
            

            if t[6].strip().upper() != "ATTENDED":
                update_attended(ticket, seat)
                
            if allow_attended:
                time.sleep(1)
                return "VERIFIED"

            print("""
==============================================================
                WHAT WOULD YOU LIKE TO DO?
==============================================================

    [ 1 ]  GO TO VENDOR
            Explore food, drinks & merchandise

    [ 2 ]  ENTER THE SHOW
            Enjoy the Year End Festival 2026

    [ 0 ]  RETURN TO MAIN MENU
            Back to the main screen

==============================================================
""")


            choice = input("Select an option: ").strip()

            if choice == "0":
                return "MAIN"

            else:
                print("INVALID OPTION!")
                return "MAIN"

    print("\nINVALID TICKET!")
    print("TICKET ID OR SEAT NUMBER DOES NOT MATCH.")
    print("TICKET NOT FOUND IN DATABASE.")
    print("RETURNING TO MAIN MENU...")
    
    time.sleep(2)

def get_ticket():
    
    available_seats = [
                    "A1", "A2", "A3", "A4", "A5",
                    "B1", "B2", "B3", "B4", "B5",
                    "C1", "C2", "C3", "C4", "C5"
                ]

    tickets = load_ticket()

    sold_seat = []

    for t in tickets:
        if t[5].strip().upper() == "PAID":
            sold_seat.append(t[2].strip().upper())
            
    if len(sold_seat) >= len(available_seats):
        print("\n==============================================================\n")
        print("             SOLD OUT! ALL SEATS ARE FULLY BOOKED.")
        print("\n==============================================================\n")
        print("RETURNING TO MAIN MENU...")
        time.sleep(2)
        return

    print("GET TICKET NOW")

    name = input("ENTER YOUR NAME: ").upper()

    print("""
==============================================================

                    TICKET PRIVILEGES

--------------------------------------------------------------

VIP - Very Important Person
• Exclusive event access card provided by the organizer.
• Receive 20 bonus points upon registration.

FAN - Festival Fan
• Official event access card provided by the organizer.
• Receive 5 bonus points upon registration.

FUN - Festival Explorer
• Official event access card provided by the organizer.
• Receive a 5% discount voucher on your first purchase at any
  participating vendor.

==============================================================
""")
    
    display_seats()

    while True:
        seat = input("Input Your Comfort Seat: ").strip().upper()

        if seat not in available_seats:
            print("\nINVALID SEAT! PLEASE SELECT AGAIN.")
            continue

        tickets = load_ticket()

        seat_sold = [
            t[2].strip().upper()
            for t in tickets
            if t[5].strip().upper() == "PAID"
        ]

        if seat in seat_sold:
            remaining = [s for s in available_seats if s not in seat_sold]
            print("\n==============================================================")
            print("\n                     SEAT UNAVAILABLE\n")
            print("==============================================================\n")
            print(f"SORRY! SEAT [{seat}] HAS ALREADY BEEN SOLD.")
            print(f"REMAINING AVAILABLE SEATS ({len(remaining)} left):")
            print(", ".join(remaining))
            print(" ")
            print("==============================================================\n")
            
            retry = (input("DO YOU WANT TO CHOOSE ANOTHER SEAT? (Y/N): ").strip().upper())
            print("\n")
            if retry == "Y":
                display_seats()
                continue
            else:
                print(print("BOOKING CANCELLED. RETURNING TO MAIN MENU..."))
                time.sleep(2)
                return
        break

    if seat in available_seats:
        if seat.startswith("A"):
            price = 99
            ticket_type = "VIP"
            
        elif seat.startswith("B"):
            price = 69
            ticket_type = "FAN"
            
        else:
            price = 49
            ticket_type = "FUN"
            
        print("\n========== CONFIRM YOUR SEAT ==========")
        print("NAME:", name)
        print("SEAT:", seat)
        print("TICKET TYPE:", ticket_type)
        print("PRICE: $", price)
        print("=======================================")
        
        confirm = input("CONFIRM YOUR SEAT? (Y/N): ").strip().upper()
        payment_success = False
        
        if confirm == "Y":
            print("\n========== PAYMENT METHOD ==========")
            print("1 - CASH")
            print("2 - CARD")
            print("====================================")
            
            payment = input("SELECT PAYMENT METHOD: ").strip().upper()
            
            if payment == "1":
                print("\n========== CASH PAYMENT ==========")
                print("TOTAL PRICE: $", price)
                
                try:
                    cash = float(input("ENTER CASH RECEIVED: $"))
                except ValueError:
                    print("INVALID CASH AMOUNT!")
                    return

                if cash < price:
                    print("\nINSUFFICIENT CASH!")
                    print("YOU STILL NEED: $", price - cash)
                    print("RETURNING TO MAIN MENU...")
                    time.sleep(2)
                    return

                change = cash - price

                print("\nPAYMENT SUCCESSFUL!")
                print("CASH RECEIVED: $", cash)
                print("TOTAL PRICE: $", price)
                print("YOUR CHANGE: $", change)

                payment_method = "CASH"
                payment_status = "PAID"
                payment_success = True
            
            elif payment == "2":
                
                print("\n========== CARD PAYMENT ==========")

                card_number = input("ENTER 8-DIGIT CARD NUMBER: ")

                if not card_number.isdigit() or len(card_number) != 8:
                    print("INVALID CARD NUMBER!")
                    print("RETURNING TO MAIN MENU...")
                    time.sleep(2)
                    return
                    
                card_name = input("ENTER NAME ON CARD: ").strip().upper()

                if card_name.upper() != name.strip().upper():
                    print("CARDHOLDER NAME DOES NOT MATCH TICKET NAME!")
                    print("PAYMENT FAILED.")
                    time.sleep(2)
                    return
                
                print("PAYMENT SUCCESFUL!")
                time.sleep(2)

                payment_method = "CARD"
                payment_status = "PAID"
                payment_success = True

            else:
                print("INVALID PAYMENT METHOD!")
                return
                    
        elif confirm == "N":
            
            print("SEAT SELECTION CANCELLED.")
            
        else:
            
            print("INVALID CONFIRMATION.")
            
        if payment_success:
        
            ticket_id = f"CIS1702{seat}"

            save_ticket(ticket_id, name, seat, ticket_type, price)

            print("\n========== TICKET PURCHASED ==========")
            print("TICKET ID:", ticket_id)
            print("NAME:", name)
            print("SEAT:", seat)
            print("TICKET TYPE:", ticket_type)
            print("PRICE: $", price)
            print("PAYMENT METHOD:", payment_method)
            print("PAYMENT STATUS:", payment_status)
            print("======================================")
        
def save_ticket (ticket_id, name, seat, ticket_type, price):
    
    with open("tickets.txt", "a") as file:
        
        file.write(f"{ticket_id} | {name} | {seat} | {ticket_type} | ${price} | PAID | NOT ATTENDED\n")
        
def load_ticket():
    
    tickets = []
    
    try:
        with open("tickets.txt", "r") as file:
            for line in file:
                data = [item.strip() for item in line.strip().split("|")]
                if len(data) == 7:
                    tickets.append(data)
    except FileNotFoundError:
        pass

    return tickets

def update_attended(ticket_id, seat, new_status="ATTENDED"):
    tickets = load_ticket()
    updated = False

    for t in tickets:
        if (t[0].strip().upper() == ticket_id.strip().upper()
            and t[2].strip().upper() == seat.strip().upper()
            and t[5].strip().upper() == "PAID"):

            t[6] = new_status
            updated = True
            break

    if updated:
        update_ticket_file(tickets)
        
    
def update_ticket_file(tickets):
    with open("tickets.txt", "w") as file:
        for t in tickets:
            file.write(" | ".join(t) + "\n")
            
def display_seats():
    
    available_seats = [
                    "A1", "A2", "A3", "A4", "A5",
                    "B1", "B2", "B3", "B4", "B5",
                    "C1", "C2", "C3", "C4", "C5"
                ]
    
    tickets = load_ticket()
    
    sold_seat = []
    
    for t in tickets:
        if t[5].strip().upper() == "PAID":
            sold_seat.append(t[2].strip().upper())
            
    print("                     SEAT AVAILABILITY                     ")
    print("\n--------------------------------------------------------------\n")
    

    for row in ["A", "B", "C"]:
        
        if row == "A":
            ticket_type = "VIP"
        elif row == "B":
            ticket_type = "FAN"
        else:
            ticket_type = "FUN"

        seat_line = row + " (" + ticket_type + "): "

        for i in range(1, 6):
            seat = row + str(i)

            if seat in sold_seat:
                seat_line += "[XX] "
            else:
                seat_line += f"[{seat}] "

        print(seat_line.center(62))

        print()
    print("--------------------------------------------------------------\n")
    print("              [A1] = AVAILABLE     [XX] = SOLD\n")
    print("==============================================================\n")
    
def main():
    while True:
        main_menu()
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
        if choice == "1":
            check_ticket(allow_attended=False)
        elif choice == "2":
            get_ticket()
        else:

            print("\nINVALID OPTION. PLEASE TRY AGAIN.\n")
        
     
if __name__ == "__main__":
    main()