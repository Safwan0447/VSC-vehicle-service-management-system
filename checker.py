"""Checker module for the vehicle service center"""

import re

class Checker:
    # intialize the class with function to check
    
    def __init__(self):
        #pattern of each input
        self.plate_pattern = "^[A-Z]{1,3}-[A-Z]{1,2} [0-9]{1,4}$"
        self.model_pattern = "^[A-Za-z0-9 -]{2,20}$"
        self.name_pattern = "^[A-Za-z ]{2,30}$"
        self.phone_pattern = "^[+]?[0-9]{7,15}$"
        self.year_pattern = "^(19|20)[0-9]{2}$"
        self.hour_pattern = "^[7-9]$"

    def check_plate(self, text):
        # ex : B-XY 1234
        return re.match(self.plate_pattern, text.upper()) is not None

    def check_model(self,text):
        return re.match(self.model_pattern , text) is not None

    def check_name(self,text):
        return re.match(self.name_pattern,text) is not None

    def check_phone(self,text):
        if text == "":
            return True
        return re.match(self.phone_pattern,text) is not None


    def check_hour(self, text):
        # Normal service drop-off is 7, 8 or 9 am only
        return re.match(self.hour_pattern, text) is not None

    def check_choice(self, text, allowed):
        # allowed is a range like "0-5"
        pattern = "^[" + allowed + "]$"
        return re.match(pattern, text) is not None  

if __name__ == "__main__":
    # Small self-test
    check = Checker()
    print(check.check_plate("b-xy 1234"), check.check_plate("BXY1234"))
    print(check.check_name("Anna Meyer"), check.check_name("A1"))
    print(check.check_phone("0151234567"), check.check_phone("12ab"))
    print(check.check_phone(""))
    print(check.check_hour("8"), check.check_hour("10"))
    print(check.check_choice("3", "0-5"), check.check_choice("9", "0-5"))
    print(check.check_model("VW Golf"), check.check_model("x"))