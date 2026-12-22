import pytest
from main_backup import save_ticket, load_ticket, update_attended


# ==== TICKET =======================================================================
# TIC01 - Normal: Save and retrieve a ticket
def test_save_and_load_ticket(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    save_ticket("CIS1702A1", "TON", "A1", "VIP", 99)

    tickets = load_ticket()

    assert len(tickets) == 1
    assert tickets[0][0] == "CIS1702A1"
    assert tickets[0][2] == "A1"
    assert tickets[0][5] == "PAID"


# TIC02 - Boundary: Load an empty/missing ticket file
def test_load_empty_ticket_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert load_ticket() == []


# TIC03 - Erroneous: Update a ticket with an invalid ID
def test_update_invalid_ticket(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    save_ticket("CIS1702A1", "TON", "A1", "VIP", 99)

    update_attended("INVALID", "A1")

    tickets = load_ticket()

    assert tickets[0][6] == "NOT ATTENDED"

    
# ==== PERFORMER =====================================================================
from main_backup import (
    add_performer,
    calculate_total_fee,
    select_performer_index
)


# PER01 - Normal: Add a new performer
def test_add_performer(monkeypatch):
    performer_list = []

    inputs = iter([
        "SOOBIN",
        "Dancing in the Dark",
        "$5000",
        "20:00 - 20:55"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    add_performer(performer_list)

    assert len(performer_list) == 1
    assert performer_list[0]["name"] == "SOOBIN"
    assert performer_list[0]["fee"] == "$5000"


# PER02 - Boundary: Calculate fee for empty lineup
def test_calculate_empty_fee():
    result = calculate_total_fee([])

    assert result == None


# PER03 - Erroneous: Reject non-numeric performer index
def test_select_invalid_performer_index(monkeypatch):
    performer_list = [
        {"name": "SOOBIN", "time": "20:00 - 20:55"}
    ]

    monkeypatch.setattr("builtins.input", lambda _: "abc")

    result = select_performer_index(
        performer_list,
        "Select performer: "
    )

    assert result is None

# ==== STAGE =========================================================================
from main_backup import add_stage, view_stage_info


# STG01 - Normal: Add a new stage
def test_add_stage():
    stage_list = []

    add_stage(stage_list, "Main Stage", 500, "Outdoor")

    assert len(stage_list) == 1
    assert stage_list[0]["Stage Name"] == "Main Stage"
    assert stage_list[0]["Capacity"] == 500


# STG02 - Boundary: Display an empty stage list
def test_view_empty_stage(capsys):
    stage_list = []

    view_stage_info(stage_list)

    captured = capsys.readouterr()

    assert "No stage information available" in captured.out


# STG03 - Erroneous: Reject duplicate stage name
def test_add_duplicate_stage():
    stage_list = [
        {"Stage Name": "Main Stage",
         "Capacity": 500,
         "Location": "Outdoor"}
    ]

    with pytest.raises(ValueError):
        add_stage(stage_list, "Main Stage", 300, "Indoor")


# ==== STAGE =========================================================================
from main_backup import add_stage, view_stage_info


# STG01 - Normal: Add a new stage
def test_add_stage():
    stage_list = []

    add_stage(stage_list, "Main Stage", 500, "Outdoor")

    assert len(stage_list) == 1
    assert stage_list[0]["Stage Name"] == "Main Stage"
    assert stage_list[0]["Capacity"] == 500


# STG02 - Boundary: Display an empty stage list
def test_view_empty_stage(capsys):
    stage_list = []

    view_stage_info(stage_list)

    captured = capsys.readouterr()

    assert "No stage information available" in captured.out


# STG03 - Erroneous: Reject duplicate stage name
def test_add_duplicate_stage():
    stage_list = [
        {"Stage Name": "Main Stage",
         "Capacity": 500,
         "Location": "Outdoor"}
    ]

    with pytest.raises(ValueError):
        add_stage(stage_list, "Main Stage", 300, "Indoor")

# ==== VENDOR ========================================================================
from main_backup import checkout, check_quantity


# VEN01 - Normal: Successful checkout
def test_checkout_success(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)

    cart = {"Pizza": {"Price": 5, "Quantity": 2}}
    sales = {}

    inputs = iter(["Y", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    checkout(cart, sales)

    assert cart == {}
    assert sales["Pizza"]["quantity"] == 2
    assert sales["Pizza"]["sale"] == 10


# VEN02 - Boundary: Reject zero quantity
def test_check_quantity_zero(monkeypatch, capsys):
    product = {"Price": 5, "Quantity": 10}
    cart = {}

    inputs = iter(["0", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    check_quantity(product, "Pizza", cart)

    captured = capsys.readouterr()

    # Check error message
    assert "Invalid amount!" in captured.out

    # Check successful message
    assert "Product added to cart!" in captured.out

    # Check stock and cart
    assert product["Quantity"] == 8
    assert cart["Pizza"]["Quantity"] == 2


# VEN03 - Erroneous: Handle non-numeric quantity
def test_check_quantity_invalid_input(monkeypatch):
    product = {"Price": 5, "Quantity": 10}
    cart = {}

    inputs = iter(["abc", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    check_quantity(product, "Pizza", cart)

    assert product["Quantity"] == 8
    assert cart["Pizza"]["Quantity"] == 2