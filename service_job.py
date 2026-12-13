"""SERVICE JOB CLASS WITH FUNCTIONS RELATED LIKE PRICE , TEAM AND STATUS"""

#fixing a  tax rate for the bill generation(general tax rate)
tax_rate = 0.19

#Job types
MAJOR = "Major"
NORMAL = "Normal"

# job status values
IN_PROGRESS = "In Progress"
DONE = "Done"
PAID = "Paid"

# Menu number: (service name, job type, price in euro)
SERVICES = {
    "1": ("Parts replace", MAJOR, 450.0),
    "2": ("Accident repair", MAJOR, 900.0),
    "3": ("Paint job", MAJOR, 700.0),
    "4": ("KM service and check-up", NORMAL, 120.0),
    "5": ("Tires check and replace", NORMAL, 200.0),
    "6": ("Sensor check-up", NORMAL, 80.0),
}

class Service:

    #initalize
    def __init__(self, job_id, vehicle, key, team_index, team_name):
        # Look up the service data with the menu number
        self.job_id = job_id
        self.key = key
        self.vehicle = vehicle
        self.service = SERVICES[key][0]
        self.job_type = SERVICES[key][1]
        self.price = SERVICES[key][2]
        self.team_index = team_index
        self.team_name = team_name
        self.status = IN_PROGRESS

    def is_major(self):
        #for major 
        return self.job_type == MAJOR

    def get_pickup_message(self):
        #for major : advisor will call , normal : fixed pick up time
        if self.is_major():
            return "We will contactyou when your car is ready. "
        else :
            return "Pick up today between 5 pm and 7pm."

    def get_tax(self):
        # round off 
        return round(self.price * tax_rate, 2)

    def get_total(self):
        #price +  VAT
        return round(self.price + self.get_tax(), 2)

    def is_finished(self):
        #Done or finish
        return self.status != IN_PROGRESS

    def mark_done(self):
        self.status = DONE

    def mark_paid(self):
        self.status = PAID

if __name__ == "__main__":
    # Small self-test (fake car, so no import needed)
    job = Service(1, "fake car", "3", 0, "Team 1", "Any time")
    print(job.service, job.job_type, job.price)
    print(job.get_pickup_message())
    print(job.get_tax(), job.get_total())
    print(job.is_finished())
    job.mark_done()
    print(job.status, job.is_finished())
    job.mark_paid()
    print(job.status)
    small = Service(2, "fake car", "6", 1, "Team 2", "8 am")
    print(small.get_pickup_message())
    print(small.get_total())