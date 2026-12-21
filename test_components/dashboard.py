import time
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


def calculate_total_sales():

    try:
        total_vendor_sales = 0
        total_ticket_sales = 0

        with open("vendor.txt", "r") as file:
            for line in file:

                data = line.strip().split("|")
                
                sale = float(data[-1].strip().replace("$", ""))

                total_vendor_sales += sale
                
        with open("tickets.txt", "r") as file:
            for line in file:
                
                data = line.strip().split("|")
                
                sale = float(data[4].strip().replace("$",""))
                
                total_ticket_sales += sale
                
        return total_ticket_sales, total_vendor_sales
        
    except FileNotFoundError:
        raise FileNotFoundError("File not found!")

def count_ticket_sold_attend():
    
    try:
        count_sold = 0
        count_attended = 0
                
        with open("tickets.txt", "r") as file:
            
            for line in file:
    
                data = line.strip().split("|")
    
                if len(data) == 7 and data[5].strip() == "PAID":
                    count_sold += 1
                if data[-1].strip().upper() == "ATTENDED":
                    count_attended += 1
            
        return count_attended, count_sold

    except FileNotFoundError:
        raise FileNotFoundError("Ticket file not found!")

    
def dash_board(total_ticket_sales, total_vendor_sales,count_attended, 
               count_sold, performers, stage_list, vendor_list ):
    fee = performers_fee(performers)
    total_venue = (total_vendor_sales + total_vendor_sales) - fee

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

#------------------------------ Performer Module ----------------------
def performers_fee(performer_list):
    total = 0.0
    for p in performer_list:
        cleaned = str(p["fee"]).replace("$", "").replace(",", "").strip()
        try:
            total += float(cleaned)
        except ValueError:
            print(f"SKIPPING INVALID FEE FOR {p['name']}: {p['fee']}")
    return total
#------------ MAIN -------------------------
def main():
    while True:
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
            
        if choice == "0":
            total_ticket_sales, total_vendor_sales = calculate_total_sales()
            count_attended, count_sold = count_ticket_sold_attend()
            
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