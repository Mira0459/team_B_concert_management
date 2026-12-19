
import pytest
from dashboard import calculate_total_sales, count_ticket_sold_attend, dash_board


# DB01 - Test calculating total ticket sales and vendor sales
def test_calculate_total_sales(tmp_path, monkeypatch):

    # Create temporary files for testing
    vendor_file = tmp_path / "vendor.txt"
    ticket_file = tmp_path / "tickets.txt"

    # Write sample vendor sales data
    vendor_file.write_text(
        "Pizza | 2 | $10.00\n"
        "Coffee | 3 | $9.00\n"
    )

    # Write sample ticket data
    ticket_file.write_text(
        "CIS1702A1 | TON | A1 | VIP | 99 | PAID | NOT ATTENDED\n"
        "CIS1702A2 | TON | A2 | VIP | 99 | PAID | NOT ATTENDED\n"
    )

    # Change working directory to the temporary folder
    monkeypatch.chdir(tmp_path)

    # Call the function to calculate total sales
    result = calculate_total_sales()

    # Check whether ticket and vendor sales are correct
    assert result == (198.0, 19.0)


#DB01 - Test counting sold tickets and attended tickets
def test_count_ticket_sold_attend(tmp_path, monkeypatch):

    # Create a temporary ticket file
    ticket_file = tmp_path / "tickets.txt"

    # Write sample ticket data with different attendance statuses
    ticket_file.write_text(
        "CIS1702A1 | TON | A1 | VIP | 99 | PAID | ATTENDED\n"
        "CIS1702A2 | TON | A2 | VIP | 99 | PAID | NOT ATTENDED\n"
        "CIS1702A3 | TON | A3 | VIP | 99 | UNPAID | NOT ATTENDED\n"
        "CIS1702A4 | TON | A4 | VIP | 99 | PAID | ATTENDED\n"
    )

    # Change working directory to the temporary folder
    monkeypatch.chdir(tmp_path)

    # Call the function to count sold and attended tickets
    result = count_ticket_sold_attend()

    # Check whether the attendance and sold counts are correct
    assert result == (2, 3)


#DB02 - Test handling a missing ticket file
def test_ticket_file_not_found(tmp_path, monkeypatch):

    # Change to an empty temporary folder (no ticket file)
    monkeypatch.chdir(tmp_path)

    # Check whether FileNotFoundError is raised with the correct message
    with pytest.raises(FileNotFoundError, match="Ticket file not found!"):
        count_ticket_sold_attend()


#DB02 - Test handling missing sales files
def test_sales_file_not_found(tmp_path, monkeypatch):

    # Change to an empty temporary folder (no sales files)
    monkeypatch.chdir(tmp_path)

    # Check whether FileNotFoundError is raised with the correct message
    with pytest.raises(FileNotFoundError, match="File not found!"):
        calculate_total_sales()
