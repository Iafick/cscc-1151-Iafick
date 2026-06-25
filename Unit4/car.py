class car:
    def __init__(self, make, model, year, mileage=0):
        self.make = make
        self.model = model
        self.year = year
        self._mileage = mileage

    def get_descriptive_name(self,is_usa):
        if is_usa:
            long_name = f"{self.year} {self.make} {self.model}"
        else:
            long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
    def read_odometer(self):
        print(f"This car has {self._mileage} miles on it.")

        def update_odometer(self, new_mileage):
            self._mileage = new_mileage