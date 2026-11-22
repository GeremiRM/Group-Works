# Rectangle Class
class Rectangle: 
    
    # Initializer
    def __init__(self, length, width):
        # Length of Rectangle
        self.__length = length
        
        # Width of Rectangle
        self.__width = width
        
    # Sets length 
    def set_length(self, length): 
        self.__length = length
        
    # Sets width
    def set_width(self, width): 
        self.__width = width
    
    # Returns length * width = area
    def get_area(self): 
        return self.__length * self.__width 
    
    # Print Length and Width of Rectangle
    def __str__(self): 
        return f'Length: {self.__length} feet ; Width: {self.__width} feet'
    
    # Returns sum of the areas of two Rectangles 
    def __add__(self, other): 
        return self.get_area() + other.get_area()
    

        
