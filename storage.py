"""Storage module for the Vehicle Service Center project. """

# Name of the file in the project folder
FILE_NAME = "jobs.txt"


class Storage:
    """Saves and loads the jobs, one line per job."""

    def __init__(self):
        self.file_name = FILE_NAME

    def make_line(self, job):
        # All details of one job, joined with | into one line
        car = job.vehicle
        parts = [car.plate, car.model, str(car.year), car.owner,
                 car.phone, job.key, str(job.team_index), job.status]
        return "|".join(parts)

    def save(self, jobs):
        # Write all jobs, replacing the old file
        try:
            with open(self.file_name, "w") as file:
                for job in jobs:
                    file.write(self.make_line(job) + "\n")
        except OSError:
            print(">> Could not save the file.")

    def load(self):
        # Give back a list of rows, each row is a list of 8 texts
        rows = []
        try:
            with open(self.file_name, "r") as file:
                for line in file:
                    parts = line.strip().split("|")
                    if len(parts) == 8:
                        rows.append(parts)
        except FileNotFoundError:
            print(">> No saved file yet. Starting empty.")
        finally:
            print(f">> Loaded {len(rows)} saved job(s).")
        return rows


if __name__ == "__main__":
    # Small self-test (uses a test file, then removes it)
    import os
    from vehicle import Vehicle
    from service_job import Service

    car = Vehicle("B-XY 1234", "VW Golf", 2012, "Anna Meyer", "0151234567")
    job = Service(1, car, "3", 0, "Team 1: Anna + Karl")
    storage = Storage()
    storage.file_name = "test_jobs.txt"
    print(storage.make_line(job))
    storage.save([job])
    print(storage.load())
    os.remove("test_jobs.txt")
    print(storage.load())