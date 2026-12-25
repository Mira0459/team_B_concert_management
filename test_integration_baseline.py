import pytest
import concert_system as cs


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(cs.time, "sleep", lambda _: None)


def test_it01_ticket_vendor_to_dashboard(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cs.save_ticket("CIS1702A1", "HOANG", "A1", "VIP", 99)
    cs.save_ticket("CIS1702B1", "TON", "B1", "FAN", 69)
    cs.update_attended("CIS1702A1", "A1")
    cs.store_sales_data({"Pizza": {"quantity": 2, "sale": 10.0}})

    ticket_sales, vendor_sales = cs.calculate_total_sales()
    attended, sold = cs.count_ticket_sold_attend()

    assert (ticket_sales, vendor_sales) == (168.0, 10.0)
    assert (attended, sold) == (1, 2)


def test_it03_dashboard_net_revenue(capsys):
    lineup = [{"name": "A", "fee": "$500", "time": "19:00 - 19:55"}]
    cs.dash_board(1000.0, 200.0, 5, 10, lineup, [{"Stage Name": "Main"}], ["main_crew"])
    out = capsys.readouterr().out
    assert "NET REVENUE        : $700.00" in out


def test_it04_staff_wrong_password_blocked(monkeypatch, capsys):
    inputs = iter(["sai-mat-khau", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    cs.staff(cs.performers)
    out = capsys.readouterr().out
    assert "=============== STAFF ===================" not in out


def test_it05_add_performer_visible_in_timer(monkeypatch, capsys):
    inputs = iter(["SON TUNG", "Lac Troi", "$10,000", "19:00 - 19:55"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    lineup = []
    cs.add_performer(lineup)
    cs.check_timer(lineup)
    out = capsys.readouterr().out
    assert "SON TUNG" in out


def test_it06_stage_add_and_remove_case_insensitive():
    stages = []
    cs.add_stage(stages, "Main Stage", 500, "Outdoor")
    cs.remove_stage(stages, "Main Stage")
    assert stages == []


def test_it07_check_ticket_price_format(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    cs.save_ticket("CIS1702A1", "HOANG", "A1", "VIP", 99)
    inputs = iter(["CIS1702A1", "A1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    cs.check_ticket(allow_attended=False)
    out = capsys.readouterr().out
    assert "$ $" not in out