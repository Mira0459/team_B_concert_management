import pytest
from main_backup import save_ticket, load_ticket, update_attended


# ==== TICKET =======================================================================


    
# ==== PERFORMER =====================================================================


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