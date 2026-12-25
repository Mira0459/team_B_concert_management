import pytest
import testing.tickets_backup as tickets_backup
from testing.tickets_backup import main_menu, check_ticket, get_ticket, save_ticket, load_ticket, update_attended, display_seats, update_ticket_file

# Write temporary txt file for testing
@pytest.fixture
def ticket_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    file_path = tmp_path / "tickets.txt"
    file_path.write_text("", encoding="utf-8")

    return file_path


# Create sample ticket for testing
@pytest.fixture
def setup_ticket(ticket_file):
    tickets_backup.save_ticket(
        "CIS1702A1",
        "JOHN",
        "A1",
        "VIP",
        99
    )

# TM01 - Display main menu and event information
def test_main_menu(capsys):

    tickets_backup.main_menu()

    captured = capsys.readouterr()

    assert "WELCOME TO" in captured.out
    assert "YEAR END FESTIVAL 2026" in captured.out
    assert "CIS COMPANY" in captured.out
    assert "SOOBIN HOANG SON" in captured.out
    assert "30 DEC 2026" in captured.out
    assert "19.00 - 23.00" in captured.out
    assert "CHECK TICKET" in captured.out
    assert "GET TICKET NOW" in captured.out
    assert "VENDOR" in captured.out
    assert "STAFF" in captured.out

# TC01 - Verify ticket ID and seat number
def test_check_ticket_valid(setup_ticket, monkeypatch, capsys):

    inputs = iter([
        "CIS1702A1",
        "A1",
        "0"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets_backup.check_ticket()

    captured = capsys.readouterr()

    assert "TICKET VERIFIED" in captured.out
    assert "CIS1702A1" in captured.out
    assert "JOHN" in captured.out
    assert "A1" in captured.out
    assert result == "MAIN"

def test_check_ticket_invalid_id(setup_ticket, monkeypatch, capsys):

    inputs = iter([
        "INVALID",
        "A1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets_backup.check_ticket()

    captured = capsys.readouterr()

    assert "INVALID TICKET" in captured.out
    assert result is None

def test_check_ticket_wrong_seat(setup_ticket, monkeypatch, capsys):

    inputs = iter([
        "CIS1702A1",
        "B1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets_backup.check_ticket()

    captured = capsys.readouterr()

    assert "INVALID TICKET" in captured.out
    assert result is None

# TC02 - Handle already attended tickets
def test_check_ticket_already_attended(setup_ticket, monkeypatch, capsys):

    tickets_backup.update_attended("CIS1702A1", "A1")

    inputs = iter([
        "CIS1702A1",
        "A1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets_backup.check_ticket(allow_attended=True)

    captured = capsys.readouterr()

    assert "TICKET VERIFIED" in captured.out
    assert result == "VERIFIED"


# GT01 - Purchase tickets with correct tier and pricing
def test_get_ticket_vip_cash(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "1",
        "100"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets_backup.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][1] == "JOHN"
    assert ticket[0][2] == "A1"
    assert ticket[0][3] == "VIP"
    assert ticket[0][4] == "$99"
    assert ticket[0][5] == "PAID"
    assert "PAYMENT SUCCESSFUL" in captured.out

# GT02 - Validate seat availability
def test_get_ticket_seat_already_sold(ticket_file, monkeypatch, capsys):

    tickets_backup.save_ticket("T1", "MARY", "A1", "VIP", 99)

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "A2",
        "Y",
        "1",
        "100"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets_backup.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 2
    assert ticket[1][2] == "A2"
    assert "SEAT UNAVAILABLE" in captured.out

# GT03 - Validate payment details and amount
def test_get_ticket_insufficient_cash(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "1",
        "50"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets_backup.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 0
    assert "INSUFFICIENT CASH" in captured.out

# GT03 - Validate payment details and amount
def test_get_ticket_invalid_card(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "2",
        "123"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets_backup.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 0
    assert "INVALID CARD NUMBER" in captured.out

# GT04 - Handle ticket purchase cancellation
def test_get_ticket_cancel(ticket_file, monkeypatch):

    inputs = iter([
        "JOHN",
        "A1",
        "N"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets_backup.get_ticket()

    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 0

# ST01 - Save ticket information to file
def test_save_ticket(ticket_file):

    tickets_backup.save_ticket(
        "CIS1702A1",
        "JOHN",
        "A1",
        "VIP",
        99
    )

    ticket = tickets_backup.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][0] == "CIS1702A1"
    assert ticket[0][1] == "JOHN"
    assert ticket[0][2] == "A1"
    assert ticket[0][3] == "VIP"
    assert ticket[0][4] == "$99"
    assert ticket[0][5] == "PAID"
    assert ticket[0][6] == "NOT ATTENDED"

# LD01 - Load ticket information from file
def test_load_ticket_empty(ticket_file):

    ticket = tickets_backup.load_ticket()

    assert ticket == []

# AT01 - Update ticket attendance status
def test_update_attended(ticket_file, setup_ticket):

    tickets_backup.update_attended("CIS1702A1", "A1")

    ticket = tickets_backup.load_ticket()

    assert ticket[0][6] == "ATTENDED"

# DS01 - Display sold and available seats
def test_display_sold_seats(ticket_file, setup_ticket, capsys):

    tickets_backup.display_seats()

    captured = capsys.readouterr()

    assert "[XX]" in captured.out
    assert "SOLD" in captured.out

# UF01 - Update and save ticket information
def test_update_ticket_file(ticket_file, setup_ticket):

    ticket = tickets_backup.load_ticket()

    ticket[0][6] = "ATTENDED"

    tickets_backup.update_ticket_file(ticket)

    updated_ticket = tickets_backup.load_ticket()

    assert updated_ticket[0][6] == "ATTENDED"
