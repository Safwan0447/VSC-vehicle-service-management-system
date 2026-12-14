# VSC-vehicle-service-management-system

# Vehicle Service Center 
 This is a command line application written in Python that takes care of car service bookings, team assignments, job status updates, and receipts for payment.

## Features
- **Add Vehicle Job:** Registers a car (plate, model, owner, optional phone), assigns one of 6 advisor/mechanic teams, and enforces morning drop-off hours (7–9 AM) for normal services.
- **Search Vehicle:** Looks up active or past service records by license plate.
- **Complete Job:** Marks an in-progress job as `Done` and releases the assigned team for new bookings.
- **Billing & Receipt:** Calculates subtotal, 19% VAT, and total amount for completed jobs and prints a formatted receipt.
- **Daily Report:** Displays counts of total, in-progress, completed, and paid jobs alongside total revenue (including VAT) and available teams.

## Project Structure
- `main.py` — Entry point that initializes and starts the application.
- `system.py` — `System` class coordinating menu flow, team availability, job lifecycle, and daily summaries.
- `vehicle.py` — `Vehicle` class storing license plate, model, owner details, and plate-matching logic.
- `service_job.py` — `ServiceJob` class and service catalog constants managing job status (`In Progress`, `Done`, `Paid`), pricing, and VAT calculations.
- `checker.py` — `Checker` class validating plates, names, phone numbers, drop-off hours, and menu choices using `re`.
- `input_handler.py` — `InputHandler` class handling CLI prompts and validation retry loops.
- `display.py` — `Display` class formatting menus, service lists, job cards, payment receipts, and reports.

## Requirements
- Python 3.x (uses only standard library modules: `re`).
- A python IDE 

## How to Run
1. Open a terminal in the project folder (`VSC`).
2. Run the program:
   ```bash
   python main.py
