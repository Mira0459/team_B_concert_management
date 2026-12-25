import time

# ----------------------------- THUY ----------------------------------------------

start_time = time.perf_counter()
start_hour = 19
start_minute = 0

performers = [
    {
        "name": "SOOBIN HOANG SON",
        "songs": "Không Xi Nhê, Giá Như, Dancing in The Dark, Vinh Quang Đang Chờ Ta",
        "fee": "$50,000",
        "time": "22:00 - 22:55",
        22: "SOOBIN HOANG SON",
    },
    {
        "name": "7UPPERCUTS",
        "songs": "Yêu, Trốn Tìm, Bài Ca Con Gà, DOPAMINE",
        "fee": "$5,000",
        "time": "19:00 - 19:55",
        19: "7UPPERCUTS",
    },
    {
        "name": "PHUNG KHANH LINH",
        "songs": "Em Đau, Hôm Nay Tôi Buồn, Anh Là Thằng Tồi, Cảm Ơn Người Đã Thức Cùng Tôi",
        "fee": "$30,000",
        "time": "20:00 - 20:55",
        20: "PHUNG KHANH LINH",
    },
    {
        "name": "DAM VINH HUNG",
        "songs": "Xin Lỗi Tình Yêu, Bình Minh Sẽ Mang Em Đi, Tình Ơi Xin Ngủ Yên, Nếu Như Ta Chẳng Còn",
        "fee": "$40,000",
        "time": "21:00 - 21:45",
        21: "DAM VINH HUNG",
    }
]

stage_list = [
    {"Stage Name": "Main Stage",
     "Capacity": 25,
     "Location": "Outdoor Area",}
]

vendor_list = [ "main_crew", "snack&drinks", "merchandise"]

def check_timer(performers):
    elapsed = int(time.perf_counter() - start_time)
    total_seconds = start_minute * 60 + elapsed
    hours = start_hour + total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    
    print("\n========== CHECKING .... =========")
    time.sleep(1)
    print(f"\nCURRENT TIME:     [ {hours:02d}:{minutes:02d}:{seconds:02d} ]")
    
    singer_found = False
    for performer in performers:
        if hours in performer:
            print(f"PERFORMER:        [ {performer[hours]} ] is performing...")
            singer_found = True
            break
    if not singer_found:
        print("NO PERFORMANCE RIGHT NOW")
    
    print("\n========== RETURNING .... =========")
    time.sleep(1)

def start():
    print("========== STAGE MANAGEMENT ==========")
    print()
    print("1. View Stage Information")
    print("2. Update Stage Information")
    print("3. View Performance Schedule")
    print("4. Check Stage Attendance")
    print("T. Check Running Time & Performing Singer")
    print()
    print("0. Exit")
    print()
    print("======================================")
    return input("Select your option: ").strip().upper()

def view_stage_info(stage_list):
    count_stage = 0
    print("\n------------LIST OF STAGE-----------\n")
    for stage in stage_list:
        count_stage += 1
        print(f"------STAGE #{count_stage} ------")
        for key, value in stage.items():
            print(f"{key}: {value}")
        print("---------------------------------")

    if not stage_list:
        print("\n Sorry! No stage information available.\n")
        print("---------------------------------\n")
        return
        
def input_update_stage():
    print("========== UPDATE STAGE ==========")
    print()
    print("1. Add stage")
    print("2. Remove stage")
    print("0. Exit")
    print()
    print("======================================")
    return input("Select your option: ").strip().upper()

def update_stage (stage_list):
    while True:
        choice = input_update_stage()
        if choice == "1":
            print("----- ENTER STAGE INFORMATION -----")
            name_add = input("Stage Name: ").strip()
            location_add = input("Location: ").strip()
            try:
                capacity_add = int(input("Capacity: ").strip())
                added = add_stage(stage_list, name_add, capacity_add, location_add)
                if added is not None:
                    print("----- Add stage successfully ! ------")
            except (ValueError, TypeError) as exc:
                print(f"Failed to add stage: {exc}")
            break
        elif choice == "2":
            view_stage_info(stage_list)
            print("----- ENTER STAGE NAME TO REMOVE -----")
            name_rm = input("Name to remove: ").strip().lower()
            before = len(stage_list)
            remove_stage(stage_list, name_rm)
            if len(stage_list) < before:
                print("----- Remove stage successfully ! ------")
            else:
                print("----- Stage not found ! ------")
            view_stage_info(stage_list)
            break
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")
        
