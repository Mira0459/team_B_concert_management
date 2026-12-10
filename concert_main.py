import time
import uuid

# ----------------------------- THUY ----------------------------------------------

start_time = time.perf_counter()
start_hour = 19
start_minute = 0

performers = [
    {
        "name": "SOOBIN HOANG SON",
        "songs": "Không Xi Nhê, Giá Như, Dancing in The Dark, Vinh Quang Đang Chờ Ta",
        "fee": "$50,000",
        "time": "22:00 - 22:55"
    },
    {
        "name": "7UPPERCUTS",
        "songs": "Yêu, Trốn Tìm, Bài Ca Con Gà, DOPAMINE",
        "fee": "$5,000",
        "time": "19:00 - 19:55"
    },
    {
        "name": "PHUNG KHANH LINH",
        "songs": "Em Đau, Hôm Nay Tôi Buồn, Anh Là Thằng Tồi, Cảm Ơn Người Đã Thức Cùng Tôi",
        "fee": "$30,000",
        "time": "20:00 - 20:55"
    },
    {
        "name": "DAM VINH HUNG",
        "songs": "Xin Lỗi Tình Yêu, Bình Minh Sẽ Mang Em Đi, Tình Ơi Xin Ngủ Yên, Nếu Như Ta Chẳng Còn",
        "fee": "$40,000",
        "time": "21:00 - 21:45"
    }
]


def check_timer(performer):
    elapsed = int(time.perf_counter() - start_time)
    total_seconds = start_minute * 60 + elapsed
    hours = start_hour + total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    print(f"\nCurrent running time: {hours:02d}:{minutes:02d}:{seconds:02d}")
    print(f"Singer {performer[minutes]} is performing...\n")

def start():
    print("========== STAGE MANAGEMENT ==========")
    print()
    print("1. View Stage Information")
    print("2. Update Stage Information")
    print("3. View Performance Schedule")
    print("4. Assign Performer")
    print("5. Check Stage Availability")
    print("T. Check Running Time & Performing Singer")
    print()
    print("0. Exit")
    print()
    print("======================================")
    return input("Select your option: ").strip().upper()

def view_stage_info():
    print("\n------------STAGE INFORMATION-----------\n")
    with open("stage_info.txt", "r") as file:
        stage_info = file.read()
    print(stage_info)
    print("\n----------------------------------------\n")

def update_stage_info():
    print("\n------------UPDATE INFORMATION-----------\n")
    with open("stage_info.txt", "r") as file:
        stage_info = file.readlines()

    new_capacity = int(input("Enter new capacity: "))

    with open("stage_info.txt", "w") as file:
        for each_info in stage_info:
            if each_info.startswith("Capacity:"):
                file.write(f"Capacity: {new_capacity}\n")
            else:
                file.write(each_info)
    print("\n----------------------------------------\n")

def view_perfom_schedule():
    print("\n------------SCHEDULE-----------\n")
    with open("singer.txt", "r") as file:
        schedule = file.read()
    print(schedule)
    print("\n-------------------------------\n")
    
def get_perform_dict ():

    performer = {}
    with open ("scan_singer.txt") as file:
        for line in file:
            ( key , val ) = line.split()
            performer[int(key)] = val
    return performer

def stage_management():
    while True:
            choice = start()
            
            # Delay 1s before execute function
            if choice in {"T", "1", "2", "3"}:
                time.sleep(1)
            
            if choice == "T":
                performer = get_perform_dict()
                check_timer(performer)
                
            elif choice == "1":
                view_stage_info()
            elif choice == "2":
                update_stage_info()
                view_stage_info()
            elif choice == "3":
                view_perfom_schedule()
            elif choice == "0":
                break
            else:
                print("\nInvalid option. Please try again.\n")
    
# ----------------------------- THUY ----------------------------------------------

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
    print("    |                    |                      |                   |")
    print("    |  1 - CHECK TICKET  |  2 - GET TICKET NOW  |     3 - STAFF     |")
    print("    |                    |                      |                   |")
        
    print()
    
def check_ticket():
    
    available_seats = [
            "A1", "A2", "A3", "A4", "A5",
            "B1", "B2", "B3", "B4", "B5",
            "C1", "C2", "C3", "C4", "C5"
        ]
    
    print("\n========== CHECK TICKET ==========")

    ticket = input("ENTER TICKET ID: ").upper()
    seat = input("ENTER SEAT NUMBER: ").upper()
    
    print("\nCHECKING TICKET...")
    time.sleep(2)

    tickets = load_ticket ()
    
    for t in tickets:
        if t[0].strip() == ticket and t[2].strip() == seat and t[5].strip() == "PAID":

            print("\n========== TICKET VERIFIED ==========")
            print("TICKET ID:", t[0])
            print("NAME:", t[1])
            print("SEAT:", t[2])
            print("TICKET TYPE:", t[3])
            print("PRICE: $", t[4])
            print("STATUS: VALID")
            print("WELCOME TO YEAR END FESTIVAL 2026!")
            print("=====================================")
            return

    print("\nINVALID TICKET!")
    print("TICKET ID OR SEAT NUMBER DOES NOT MATCH.")
    print("TICKET NOT FOUND IN DATABASE.")
    print("RETURNING TO MAIN MENU...")
    time.sleep(2)

