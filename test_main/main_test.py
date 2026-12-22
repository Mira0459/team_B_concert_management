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