def add_stage(stage_list, name, capacity, location):
    new_stage = {"Stage Name": name, "Capacity": capacity, "Location": location}
        
    for stage in stage_list:
            
            if stage["Stage Name"] == name:
                raise ValueError("Stage already exist !")
            
    if not isinstance(name, str):
        raise TypeError("Invalid stage name!")

    elif not isinstance(capacity, int):
        raise TypeError("Capacity must be a number!")

    elif capacity <= 0:
        raise ValueError("Invalid stage capacity!")

    elif not isinstance(location, str):
        raise TypeError("Invalid stage location!")
    elif name.strip() == "" or capacity == "" or location.strip() == "":
        print("\nPlease fill out all important information!\n")
        return

    stage_list.append(new_stage)
    
    return stage_list

def remove_stage(stage_list, name):
    
    for stage in stage_list[:]:
    # create a shallow copy of the list, from the beginning to the end
        if stage["Stage Name"].strip().lower() == str(name).strip().lower():
            stage_list.remove(stage)
    
    if not stage_list:
        print("\n---------------------------------\n")
        print("\n Sorry! No stage information available.\n")
        print("---------------------------------\n")
        return

def view_perfom_schedule(performers):
    print("\n------------SCHEDULE-----------\n")
    for performer in performers:
        print(f"Name: {performer['name']}")
        print(f"Time: {performer['time']}")
        print("----------------------")
    
def stage_management(performers):
    while True:
            choice = start()
            
            # Delay 1s before execute function
            if choice in {"T", "1", "2", "3", "4"}:
                time.sleep(1)
            
            if choice == "T":
    
                check_timer(performers)
                
            elif choice == "1":
                view_stage_info(stage_list)
                
            elif choice == "2":
                update_stage(stage_list)
            
            elif choice == "3":
                view_perfom_schedule(performers)
              
            elif choice == "4":
                try:
                    attended, sold = count_ticket_sold_attend()
                    print(f"\nTickets Sold: {sold} | Attended: {attended}\n")
                except FileNotFoundError:
                    print("\nTicket file not found.\n")
                
            elif choice == "0":
                break
            else:
                print("\nInvalid option. Please try again.\n")
    
# ----------------------------- TON ----------------------------------------------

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
            print("PRICE: ", t[4])
            print("STATUS: VALID")
            print("WELCOME TO YEAR END FESTIVAL 2026!")
            print("=====================================")
            

            if allow_attended:
                if t[6].strip().upper() != "ATTENDED":
                    update_attended(ticket, seat)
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

            elif choice == "1":
                return vendor_management()

            elif choice == "2":
                if t[6].strip().upper() != "ATTENDED":
                    update_attended(ticket, seat)
                return enter_the_show()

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
            remaining = [ s for s in available_seats if s not in seat_sold]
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
                print("BOOKING CANCELLED. RETURNING TO MAIN MENU...")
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
                
                print("PAYMENT SUCCESSFUL!")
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
        
#----------------------------------  HOANG ------------------------------------------------------------------------------------------------------------

def extract_start_hour(time_str):
    try:
        start_part = str(time_str).split("-")[0].strip().replace(".", ":")
        hour = int(start_part.split(":")[0])
        return hour if 0 <= hour <= 23 else None
    except (ValueError, IndexError):
        return None

def view_lineup(performer_list):
    print("\n--- CURRENT LINEUP DETAILS ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP.")
        time.sleep(1.5)
        return

    for i, p in enumerate(performer_list, 1):
        print(f"\n{i}. ARTIST: {p['name']}")
        print(f"   SONGS : {p['songs']}")
        print(f"   FEE   : {p['fee']}")
        print(f"   TIME  : {p['time']}")
        print("-" * 40)

    print("======= RETURNING TO MENU .... ========")
    time.sleep(1)

