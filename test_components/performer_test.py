import pytest
import performer

@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(performer.time, "sleep", lambda _: None)


def test_per01_parse_start_time_normal():
    assert performer.parse_start_time("20:00 - 20:55") == (0, 20 * 60)


def test_per02_parse_start_time_erroneous():
    assert performer.parse_start_time("invalid") == (1, float("inf"))


def test_per03_calculate_total_fee_normal():
    data = [
        {"name": "A", "fee": "$5,000"},
        {"name": "B", "fee": "$30,000"},
    ]
    assert performer.calculate_total_fee(data) == 35000.0


def test_per04_calculate_total_fee_empty_boundary():
    assert performer.calculate_total_fee([]) is None


def test_per05_add_performer_normal(monkeypatch):
    inputs = iter(["son tung", "song 1, song 2", "$10,000", "21:00 - 21:45"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    lineup = []
    added = performer.add_performer(lineup)

    assert added is True
    assert len(lineup) == 1
    assert lineup[0]["name"] == "SON TUNG"
    assert lineup[0]["fee"] == "$10,000"


def test_per06_remove_performer_erroneous_index(monkeypatch):
    lineup = [{"name": "A", "time": "19:00 - 19:55"}]
    monkeypatch.setattr("builtins.input", lambda _: "99")

    removed = performer.remove_performer(lineup)
    assert removed is False
    assert len(lineup) == 1


def test_per07_sort_lineup_by_time_normal():
    lineup = [
        {"name": "LATE", "songs": "S2", "fee": "$10", "time": "22:00 - 22:55"},
        {"name": "EARLY", "songs": "S1", "fee": "$5", "time": "19:00 - 19:55"},
    ]
    performer.sort_lineup_by_time(lineup)
    assert [p["name"] for p in lineup] == ["EARLY", "LATE"]


def test_per08_view_lineup_empty(capsys):
    performer.view_lineup([])
    captured = capsys.readouterr()
    assert "NO PERFORMERS IN THE LINEUP" in captured.out


def test_per09_view_lineup_normal(capsys):
    lineup = [
        {
            "name": "SOOBIN",
            "songs": "S1, S2",
            "fee": "$10,000",
            "time": "20:00 - 20:55",
        }
    ]
    performer.view_lineup(lineup)
    captured = capsys.readouterr()
    assert "SOOBIN" in captured.out
    assert "$10,000" in captured.out


def test_per10_calculate_total_fee_negative_erroneous():
    with pytest.raises(ValueError):
        performer.calculate_total_fee([{"name": "A", "fee": "-$500"}])


def test_per11_calculate_total_fee_invalid_string_erroneous():
    with pytest.raises(ValueError):
        performer.calculate_total_fee([{"name": "A", "fee": "abc"}])


def test_per12_add_performer_empty_name_erroneous(monkeypatch):
    inputs = iter(["", "S1", "$1,000", "20:00 - 20:55"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    lineup = []
    added = performer.add_performer(lineup)
    assert added is False
    assert len(lineup) == 0

def test_per13_extract_start_hour():
    assert performer.extract_start_hour("20:00 - 20:55") == 20
    assert performer.extract_start_hour("19.30 - 20.15") == 19
    assert performer.extract_start_hour("invalid") is None


def test_per14_edit_performer_updates_hour_key(monkeypatch):
    lineup = [
        {
            "name": "SOOBIN",
            "songs": "S1",
            "fee": "$10,000",
            "time": "20:00 - 20:55",
            20: "SOOBIN",
        }
    ]
    inputs = iter(["1", "SOOBIN NEW", "", "", "22:00 - 22:55"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = performer.edit_performer(lineup)
    assert updated is True
    assert 20 not in lineup[0]
    assert lineup[0][22] == "SOOBIN NEW"