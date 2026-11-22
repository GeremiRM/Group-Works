# Import Rectangle class
import rectangle


def main():
    
    # Living Room instance
    living_room = rectangle.Rectangle(10, 20)
    
    # Bedroom instance
    bedroom = rectangle.Rectangle(15, 15)
    
    # Living room dimensions and area
    print(f'Living room dimensions: {living_room}')
    print(f'Living room area: {living_room.get_area()} sq. ft')
    
    # Bedroom dimensions and area
    print(f'Bedroom dimensions: {bedroom}')
    print(f'Bedroom area: {bedroom.get_area()} sq. ft')
    
    # Total area of both
    print(f'Total area is {living_room + bedroom} sq. ft')
    

if __name__ == '__main__':
    main()