def add_performer(performer_list):
    print("\n--- ADD NEW PERFORMER ---")
    name = input("ENTER ARTIST NAME: ").strip().upper()
    if not name:
        print("ARTIST NAME CANNOT BE EMPTY.")
        time.sleep(1.5)
        return

    songs = input("ENTER SONG LIST (separated by commas): ").strip()
    fee = input("ENTER CATCH/FEE (e.g., $5,000): ").strip()

    cleaned_fee = fee.replace("$", "").replace(",", "").strip()
    try:
        fee_value = float(cleaned_fee)
        if fee_value < 0:
            print("FEE CANNOT BE NEGATIVE.")
            time.sleep(1.5)
            return
    except ValueError:
        print("INVALID FEE FORMAT.")
        time.sleep(1.5)
        return

    perf_time = input("ENTER PERFORMANCE TIME (e.g., 20:00 - 20:55): ").strip()

    new_artist = {
        "name": name,
        "songs": songs,
        "fee": fee,
        "time": perf_time,
    }

    hour = extract_start_hour(perf_time)
    if hour is not None:
        new_artist[hour] = name

    performer_list.append(new_artist)
    print(f"SUCCESSFULLY ADDED {name} TO THE LINEUP.")
    time.sleep(1.5)

def select_performer_index(performer_list, prompt_text):
    for i, p in enumerate(performer_list, 1):
        print(f"{i}. {p['name']} ({p['time']})")

    try:
        idx = int(input(prompt_text)) - 1
        if 0 <= idx < len(performer_list):
            return idx
        print("INVALID INDEX!")
    except ValueError:
        print("PLEASE ENTER A VALID NUMBER.")
    return None

def remove_performer(performer_list):
    print("\n--- REMOVE PERFORMER ---")
    if not performer_list:
        print("NO PERFORMERS TO REMOVE.")
        time.sleep(1.5)
        return

    rem_idx = select_performer_index(performer_list, "ENTER THE NUMBER OF THE ARTIST TO REMOVE: ")
    if rem_idx is not None:
        removed = performer_list.pop(rem_idx)
        print(f"REMOVED {removed['name']} FROM THE LINEUP.")
    time.sleep(1.5)

def edit_performer(performer_list):
    print("\n--- EDIT PERFORMER INFORMATION ---")
    if not performer_list:
        print("NO PERFORMERS TO EDIT.")
        time.sleep(1.5)
        return

    edit_idx = select_performer_index(performer_list, "ENTER THE NUMBER OF THE ARTIST TO EDIT: ")
    if edit_idx is not None:
        artist = performer_list[edit_idx]
        old_hour = extract_start_hour(artist.get("time", ""))
        print(f"EDITING: {artist['name']}")

        new_name = input(f"NEW NAME [{artist['name']}]: ").strip().upper()
        if new_name:
            artist["name"] = new_name

        new_songs = input(f"NEW SONGS [{artist['songs']}]: ").strip()
        if new_songs:
            artist["songs"] = new_songs

        new_fee = input(f"NEW FEE [{artist['fee']}]: ").strip()
        if new_fee:
            cleaned_fee = new_fee.replace("$", "").replace(",", "").strip()
            try:
                fee_value = float(cleaned_fee)
                if fee_value < 0:
                    print("FEE CANNOT BE NEGATIVE. KEEPING OLD FEE.")
                else:
                    artist["fee"] = new_fee
            except ValueError:
                print("INVALID FEE FORMAT. KEEPING OLD FEE.")

        new_time = input(f"NEW TIME [{artist['time']}]: ").strip()
        if new_time:
            artist["time"] = new_time

        new_hour = extract_start_hour(artist.get("time", ""))
        if old_hour is not None and old_hour != new_hour:
            artist.pop(old_hour, None)
        if new_hour is not None:
            artist[new_hour] = artist["name"]

        print("PERFORMER INFORMATION UPDATED SUCCESSFULLY!")
    time.sleep(1.5)

def calculate_total_fee(performer_list):
    print("\n--- TOTAL LINEUP FEE ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP. TOTAL FEE: $0")
        time.sleep(1.5)
        return

    total = 0.0
    for p in performer_list:
        cleaned = str(p["fee"]).replace("$", "").replace(",", "").strip()
        try:
            total += float(cleaned)
        except ValueError:
            print(f"SKIPPING INVALID FEE FOR {p['name']}: {p['fee']}")

    if total.is_integer():
        print(f"TOTAL FEE FOR {len(performer_list)} PERFORMERS: ${int(total):,}")
    else:
        print(f"TOTAL FEE FOR {len(performer_list)} PERFORMERS: ${total:,.2f}")
    time.sleep(2)
    return total

