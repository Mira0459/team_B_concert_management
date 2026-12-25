import time

def extract_start_hour(time_str):
    """Extract starting hour (0-23) from a time range string, or None if invalid."""
    try:
        start_part = str(time_str).split("-")[0].strip().replace(".", ":")
        hour = int(start_part.split(":")[0])
        return hour if 0 <= hour <= 23 else None
    except (ValueError, IndexError):
        return None

def parse_start_time(time_str):
    try:
        start_part = str(time_str).split("-")[0].strip().replace(".", ":")
        parts = start_part.split(":")
        hour = int(parts[0])
        minute = int(parts[1]) if len(parts) > 1 else 0
        return (0, hour * 60 + minute)
    except (ValueError, IndexError):
        return (1, float("inf"))


def parse_fee(fee_value):
    """Parse fee string/number into a non-negative float; raise ValueError if invalid."""
    if isinstance(fee_value, (int, float)) and not isinstance(fee_value, bool):
        amount = float(fee_value)
    else:
        cleaned = str(fee_value).replace("$", "").replace(",", "").strip()
        if not cleaned:
            raise ValueError("Empty fee value")
        amount = float(cleaned)

    if amount < 0:
        raise ValueError(f"Negative fee is not allowed: {fee_value}")
    return amount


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
        return False

    songs = input("ENTER SONG LIST (separated by commas): ").strip()
    fee = input("ENTER CATCH/FEE (e.g., $5,000): ").strip()
    perf_time = input("ENTER PERFORMANCE TIME (e.g., 20:00 - 20:55): ").strip()

    try:
        parse_fee(fee)
    except ValueError:
        print("INVALID FEE! PLEASE ENTER A NON-NEGATIVE AMOUNT.")
        time.sleep(1.5)
        return False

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
    return True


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
        return False

    rem_idx = select_performer_index(
        performer_list, "ENTER THE NUMBER OF THE ARTIST TO REMOVE: "
    )
    if rem_idx is not None:
        removed = performer_list.pop(rem_idx)
        print(f"REMOVED {removed['name']} FROM THE LINEUP.")
        time.sleep(1.5)
        return True

    time.sleep(1.5)
    return False


def edit_performer(performer_list):
    print("\n--- EDIT PERFORMER INFORMATION ---")
    if not performer_list:
        print("NO PERFORMERS TO EDIT.")
        time.sleep(1.5)
        return False

    edit_idx = select_performer_index(
        performer_list, "ENTER THE NUMBER OF THE ARTIST TO EDIT: "
    )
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
            try:
                parse_fee(new_fee)
                artist["fee"] = new_fee
            except ValueError:
                print("INVALID FEE! KEEPING PREVIOUS FEE.")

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
        return True

    time.sleep(1.5)
    return False


def calculate_total_fee(performer_list):
    print("\n--- TOTAL LINEUP FEE ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP. TOTAL FEE: $0")
        time.sleep(1.5)
        return None

    total = 0.0
    for p in performer_list:
        total += parse_fee(p.get("fee", ""))

    if total.is_integer():
        print(f"TOTAL FEE FOR {len(performer_list)} PERFORMERS: ${int(total):,}")
    else:
        print(f"TOTAL FEE FOR {len(performer_list)} PERFORMERS: ${total:,.2f}")
    time.sleep(2)
    return total


def sort_lineup_by_time(performer_list):
    print("\n--- SORT LINEUP BY TIME ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP TO SORT.")
        time.sleep(1.5)
        return

    performer_list.sort(key=lambda p: parse_start_time(p.get("time", "")))
    print("LINEUP SORTED BY PERFORMANCE TIME SUCCESSFULLY!")
    view_lineup(performer_list)


def performer_management(
    performers,
    view_fn=view_lineup,
    add_fn=add_performer,
    remove_fn=remove_performer,
    edit_fn=edit_performer,
    fee_fn=calculate_total_fee,
    sort_fn=sort_lineup_by_time,
):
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
            view_fn(performers)
        elif staff_choice == "2":
            add_fn(performers)
        elif staff_choice == "3":
            remove_fn(performers)
        elif staff_choice == "4":
            edit_fn(performers)
        elif staff_choice == "5":
            fee_fn(performers)
        elif staff_choice == "6":
            sort_fn(performers)
        elif staff_choice == "7":
            print("LOGGING OUT FROM PERFORMER MANAGEMENT...")
            time.sleep(1)
            break
        else:
            print("INVALID OPTION! PLEASE CHOOSE FROM 1 TO 7.")


def staff(performers, stage_management=None, performer_menu=performer_management):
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
            if stage_management is not None:
                stage_management(performers)
        elif staff_choice == "2":
            performer_menu(performers)
        elif staff_choice == "0":
            return True