def get_ticket():

    print("GET TICKET NOW")

    name = input("ENTER YOUR NAME: ").upper()
    print("""==============================================================
            
    ---------------------------SEAT MAP---------------------------

                        STAGE

    VVIP ( $99 )     A1   A2   A3   A4   A5       
    FAN  ( $69 )     B1   B2   B3   B4   B5       
    FUN  ( $49 )     C1   C2   C3   C4   C5       
                                                    

    ----------------------- TICKET PRIVILEGES --------------------

    VVIP - Very Important Person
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
    
    available_seats = [
        {"A1": "A"}, {"A2": "A"}, {"A3": "A"}, {"A4": "A"}, {"A5": "A"},
        {"B1", "A"}, {"B2", "A"}, {"B3", "A"}, {"B4", "A"}, {"B5", "A"},
        {"C1", "A"}, {"C2", "A"}, {"C3", "A"}, {"C4", "A"}, {"C5", "A"}
    ]
    
    tickets = load_ticket()

    while True:
        seat = input("Input Your Comfort Seat: ").strip().upper()

        if seat not in available_seats:
            print("\nINVALID SEAT! PLEASE SELECT AGAIN.")
            continue

        tickets = load_ticket()

        seat_sold = False

        for t in tickets:
            if t[2].strip().upper() == seat:
                seat_sold = True
                break

        if seat_sold:
            print("\nSORRY! THIS SEAT HAS ALREADY BEEN SOLD.")
            print("PLEASE CHOOSE ANOTHER SEAT.")
            continue
        break

    if seat in available_seats:
        if seat.startswith("A"):
            price = 99
            ticket_type = "VVIP"
            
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
        
        confirm = input("CONFIRM YOUR SEAT? (Y/N): ").upper()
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
        
        file.write(f"{ticket_id} | {name} | {seat} | {ticket_type} | {price} | PAID\n")
        
def load_ticket():
    
    tickets = []
    
    try:
        with open("tickets.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")
                if len(data) == 6:
                    tickets.append(data)
    except FileNotFoundError:
        pass
    return tickets
        
#----------------------------------------------------------------------------------------------------------------------------------------------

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

    time.sleep(2)


def add_performer(performer_list):
    print("\n--- ADD NEW PERFORMER ---")
    name = input("ENTER ARTIST NAME: ").upper()
    songs = input("ENTER SONG LIST (separated by commas): ")
    fee = input("ENTER CATCH/FEE (e.g., $5,000): ")
    perf_time = input("ENTER PERFORMANCE TIME (e.g., 20:00 - 20:55): ")

    new_artist = {
        "name": name,
        "songs": songs,
        "fee": fee,
        "time": perf_time,
    }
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
        print(f"EDITING: {artist['name']}")

        new_name = input(f"NEW NAME [{artist['name']}]: ").upper()
        if new_name:
            artist["name"] = new_name

        new_songs = input(f"NEW SONGS [{artist['songs']}]: ")
        if new_songs:
            artist["songs"] = new_songs

        new_fee = input(f"NEW FEE [{artist['fee']}]: ")
        if new_fee:
            artist["fee"] = new_fee

        new_time = input(f"NEW TIME [{artist['time']}]: ")
        if new_time:
            artist["time"] = new_time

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
            calculate_total_fee(performers)
        elif staff_choice == "6":
            sort_lineup_by_time(performers)
        elif staff_choice == "7":
            print("LOGGING OUT FROM PERFORMER MANAGEMENT...")
            time.sleep(1)
            break
        else:
            print("INVALID OPTION! PLEASE CHOOSE FROM 1 TO 7.")

    
def staff():
    print("\n========== STAFF LOGIN ==========")

    password = input("ENTER STAFF PASSWORD: ")

    if password == "tton-dangcaps1tg":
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
        staff_choice = input("SELECT STAFF OPTION: ")
        
        if staff_choice == "1":
            stage_management()
        if staff_choice == "2":
            performer_management()
        if staff_choice == "0":
            break
        

def main():
    while True:
        main_menu()
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
        if choice == "1":
            check_ticket()
        elif choice == "2":
            get_ticket()
        elif choice == "3":
            staff()  
        elif choice == "0":
            break

        
if __name__ == "__main__":
    main()