def parse_start_time(time_str):
    try:
        start_part = str(time_str).split("-")[0].strip().replace(".", ":")
        parts = start_part.split(":")
        hour = int(parts[0])
        minute = int(parts[1]) if len(parts) > 1 else 0
        return (0, hour * 60 + minute)
    except (ValueError, IndexError):
        return (1, float("inf"))

def sort_lineup_by_time(performer_list):
    print("\n--- SORT LINEUP BY TIME ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP TO SORT.")
        time.sleep(1.5)
        return

    performer_list.sort(key=lambda p: parse_start_time(p.get("time", "")))
    print("LINEUP SORTED BY PERFORMANCE TIME SUCCESSFULLY!")
    view_lineup(performer_list)

def performer_management():
    while True:
        print("""
        ========== PERFORMER MANAGEMENT ==========
        1 - VIEW LINEUP DETAILS (Songs, Fee, Time)
        2 - ADD NEW PERFORMER
        3 - REMOVE PERFORMER
        4 - EDIT PERFORMER INFORMATION
        5 - CALCULATE TOTAL FEE
        6 - SORT LINEUP BY TIME
        7 - LOGOUT / RETURN TO MAIN MENU
        ==========================================
        """)

        staff_choice = input("SELECT STAFF OPTION: ").strip()
        if staff_choice == "1":
            view_lineup(performers)
        elif staff_choice == "2":
            add_performer(performers)
        elif staff_choice == "3":
            remove_performer(performers)
        elif staff_choice == "4":
            edit_performer(performers)
        elif staff_choice == "5":
            fee = calculate_total_fee(performers)
        elif staff_choice == "6":
            sort_lineup_by_time(performers)
        elif staff_choice == "7":
            print("LOGGING OUT FROM PERFORMER MANAGEMENT...")
            time.sleep(1)
            break
        else:
            print("INVALID OPTION! PLEASE CHOOSE FROM 1 TO 7.")
  
def staff(performers):
    print("\n========== STAFF LOGIN ==========")

    password = input("ENTER STAFF PASSWORD: ")

    if password != "tton-dangcaps1tg":
        print("\nACCESS DENIED!")
        return False

    print("\nACCESS GRANTED!")
    print("WELCOME TO STAFF MANAGEMENT SYSTEM")
    while True:
        print("""
                =============== STAFF ===================
                1 - STAGE MANAGER
                2 - PERFORMER MANAGER
                0 - RETURN TO MAIN MENU
                ==========================================
                """)
        staff_choice = input("SELECT STAFF OPTION: ").strip()
        
        if staff_choice == "1":
            stage_management(performers)
        elif staff_choice == "2":
            performer_management()
        elif staff_choice == "0":
            return True 
        else:
            print("\nINVALID OPTION. PLEASE TRY AGAIN.\n")
        
#-----------------------------  LOC ------------------------------------------------------------------------------------------------------------
def menu (main_crew, snack_drinks, merch,all_product,cart): # show the menu 
 
    while True:   
        print("""
            ========================================
                            MENU
            ========================================
            1. Main Crew
            2. Snacks & Drinks
            3. Merchandise
            4. View your cart
            0. Go outside
            ========================================
                                                        
                  """) 
        choice = input("Select an option: ")
        
        if choice == "1":
            main_crew_menu(main_crew, cart)
        elif choice == "2":
            snack_drink_menu(snack_drinks,cart)
        elif choice == "3":
            merchandise(merch, cart)
        elif choice == "4":
            view_cart(cart, all_product)
        elif choice == "0":
            break
        else:
            print("Not Exist.")    
       
def food_data():
    main_crew = {
        "Pizza": {"Price": 5, "Quantity": 50},
        "Salad": {"Price": 3, "Quantity": 50}
    }

    snack_drinks = {
        "Chips": {"Price": 2.5, "Quantity": 50},
        "Fresh-fruit": {"Price": 2, "Quantity": 50},
        "Coffee/tea": {"Price": 3, "Quantity": 50}
    }

    merch = {
        "Bag": {"Price": 1.2, "Quantity": 50},
        "T-Shirt": {"Price": 8, "Quantity": 50},
        "Cap": {"Price": 10, "Quantity": 50}
    }

    return main_crew, snack_drinks, merch

