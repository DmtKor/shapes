from abc import ABC, abstractmethod
from math import pi, sqrt

class Shape(ABC):
    """
    Abstract base class for any shape objects. 

    Methods: 
    * __init__(self, *measurements: float) - initialize object using float values from
        *measurements
    * @property measurements(self)
    * @abstractmethod check_measurements(self) - in child classes should be imlpemented and called in __init__
    * @abstractmethod area(self) - should be implemented in child classes, returns area of the shape
    """
    def __init__(self, *measurements: float):
        self.__measurements = measurements

    @property
    def measurements(self):
        return self.__measurements
    
    @abstractmethod
    def check_measurements(self) -> bool:
        """
        Should be called in __init__ automatically
        """
        pass

    @abstractmethod
    def area(self):
        """
        Returns area of the shape
        """
        pass


class Circle(Shape):
    """
    Circle shape

    Methods:
    * __init__(radius: float)
    * check_measurements() - called automatically in __init__
    * area() - returns circle area
    """
    def __init__(self, *measurements):
        """
        Parameters:
            *measurements: float - Radius
        """
        super().__init__(*measurements)
        if not self.check_measurements():
            raise ValueError("*measurements should be a single float value > 0 (radius) for circle")
        self.radius = self.measurements[0]
    
    def check_measurements(self):
        m = self.measurements
        if not len(m) == 1 or not (isinstance(m[0], int) or isinstance(m[0], float)):
            return False
        if self.measurements[0] <= 0:
            return False
        return True

    def area(self):
        return pi * (self.radius**2)
    


class Triangle(Shape):
    """
    Triangle shape

    Methods:
    * __init__(a: float, b: float, c: foat) - initialize using triangle's sides lengths
    * check_measurements() - called automatically in __init__
    * area() - returns triangle area
    * check_right() - check if this triangle contains 90° angle
    """
    def __init__(self, *measurements):
        """
        Parameters:
            *measurements: 3 float values - sides
        """
        super().__init__(*measurements)
        if not self.check_measurements():
            raise ValueError("*measurements should be 3 float values > 0 (side lengths) for triangle")
        self.a = self.measurements[0]
        self.b = self.measurements[1]
        self.c = self.measurements[2]
    
    def check_measurements(self):
        m = self.measurements
        if not len(m) == 3:
            return False
        for side in m:
            if  not (isinstance(side, int) or isinstance(side, float)) or side <= 0:
                return False
        return True
    
    def check_right(self) -> bool:
        """
        Check if triangle contains 90° angle
        """
        max_v = -1
        max_i = None
        for i in range(3):
            if self.measurements[i] > max_v:
                max_v = self.measurements[i]
                max_i = i
        sum = 0
        for i in range(3):
            if i == max_i:
                continue
            sum += self.measurements[i] ** 2
        if sqrt(sum) == self.measurements[max_i]:
            return True
        return False

    def area(self):
        p = (self.a + self.b + self.c) / 2
        return sqrt(p*(p-self.a)*(p-self.b)*(p-self.c))
    

# To add another shape create Shape subclass and add to this dictionary
shapes = {
    "circle": Circle,
    "triangle": Triangle
}

def get_area(shape_type: str, *measurements):
    """
    Returns area of selected shape
    Parameters:
        shape_type: str - shape name (any key from shapes dictionary)
        *measurements: float values, see more in class descriptions
    """
    if shape_type not in shapes.keys():
        raise ValueError("wrong shape name")
    return shapes[shape_type](*measurements).area() # measurements value related problems are handled in 
                                                    # check_measurements methods of each class