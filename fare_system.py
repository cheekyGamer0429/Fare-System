# CS3 Pair Assessment: Fare System
# Authors: (write your full names here)
# Section: Cesium

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for every public vehicle."""
  
    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
    
    def get_plate_number(self):
        return self.__plate_number
    
    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number

    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity: float):
        if capacity.is_integer() == True:
            if capacity > 0:
                self.__capacity = capacity
            else:
                print("Invalid Capacity")
        else:
            print("Invalid Capacity")

    @abstractmethod
    def compute_fare(self, distance_km):
        pass
    
    @abstractmethod
    def describe(self):
        pass
    
# ===== Jeepney class (Developer A) =====
    
# ===== Tricycle class (Developer B) =====
    
# ===== Test code (Part 6 only) =====
