"""Main class with the while loop and related functions"""

from inputs import Inputs
from storage import Storage
from vehicle import Vehicle
from service_job import Service, SERVICES, NORMAL
from service_job import IN_PROGRESS, DONE, PAID
from display import Display
# sample team (service advisor and mechanic)
TEAMS = [
    ("Anna", "Smith"),
    ("Lena", "Ben"),
    ("Clara", "Rushf"),
    ("Sofia", "David"),
    ("Emma", "John"),
    ("Mia", "Karl"),
]

class System:
    """Menu and rules of the service center."""

    def __init__(self):
        self.jobs = []
        self.busy = [False] * len(TEAMS)
        self.inputs = Inputs()
        self.display = Display()
        self.storage = Storage()
        self.load_jobs()

    def make_team_name(self, team):
        advisor, mechanic = TEAMS[team]
        return f"Team {team + 1}: {advisor} + {mechanic}"

    def load_jobs(self):
        # stores and load 
        for row in self.storage.load():
            plate, model, year, owner, phone, key, team, status = row
            car = Vehicle(plate, model, year, owner, phone)
            team = int(team)
            job = Service(len(self.jobs) + 1, car, key, team,
                          self.make_team_name(team))
            job.status = status
            self.jobs.append(job)
            if status == IN_PROGRESS:
                self.busy[team] = True

    def find_job(self, plate):
        # find the job using car number plate
        for job in self.jobs:
            if job.vehicle.matches_plate(plate) and job.status != PAID:
                return job
        return None

    def make_car(self, plate):
        # input car details
        model = self.inputs.ask_model()
        year = self.inputs.ask_year()
        owner = self.inputs.ask_name()
        phone = self.inputs.ask_phone()
        return Vehicle(plate, model, year, owner, phone)

    def choose_service(self):
        # choose a service 
        self.display.show_services(SERVICES)
        return self.inputs.ask_choice("Choose service (1-6): ", "1-6")

    def start_job(self, car, key):
        # give a team for a job
        team = self.busy.index(False)
        job = Service(len(self.jobs) + 1, car, key, team,
                      self.make_team_name(team))
        self.jobs.append(job)
        self.busy[team] = True
        self.display.show_job(job)
        print(" " + job.get_pickup_message())

    def add_job(self):
        if False not in self.busy:
            print(" All teams are busy. Try later.")
            return
        plate = self.inputs.ask_plate()
        if self.find_job(plate) is not None:
            print(" This car already has an open job.")
            return
        car = self.make_car(plate)
        key = self.choose_service()
        self.start_job(car, key)

    def complete_job(self):
        job = self.find_job(self.inputs.ask_plate())
        if job is None:
            print(" No open job for this plate.")
        elif job.status == DONE:
            print(" Already done. Use Pay.")
        else:
            job.mark_done()
            self.busy[job.team_index] = False
            print(" Job done. " + job.get_pickup_message())

    def search_car(self):
        plate = self.inputs.ask_plate()
        found = False
        for job in self.jobs:
            if job.vehicle.matches_plate(plate):
                self.display.show_job(job)
                found = True
        if not found:
            print(" Car not found.")

    def pay_job(self):
        job = self.find_job(self.inputs.ask_plate())
        if job is None:
            print(" No open job for this plate.")
        elif job.status == IN_PROGRESS:
            print(">> Car is not done yet.")
        else:
            job.mark_paid()
            self.display.show_receipt(job)

    def show_report(self):
        counts = {IN_PROGRESS: 0, DONE: 0, PAID: 0}
        income = 0.0
        for job in self.jobs:
            counts[job.status] += 1
            if job.status == PAID:
                income += job.get_total()
        self.display.show_report(len(self.jobs), counts[IN_PROGRESS],counts[DONE], counts[PAID], income,self.busy.count(False))

    def run(self):
        running = True
        while running:
            self.display.show_menu()
            choice = self.inputs.ask_choice("Choose (0-5): ", "0-5")
            if choice == "1":
                self.add_job()
            elif choice == "2":
                self.search_car()
            elif choice == "3":
                self.complete_job()
            elif choice == "4":
                self.pay_job()
            elif choice == "5":
                self.show_report()
            else:
                print(">> Goodbye.")
                running = False
            # Save after every menu choice
            self.storage.save(self.jobs)


def main():
    System().run()


if __name__ == "__main__":
    main()