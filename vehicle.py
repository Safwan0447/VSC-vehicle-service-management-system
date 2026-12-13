""" THIS FILE CONTAINS THE VEHICLE CLASS WHERE ALL THE INPUT DETAILS AND FUNCTIONS ARE DEFINED """

#VEHICLE CLASS
NO_PHONE = "No phone given"
class Vehicle:
    # intialise the class with all details
    
    def __init__(self,plate,model,year,owner,phone):
        self.plate = plate.upper()
        self.model = model 
        self.year = year 
        self.owner = owner
        self.phone = phone

    def get_label(self):
        return f"{self.plate}  {self.model} ({self.year}) "

    def get_owner_info(self):
        phone = self.phone
        if phone == "":
            phone = NO_PHONE
        return f"{self.owner}, {phone}"
        

    def matches_plate(self,text):
        return self.plate == text.strip().upper()

if __name__ == "__main__":
    # Small self-test
    car = Vehicle("b-xy 1234", "VW Golf", 2012, "Anna Meyer", "0151234567")
    print(car.get_label())
    print(car.get_owner_info())
    print(car.matches_plate(" b-xy 1234 "))
    print(car.matches_plate("M-AB 77"))
    nophone = Vehicle("M-AB 77", "Audi A3", 2019, "Tom Berg", "")
    print(nophone.get_owner_info())