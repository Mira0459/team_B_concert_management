print("\n========== SEAT AVAILABILITY ==========")
    print("          STAGE")
    print("---------------------------------------")
    
    for row in ["A", "B", "C"]:
        print(row + ":", end = " ")
        for i in range(1, 6):
            seat = row + str(i)
            
            if seat in sold_seat:
                print("[XX]", end = " ")
            else:
                print(f"[{seat}]", end = " ")
        
        print()
    
    print("---------------------------------------")
    print("[A1] = AVAILABLE     [XX] = SOLD")
    print("=======================================")
    
    
    
    
    print("""==============================================================
                
        ---------------------------SEAT MAP--------------------------- """)
    
    print("\n========== SEAT AVAILABILITY ==========")
    print("          STAGE")
    print("---------------------------------------")
    
    for row in ["A", "B", "C"]:
        print(row + ":", end = " ")
        for i in range(1, 6):
            seat = row + str(i)
            
            if seat in sold_seat:
                print("[XX]", end = " ")
            else:
                print(f"[{seat}]", end = " ")
        
        print()
    
    print("---------------------------------------")
    print("[A1] = AVAILABLE     [XX] = SOLD")
    print("=======================================")
    print("""----------------------- TICKET PRIVILEGES --------------------
            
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
            
            
                ==============================================================""")