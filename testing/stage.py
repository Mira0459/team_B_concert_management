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
 
]
def check_timer(performers):
    elapsed = int(time.perf_counter() - start_time)
    total_seconds = start_minute * 60 + elapsed
    hours = start_hour + total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    singer_found = False
    
    print("\n========== CHECKING .... =========")
    time.sleep(1)
    print(f"\nCURRENT TIME:     [ {hours:02d}:{minutes:02d}:{seconds:02d} ]")
    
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
    choice = input_update_stage()
    while True:
        if choice == "1":
            print("----- ENTER STAGE INFORMATION -----")
            name_add = input("Stage Name: ").strip()
            capacity_add = input("Capacity: ").strip()
            location_add = input("Location: ").strip()
            add_stage(stage_list, name_add, capacity_add, location_add)
            print("----- Add stage successfully ! ------")
            break
        elif choice == "2":
            view_stage_info(stage_list)
            print("----- ENTER STAGE NAME TO REMOVE -----")
            name_rm = input("Name to remove: ").strip().lower()
            remove_stage(stage_list, name_rm)
            print("----- Remove stage successfully ! ------")
            view_stage_info(stage_list)
            break
        elif choice == "0":
            break
        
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
        if stage["Stage Name"].lower() == name:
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
            if choice in {"T", "1", "2", "3"}:
                time.sleep(1)
            
            if choice == "T":
    
                check_timer(performers)
                
            elif choice == "1":
                view_stage_info(stage_list)
            elif choice == "2":
                update_stage(stage_list)
            
            elif choice == "3":
                view_perfom_schedule(performers)
            
            #elif choice == "4":
            
                
            elif choice == "0":
                break
            else:
                print("\nInvalid option. Please try again.\n")

def staff(performers):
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
            stage_management(performers)

                
def main():
    while True:
        choice = input("Input: ")
        if choice == "4":
            staff(performers)
            
     
if __name__ == "__main__":
    main()
    