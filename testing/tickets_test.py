import time 
import pytest
import tickets
from tickets import main_menu, check_ticket, get_ticket, save_ticket, load_ticket, update_attended, display_seats, update_ticket_file

# ==========================================
# FIXTURE: TEMPORARY TICKET DATABASE
# ==========================================

@pytest.fixture
def ticket_file(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    monkeypatch.setattr(tickets.time, "sleep", lambda x: None)

    return tmp_path / "tickets.txt"


@pytest.fixture
def setup_ticket(ticket_file):

    tickets.save_ticket(
        "CIS1702A1",
        "JOHN",
        "A1",
        "VIP",
        99
    )


# ==========================================
# TEST MAIN MENU
# ==========================================

def test_main_menu(capsys):

    tickets.main_menu()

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
    assert "ENTER THE SHOW" in captured.out
    assert "END" in captured.out


# ==========================================
# TEST CHECK TICKET
# ==========================================

def test_check_ticket_valid(setup_ticket, monkeypatch, capsys):

    inputs = iter([
        "CIS1702A1",
        "A1",
        "0"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets.check_ticket()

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

    result = tickets.check_ticket()

    captured = capsys.readouterr()

    assert "INVALID TICKET" in captured.out
    assert result is None


def test_check_ticket_wrong_seat(setup_ticket, monkeypatch, capsys):

    inputs = iter([
        "CIS1702A1",
        "B1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets.check_ticket()

    captured = capsys.readouterr()

    assert "INVALID TICKET" in captured.out
    assert result is None


def test_check_ticket_already_attended(setup_ticket, monkeypatch, capsys):

    tickets.update_attended("CIS1702A1", "A1")

    inputs = iter([
        "CIS1702A1",
        "A1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = tickets.check_ticket(allow_attended=True)

    captured = capsys.readouterr()

    assert "TICKET VERIFIED" in captured.out
    assert result == "VERIFIED"


def test_check_ticket_update_attendance(setup_ticket, monkeypatch):

    inputs = iter([
        "CIS1702A1",
        "A1",
        "0"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.check_ticket()

    ticket = tickets.load_ticket()

    assert ticket[0][6] == "ATTENDED"


# ==========================================
# TEST GET TICKET
# ==========================================

def test_get_ticket_vip_cash(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "1",
        "100"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][1] == "JOHN"
    assert ticket[0][2] == "A1"
    assert ticket[0][3] == "VIP"
    assert ticket[0][4] == "$99"
    assert ticket[0][5] == "PAID"
    assert "PAYMENT SUCCESSFUL" in captured.out


def test_get_ticket_fan_card(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "MARY",
        "B1",
        "Y",
        "2",
        "12345678",
        "MARY"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][2] == "B1"
    assert ticket[0][3] == "FAN"
    assert ticket[0][4] == "$69"
    assert ticket[0][5] == "PAID"
    assert "TICKET PURCHASED" in captured.out


def test_get_ticket_fun_cash(ticket_file, monkeypatch):

    inputs = iter([
        "DAVID",
        "C1",
        "Y",
        "1",
        "50"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    ticket = tickets.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][2] == "C1"
    assert ticket[0][3] == "FUN"
    assert ticket[0][4] == "$49"


def test_get_ticket_invalid_seat(ticket_file, monkeypatch):

    inputs = iter([
        "JOHN",
        "D1",
        "A1",
        "Y",
        "1",
        "100"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    ticket = tickets.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][2] == "A1"


def test_get_ticket_seat_already_sold(ticket_file, monkeypatch, capsys):

    tickets.save_ticket("T1", "MARY", "A1", "VIP", 99)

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

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 2
    assert ticket[1][2] == "A2"
    assert "SEAT UNAVAILABLE" in captured.out


def test_get_ticket_insufficient_cash(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "1",
        "50"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 0
    assert "INSUFFICIENT CASH" in captured.out


def test_get_ticket_invalid_card(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "2",
        "123"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 0
    assert "INVALID CARD NUMBER" in captured.out


def test_get_ticket_cardholder_mismatch(ticket_file, monkeypatch, capsys):

    inputs = iter([
        "JOHN",
        "A1",
        "Y",
        "2",
        "12345678",
        "MARY"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    captured = capsys.readouterr()
    ticket = tickets.load_ticket()

    assert len(ticket) == 0
    assert "CARDHOLDER NAME DOES NOT MATCH" in captured.out


def test_get_ticket_cancel(ticket_file, monkeypatch):

    inputs = iter([
        "JOHN",
        "A1",
        "N"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tickets.get_ticket()

    ticket = tickets.load_ticket()

    assert len(ticket) == 0


def test_get_ticket_sold_out(ticket_file, capsys):

    seats = [
        "A1", "A2", "A3", "A4", "A5",
        "B1", "B2", "B3", "B4", "B5",
        "C1", "C2", "C3", "C4", "C5"
    ]

    for seat in seats:
        tickets.save_ticket(
            f"TICKET{seat}",
            "CUSTOMER",
            seat,
            "VIP",
            99
        )

    tickets.get_ticket()

    captured = capsys.readouterr()

    assert "SOLD OUT" in captured.out
    assert len(tickets.load_ticket()) == 15


# ==========================================
# TEST SAVE TICKET
# ==========================================

def test_save_ticket(ticket_file):

    tickets.save_ticket(
        "CIS1702A1",
        "JOHN",
        "A1",
        "VIP",
        99
    )

    ticket = tickets.load_ticket()

    assert len(ticket) == 1
    assert ticket[0][0] == "CIS1702A1"
    assert ticket[0][1] == "JOHN"
    assert ticket[0][2] == "A1"
    assert ticket[0][3] == "VIP"
    assert ticket[0][4] == "$99"
    assert ticket[0][5] == "PAID"
    assert ticket[0][6] == "NOT ATTENDED"


def test_save_multiple_tickets(ticket_file):

    tickets.save_ticket("T1", "JOHN", "A1", "VIP", 99)
    tickets.save_ticket("T2", "MARY", "B1", "FAN", 69)
    tickets.save_ticket("T3", "DAVID", "C1", "FUN", 49)

    ticket = tickets.load_ticket()

    assert len(ticket) == 3
    assert ticket[0][1] == "JOHN"
    assert ticket[1][1] == "MARY"
    assert ticket[2][1] == "DAVID"


def test_save_ticket_file_exists(ticket_file):

    tickets.save_ticket("T1", "JOHN", "A1", "VIP", 99)

    assert ticket_file.exists()


def test_save_ticket_append(ticket_file):

    tickets.save_ticket("T1", "JOHN", "A1", "VIP", 99)
    tickets.save_ticket("T2", "MARY", "B1", "FAN", 69)

    ticket = tickets.load_ticket()

    assert len(ticket) == 2
    assert ticket[0][0] == "T1"
    assert ticket[1][0] == "T2"


# ==========================================
# TEST LOAD TICKET
# ==========================================

def test_load_ticket_empty(ticket_file):

    ticket = tickets.load_ticket()

    assert ticket == []


def test_load_ticket_multiple(ticket_file):

    tickets.save_ticket("T1", "JOHN", "A1", "VIP", 99)
    tickets.save_ticket("T2", "MARY", "B1", "FAN", 69)

    ticket = tickets.load_ticket()

    assert len(ticket) == 2


# ==========================================
# TEST UPDATE ATTENDED
# ==========================================

def test_update_attended(ticket_file, setup_ticket):

    tickets.update_attended("CIS1702A1", "A1")

    ticket = tickets.load_ticket()

    assert ticket[0][6] == "ATTENDED"


def test_update_invalid_ticket(ticket_file, setup_ticket):

    tickets.update_attended("INVALID", "A1")

    ticket = tickets.load_ticket()

    assert ticket[0][6] == "NOT ATTENDED"


def test_update_wrong_seat(ticket_file, setup_ticket):

    tickets.update_attended("CIS1702A1", "B1")

    ticket = tickets.load_ticket()

    assert ticket[0][6] == "NOT ATTENDED"


# ==========================================
# TEST DISPLAY SEATS
# ==========================================

def test_display_available_seats(ticket_file, capsys):

    tickets.display_seats()

    captured = capsys.readouterr()

    assert "[A1]" in captured.out
    assert "[B1]" in captured.out
    assert "[C1]" in captured.out
    assert "AVAILABLE" in captured.out


def test_display_sold_seats(ticket_file, setup_ticket, capsys):

    tickets.display_seats()

    captured = capsys.readouterr()

    assert "[XX]" in captured.out
    assert "SOLD" in captured.out


# ==========================================
# TEST UPDATE TICKET FILE
# ==========================================

def test_update_ticket_file(ticket_file, setup_ticket):

    ticket = tickets.load_ticket()

    ticket[0][6] = "ATTENDED"

    tickets.update_ticket_file(ticket)

    updated_ticket = tickets.load_ticket()

    assert updated_ticket[0][6] == "ATTENDED"


def test_update_ticket_file_multiple(ticket_file):

    tickets.save_ticket("T1", "JOHN", "A1", "VIP", 99)
    tickets.save_ticket("T2", "MARY", "B1", "FAN", 69)

    ticket = tickets.load_ticket()

    ticket[0][6] = "ATTENDED"
    ticket[1][6] = "ATTENDED"

    tickets.update_ticket_file(ticket)

    updated_ticket = tickets.load_ticket()

    assert len(updated_ticket) == 2
    assert updated_ticket[0][6] == "ATTENDED"
    assert updated_ticket[1][6] == "ATTENDED"