def snack_drink_menu(snack_drinks, cart): #show the product and information about snack and drink
    chips = snack_drinks["Chips"]
    fruit = snack_drinks["Fresh-fruit"]
    drinks = snack_drinks["Coffee/tea"]
    while True:
        print(f"""
            ================ SNACKS & DRINKS MENU ================
    
            1. Chips                - {chips["Price"]}$
            2. Fresh fruit          - {fruit["Price"]}$
            3. Coffee /  Tea        - {drinks["Price"]}$  
            4. Exit  
    
            =================================================
            """)
        choice = input("Choose the number: ")
        if choice == "1":
            data = chips
            product_name = "Chips"  
        elif choice == "2":
            data = fruit 
            product_name = "Fresh-fruit"
        elif choice == "3":
            data = drinks
            product_name = "Coffee/tea"
        elif choice == "4":
            print("\nReturning to Main Menu...\n")
            time.sleep(1)
            return
        else:
            print("Invalid data! Please try again")
            continue
            
        check_quantity(data,product_name,cart)

def merchandise(merch, cart):  #show the prouct
    bag = merch["Bag"]
    shirt = merch["T-Shirt"]
    cap = merch["Cap"]
   
    while True:
        print(f"""
                ================ MERCHANDISE MENU ================
        
                1. Bag      - {bag["Price"]}$
                2. T-Shirt  - {shirt["Price"]}$
                3. Cap      - {cap["Price"]}$  
                4. Exit  
        
                =================================================
                """)
        
        choice = input ("Hi! What's merchandise you would like to buy? : ")
    
        if choice == "1":
            data = bag 
            product_name = "Bag"      
        elif choice == "2":
            data = shirt
            product_name = "T-Shirt"
        elif choice == "3":
            data = cap
            product_name = "Cap"
        elif choice == "4": 
            print("\nReturning to Main Menu...\n") 
            time.sleep(1)  
            return
        else:
            print("Invalid data! Please try again")
            continue
            
        check_quantity(data,product_name,cart)
  
def main_crew_menu(main_crew,cart): #show the main
    pizza = main_crew["Pizza"]
    salad = main_crew["Salad"]
    while True:
        print(f"""
        ================ MAIN CREW MENU ================

        1. Pizza       - {pizza["Price"]}$
        2. Salad       - {salad["Price"]}$
        3. Exit

        =================================================
        """)
        choice = input ("Hi! What would you like today? : ")
        
        if choice == "1":
            data = pizza 
            product_name = "Pizza"    
        elif choice == "2":
            data = salad  
            product_name = "Salad"
        elif choice == "3":
            print("\nReturning to Main Menu...\n")
            time.sleep(1)
            return
        else:
            print("Invalid data! Please try again")
            continue
        
        check_quantity(data, product_name, cart) 
  
def check_quantity(product, product_name,cart):
    print(f"\nProduct: {product_name}")
    print(f"Price: {product['Price']} $")
    print(f"Available quantity: {product['Quantity']}")
    if product["Quantity"] <= 0:
        print("\nSorry, this product is out of stock!")
        return

    while True:
        try:
            amount = int(input("How many would you like to buy: "))
            if amount <= 0:
                print("Invalid amount!")
                continue
            if amount > product["Quantity"]:
                print("Sorry, we don't have enough stock...")
                continue

            product["Quantity"] -= amount
            name = product_name

            if name in cart:
                cart[name]["Quantity"] += amount
            else:
                cart[name] = {
                    "Price": product["Price"],
                    "Quantity": amount
                }

            print("\nProduct added to cart! Returning to menu...\n")
            time.sleep(1)
            break
        except ValueError:
            print("Please enter a valid number.")

