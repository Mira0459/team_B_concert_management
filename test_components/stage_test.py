
import pytest
from stage import add_stage, remove_stage, check_timer, view_stage_info


# STG02 - Display stage information
def test_view_stage_info(capsys):
    stage_list = [
        {"Stage Name": "Main Stage", "Capacity": 5000, "Location": "Outdoor"},
        {"Stage Name": "Side Stage", "Capacity": 2000, "Location": "Indoor"}
    ]

    view_stage_info(stage_list)

    captured = capsys.readouterr()

    assert "Main Stage" in captured.out
    assert "5000" in captured.out
    assert "Outdoor" in captured.out

    assert "Side Stage" in captured.out
    assert "2000" in captured.out
    assert "Indoor" in captured.out


# STG02 - Display an empty stage list
def test_view_empty_stage(capsys):
    stage_list = []

    view_stage_info(stage_list)

    captured = capsys.readouterr()

    assert "No stage information available" in captured.out
    assert "STAGE #" not in captured.out


# STG01 - Add a new stage
def test_add_stage():
    stage_list = [
        {"Stage Name": "Main Stage",
         "Capacity": 25,
         "Location": "Outdoor Area", }
    ]

    result = add_stage(stage_list, "End Stage", 50, "Indoor")

    assert result == [
        {"Stage Name": "Main Stage",
         "Capacity": 25,
         "Location": "Outdoor Area"},
        {"Stage Name": "End Stage",
         "Capacity": 50,
         "Location": "Indoor"}
    ]


# STG01 - Prevent adding duplicate stages
def test_duplicate_stage():
    stage_list = [
        {"Stage Name": "Main Stage", "Capacity": 5000, "Location": "Outdoor"}
    ]

    with pytest.raises(ValueError, match="Stage already exist !"):
        add_stage(stage_list, "Main Stage", 5000, "Outdoor")


# STG04 - Handle invalid stage name type
def test_invalid_name_type():
    stage_list = []

    with pytest.raises(TypeError, match="Invalid stage name!"):
        add_stage(stage_list, None, 50, "Outdoor")


# STG04 - Handle invalid stage capacity
def test_invalid_capacity():
    stage_list = []

    with pytest.raises(ValueError, match="Invalid stage capacity!"):
        add_stage(stage_list, "End Stage", -100, "Indoor")


# STG04 - Handle invalid capacity type
def test_invalid_capacity_type():
    stage_list = []

    with pytest.raises(TypeError):
        add_stage(stage_list, "Main Stage", "5000", "Outdoor")


# STG04 - Handle invalid location type
def test_invalid_location_type():
    stage_list = []

    with pytest.raises(TypeError, match="Invalid stage location!"):
        add_stage(stage_list, "Main Stage", 5000, None)


# STG01 - Remove an existing stage
def test_remove_stage():
    stage_list = [
        {"Stage Name": "Main Stage", "Capacity": 5000, "Location": "Outdoor"},
        {"Stage Name": "Side Stage", "Capacity": 2000, "Location": "Indoor"}
    ]

    remove_stage(stage_list, "main stage")

    assert len(stage_list) == 1
    assert stage_list[0]["Stage Name"] == "Side Stage"


# STG01 - Handle removal of a nonexistent stage
def test_remove_nonexistent_stage():
    stage_list = [
        {"Stage Name": "Main Stage", "Capacity": 5000, "Location": "Outdoor"}
    ]

    remove_stage(stage_list, "VIP Stage")

    assert len(stage_list) == 1
    assert stage_list[0]["Stage Name"] == "Main Stage"


# STG01 - Handle removal from an empty list
def test_remove_from_empty_list():
    stage_list = []

    remove_stage(stage_list, "Main Stage")

    assert len(stage_list) == 0


# STG03 - Check the current performer schedule
def test_check_timer(capsys):
    performers = [
        {19: "SOOBIN HOANG SON"}
    ]

    check_timer(performers)

    captured = capsys.readouterr()

    assert "CURRENT TIME:" in captured.out
    assert "SOOBIN HOANG SON" in captured.out
    assert "is performing..." in captured.out
    assert "RETURNING" in captured.out


# STG03 - Handle no performer currently scheduled
def test_no_performer(capsys):
    performers = [
        {20: "SOOBIN HOANG SON"}
    ]

    check_timer(performers)

    captured = capsys.readouterr()

    assert "NO PERFORMANCE RIGHT NOW" in captured.out
