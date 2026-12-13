"""Display module for the Vehicle service center with related functions"""

# Width of lines and boxes
WIDTH = 44

class Display:
    def __init__(self):
        self.double_line = "=" * WIDTH
        self.single_line = "-" * WIDTH  

    def show_menu(self):
        print ("\n")
        print(self.double_line)
        print("VEHICLE SERVICE CENTER".center(WIDTH))
        print(self.double_line)
        print("1. Add car")
        print("2. Search car (done or not)")
        print("3. Complete a job")
        print("4. Pay")
        print("5. Report")
        print("0. Exit")
    def show_services(self, services):
        # services is the SERVICES dictionary
        print()
        print("Services:")
        for key in services:
            name, job_type, price = services[key]
            print(f"{key}. {name} ({job_type}) - {price:.2f} EUR")

    def show_job(self, job):
        # Finished line answers "done or not"
        if job.is_finished():
            finished = "Yes"
        else:
            finished = "No"
        print()
        print(self.single_line)
        print(f"Job #{job.job_id}  [{job.status}]")
        print("Car      : " + job.vehicle.get_label())
        print("Owner    : " + job.vehicle.get_owner_info())
        print(f"Service  : {job.service} ({job.job_type})")
        print("Team     : " + job.team_name)
        print("Finished : " + finished)
        print(self.single_line)

    def show_receipt(self, job):
        print()
        print(self.double_line)
        print("PAYMENT RECEIPT".center(WIDTH))
        print(self.double_line)
        print(f"Job      : #{job.job_id}")
        print("Car      : " + job.vehicle.get_label())
        print("Owner    : " + job.vehicle.owner)
        print("Service  : " + job.service)
        print(f"Price    : {job.price:.2f} EUR")
        print(f"VAT      : {job.get_tax():.2f} EUR")
        print(self.single_line)
        print(f"TOTAL    : {job.get_total():.2f} EUR")
        print("Status   : " + job.status)
        print(self.double_line)
        print("Thank you!".center(WIDTH))

    def show_report(self, total, in_progress, done, paid, income, free):
        print()
        print(self.double_line)
        print("DAILY REPORT".center(WIDTH))
        print(self.double_line)
        print(f"Total jobs        : {total}")
        print(f"In progress       : {in_progress}")
        print(f"Done, not paid    : {done}")
        print(f"Paid              : {paid}")
        print(f"Income (with VAT) : {income:.2f} EUR")
        print(f"Free teams        : {free}")
        print(self.double_line)


if __name__ == "__main__":
    # Small self-test with a real car and job
    from vehicle import Vehicle
    from service_job import Service

    car = Vehicle("B-XY 1234", "VW Golf", 2012, "Anna Meyer", "0151234567")
    job = Service(1, car, "3", 0, "Team 1: Anna + Karl", "Any time")
    job.mark_done()
    screen = Display()
    screen.show_menu()
    screen.show_services({"3": ("Paint job", "Major", 700.0)})
    screen.show_job(job)
    job.mark_paid()
    screen.show_receipt(job)
    screen.show_report(5, 2, 1, 2, 1666.0, 4)