sales = {}
def checkout(cart,sales):

    if not cart:
        print("Your cart is empty!")
        return

    confirm = input("Confirm payment? (Y/N): ").upper()

    if confirm == "Y":

        while True:
            print("""
            ======== PAYMENT METHOD ========
            1. Cash
            2. Card
            3. Cancel payment
            =================================
            """)

            payment = input("Choose payment method: ")

            if payment == "1":
                method = "Cash"
                break

            elif payment == "2":
                method = "Card"
                break

            elif payment == "3":
                print("Payment cancelled.")
                return

            else:
                print("Invalid choice!")

        # Print receipt
        print("\n")
        print("=" * 45)
        print("              PAYMENT RECEIPT")
        print("=" * 45)
        print(f"Payment method: {method}")
        print("-" * 45)
        print(f"{'Product':<18}{'Qty':<8}{'Price':<10}")
        print("-" * 45)

        total = 0

        for name, item in cart.items():

            price = item["Price"]
            quantity = item["Quantity"]
            subtotal = price * quantity

            print(f"{name:<18}{quantity:<8}{price:<10}")
            total += subtotal
            
            # Update sales's data
            if name not in sales:
                sales[name] = {"quantity": 0, "sale": 0}
                
            sales[name]["quantity"] += quantity
            sales[name]["sale"] += subtotal
            
        print("-" * 45)
        print(f"TOTAL PAYMENT: ${total: .2f}")
        print("=" * 45)
        print("       THANK YOU FOR YOUR PURCHASE!")
        print("=" * 45)

        print("Payment successful!")

        store_sales_data(sales)
        cart.clear()

    elif confirm == "N":
        print("Payment cancelled.")

    else:
        print("Invalid choice!")
  
def view_cart(cart, all_product):

    if not cart:
        print("Your cart is empty!")
        return

    total = 0

    print("\n========== YOUR CART ==========")

    for products, item in cart.items():

        price = item["Price"]
        quantity = item["Quantity"]
        subtotal = price * quantity

        print(f"\nProduct: {products}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price} $")
        print(f"Subtotal: {subtotal} $")

        total += subtotal

    print("-----------------------------")
    print(f"TOTAL: {total} $")
    print("=============================")

    while True:
        print("""
        1. Pay now
        2. Keep shopping
        3. Clear cart
        """)

        choice = input("Choose your option: ")

        if choice == "1":
            checkout(cart,sales)
            return

        elif choice == "2":
            print("Returning to shopping...")
            return
        
        elif choice == "3":
            for name, item in cart.items():
                for category in all_product:
                    if name in category:
                        category[name]["Quantity"] += item["Quantity"]
                        break

            cart.clear()
            print("Cart cleared! Stock restored.")
            return

        else:
            print("Invalid choice!")
                       
vendor_stock = food_data()

def load_sales_data(filepath="vendor.txt"):
    loaded = {}
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                parts = [p.strip() for p in line.strip().split("|")]
                if len(parts) >= 3:
                    name = parts[0]
                    qty = int(parts[1])
                    sale = float(parts[2].replace("$", "").replace(",", ""))
                    loaded[name] = {"quantity": qty, "sale": sale}
    except FileNotFoundError:
        pass
    return loaded


def store_sales_data(sales, filepath="vendor.txt"):
    merged = load_sales_data(filepath)
    for product, info in sales.items():
        if product not in merged:
            merged[product] = {"quantity": 0, "sale": 0.0}
        merged[product]["quantity"] += int(info["quantity"])
        merged[product]["sale"] += float(info["sale"])

    with open(filepath, "w", encoding="utf-8") as file:
        for product, info in merged.items():
            file.write(f"{product} | {info['quantity']} | ${info['sale']:.2f}\n")

    sales.clear()
    sales.update(merged)


def vendor_management():
    all_product = vendor_stock
    main_crew, snack_drinks, merch = all_product

    cart = {}
    while True:
        print("""
                ==================== WELCOME TO VENDOR ======================
                -------------------------------------------------------------
                | 1. MENU | 2. Your Cart | 3. Enter the show | 0. MAIN MENU |
                -------------------------------------------------------------
                =============================================================
                  """)

        choice = input("Select your choice: ").strip()

        if choice == "1":
            menu(main_crew, snack_drinks, merch, all_product, cart)
        elif choice == "2":
            view_cart(cart, all_product)
        elif choice == "3":
            if len(cart) > 0:
                print("Please complete payment before leaving.... Thank you !")
            else:
                signal = check_ticket(allow_attended=True)
                if signal == "VERIFIED":
                    return enter_the_show()
        elif choice == "0":
            return "MAIN"
                    
#------------------------Additional Features ( THUY )------------------------------------------------------------------------------------------------
def enter_the_show():
    while True:
        print("""
                                        WELCOME TO
        
                                ♫★YEAR END FESTIVAL 2026★♫
                                    CIS COMPANY © 2026
        """)
        
        print()
        print("    |                    |                      |                  |                     |")
        print("    |    1 - SCHEDULE    | 2 - WHO IS           |    3 - VENDOR    |    4 - MAIN MENU    |")
        print("    |                    |     PERFORMING...?   |                  |                     |")
        
        print()
        
        choice = input("Hi dear ~ What can we help you?: ").upper()
        
        if choice == "1":
            view_lineup(performers)
        elif choice == "2":
            check_timer(performers)
        elif choice == "3":
            return vendor_management()
        elif choice == "4":
            return "MAIN"
        else:
            print("INVALID OPTION. PLEASE TRY AGAIN.")
            
