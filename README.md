*Van Lang University & Edge Hill University*  
*Software Engineering Program*  
*Programming 1 - Professor Ali Kamali*


# Concert Festival Management System
The Concert Festival Management System developed by **Team B**.  

The system manages the main operations of a music festival, including *ticket management, vendor management, stage scheduling, and performer information*

## Team A -  Information
| No. | Member Name | Student ID | Assigned Component |
|---|---|---|---|
| 1 | Ton, Tran | 27191826 | Ticket Management |
| 2 | Loc, Nguyen | 27217191 | Vendor Management |
| 3 | Thuy, Nguyen | 27132986 | Stage Management |
| 4 | Hoang, Ha | 27133141 | Performer Management |

## Project Objectives

The main objectives of this project are to:

- Develop a concert festival management system to organize and track all related information.
- Apply logical thinking and software engineering principles.
- Practice *teamwork, version control, Test-Driven Development and collaborative development using Git and GitHub*.

## User Instructions

### 1. Main Menu

When you run the program, the main menu displays the festival information and available options. Enter the corresponding number to select a function.

| Option | Function | Description |
|---|---|---|
| 1 | Check Ticket | Verify a purchased ticket and update its attendance status. |
| 2 | Get Ticket Now | Purchase a concert ticket by selecting an available seat. |
| 3 | Vendor | Access vendor shops and purchase products. |
| 4 | Staff | Access staff management functions with a valid password. |
| 5 | Enter the Show | Verify your ticket before entering the concert. |
| 0 | End | Exit the program. |

### 2. Check Ticket

- Select **1 - Check Ticket** from the main menu.
- Enter your ticket ID and seat number.
- The system verifies whether the ticket exists, the seat matches, and the payment status is valid.
- After successful verification, the ticket's attendance status is updated to **ATTENDED**.
- If the ticket information is incorrect or invalid, the system displays an appropriate error message.

### 3. Buy Ticket

- Select **2 - Get Ticket Now** from the main menu.
- View the available seat map and check seat availability.
- Select your preferred seat from the available options.
- Follow the instructions to complete your ticket purchase.
- Choose your preferred payment method:
  - **Cash:** Pay using cash.
  - **Card:** Pay using your event card.
- After successful payment, your ticket information is saved in the system.

### 4. Vendor

- Select **3 - Vendor** from the main menu.
- Explore the three available shop categories.
- Browse the products, check their prices and stock availability.
- Select products and enter the quantities you want to purchase.
- Proceed to checkout and choose your payment method:
  - **Cash:** Pay using cash.
  - **Card:** Pay using your event card.
- After successful payment, the system updates your transaction and product stock.

### 5. Staff Management

- Select **4 - Staff** from the main menu.
- Enter the correct staff password to access the management functions.
- After successful authentication, you can access two management sections:

#### 5.1 Stage Management

Stage Management provides the following functions:

| Option | Function | Description |
|---|---|---|
| 1 | View Stage Information | Display stage details, including stage name, capacity and location. |
| 2 | Update Stage Information | Update existing stage information. |
| 3 | View Performance Schedule | Display the performance schedule assigned to each stage. |
| 4 | Check Stage Attendance | Check attendance information for each stage. |
| T | Check Running Time & Performing Singer | Check the running time and currently performing singer. |
| 0 | Exit | Return to the previous menu. |

#### 5.2 Performer Management

Performer Management allows staff to manage the concert lineup and performance information.

| Option | Function | Description |
|---|---|---|
| 1 | View Lineup Details | View performers' songs, performance fees and schedules. |
| 2 | Add New Performer | Add a new performer to the lineup. |
| 3 | Remove Performer | Remove an existing performer. |
| 4 | Edit Performer Information | Update performer details. |
| 5 | Calculate Total Fee | Calculate the total performance fees. |
| 6 | Sort Lineup by Time | Arrange performers according to their performance time. |
| 7 | Logout / Return to Main Menu | Leave performer management and return to the main menu. |

### 6. Enter the Show

- Select **5 - Enter the Show** from the main menu.
- The system requires you to verify your ticket before entering.
- Provide the required ticket information for verification.
- Once your ticket is successfully verified, you can enter the concert.
- Enjoy the performances, explore the festival atmosphere and experience the Year End Festival 2026!

### 7. Exit the Program

- Select **0 - End** from the main menu when you want to finish using the program.
- The system terminates the program.

## System Components
## System Components

| Component | Main Responsibilities |
|---|---|
| **Ticket Management** | Manage ticket categories, seat availability, pricing, purchases, checking tickets. |
| **Vendor Management** | Display vendor information and categories; manage vendor registration, transactions, and payments. |
| **Stage Management** | Manage stage information, organise performance schedules, prevent scheduling conflicts, and provide a festival dashboard. |
| **Performer Management** | Manage performer profiles and lineups, assign performers to stages and schedules, and provide a run-time clock to track performances. |

## Technologies & Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Main programming language |
| Git | Version control |
| GitHub | Collaborative development |
| Visual Studio Code | Development environment |
| Pytest | Test-Driven Development |

## Project Structure

```text
concert-management-system/
│
├── __pycache__/
├── .pytest_cache/
│
├── test_components/
│
├── test_main/
│
├── .gitignore
├── concert_system.py
├── password.txt ( password for staff )
├── README.md
├── test_integration_baseline.py 
├── tickets.txt ( ticket'sdata )
└── vendor.txt  ( vendor's data)
```



---

**Developed by Team B | Van Lang University & Egde Hill University | 2026–2027**