def performers_fee(performer_list):
    total = 0.0
    for p in performer_list:
        cleaned = str(p["fee"]).replace("$", "").replace(",", "").strip()
        try:
            total += float(cleaned)
        except ValueError:
            print(f"SKIPPING INVALID FEE FOR {p['name']}: {p['fee']}")
    return total

def calculate_total_sales():
    try:
        total_vendor_sales = 0.0
        total_ticket_sales = 0.0

        with open("vendor.txt", "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                data = [item.strip() for item in line.strip().split("|")]
                if len(data) < 3:
                    continue
                try:
                    sale = float(data[-1].replace("$", "").replace(",", ""))
                    total_vendor_sales += sale
                except ValueError:
                    continue

        with open("tickets.txt", "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                data = [item.strip() for item in line.strip().split("|")]
                if len(data) < 7 or data[5].upper() != "PAID":
                    continue
                try:
                    sale = float(data[4].replace("$", "").replace(",", ""))
                    total_ticket_sales += sale
                except ValueError:
                    continue

        return total_ticket_sales, total_vendor_sales

    except FileNotFoundError:
        raise FileNotFoundError("File not found!")

def count_ticket_sold_attend():
    try:
        count_sold = 0
        count_attended = 0

        with open("tickets.txt", "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                data = [item.strip() for item in line.strip().split("|")]

                if len(data) == 7 and data[5].upper() == "PAID":
                    count_sold += 1
                if len(data) == 7 and data[-1].upper() == "ATTENDED":
                    count_attended += 1

        return count_attended, count_sold

    except FileNotFoundError:
        raise FileNotFoundError("Ticket file not found!")


def dash_board(total_ticket_sales, total_vendor_sales,count_attended, 
               count_sold, performers, stage_list, vendor_list ):
    
    fee = performers_fee(performers)
    total_venue = (total_ticket_sales + total_vendor_sales) - fee

    print("-" * 40)

    print("       FINANCIAL OVERVIEW")
    print(f"Ticket Sales       : ${total_ticket_sales:,.2f}")
    print(f"Vendor Sales       : ${total_vendor_sales:,.2f}")
    print(f"Performer Fees     : ${fee:,.2f}")
    print(f"NET REVENUE        : ${total_venue:,.2f}")

    print("\n       TICKET OVERVIEW")
    print(f"Tickets Sold       : {count_sold}")
    print(f"People Attended    : {count_attended}")

    print("\n       CONCERT OVERVIEW")
    print(f"Total Performers   : {len(performers)}")
    print(f"Total Stages       : {len(stage_list)}")
    print(f"Total Vendors      : {len(vendor_list)}")

    print("-" * 40)
        
    return


#-------------------------------------------------------------------------------------------------
def main():
    while True:
        main_menu()
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
        if choice == "1":
            check_ticket(allow_attended=False)
        elif choice == "2":
            get_ticket()
            
        elif choice == "3":
            vendor_management()
               
        elif choice == "4":
            staff(performers)
            
        elif choice == "5":
            print("\n===== ENTER THE SHOW =====")
            print("PLEASE VERIFY YOUR TICKET FIRST.")

            signal = check_ticket(allow_attended=True)

            if signal == "VERIFIED":
                enter_the_show()
            
        elif choice == "0":
            try:
                total_ticket_sales, total_vendor_sales = calculate_total_sales()
            except FileNotFoundError:
                total_ticket_sales, total_vendor_sales = 0.0, 0.0

            try:
                count_attended, count_sold = count_ticket_sold_attend()
            except FileNotFoundError:
                count_attended, count_sold = 0, 0
            
            dash_board(total_ticket_sales,
                       total_vendor_sales,
                       count_attended, 
                        count_sold,
                        performers,
                        stage_list,
                        vendor_list )
            break
        else:

            print("\nINVALID OPTION. PLEASE TRY AGAIN.\n")
        
     
if __name__ == "__main__":
    main()