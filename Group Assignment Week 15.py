# Takes a number and times 
# Returns number multiplied by number of times
# Uses recursion and calculates by summing number
def multiply_times(num, times): 
    
    # Base case
    # If times == 0 (end of recursion) return 0
    if(times == 0): 
        return 0
    
    # Recursive case
    # Sum number by number summed times - 1
    # eg: x = 4, y = 7. 4 + (4 summed 6 times)
    return num + multiply_times(num, times - 1)

def main():
    
    # Initialize number
    number = -1
    
    # Initialize times
    times = -1
    
    # Number input validation
    while number < 0: 
        number = int(input('Enter the value of x: '))
        
        if number < 0: 
            print('Wrong input. Please enter 0 or greater value.')
    
    
    # Times input validation 
    while times < 0: 
        times = int(input('Enter the value of y: '))
        if times < 0:
            print('Wrong input. Please enter 0 or greater value.')
    
    # Get result
    result = multiply_times(number, times)
    
    # Print
    print(f'Product of {number} and {times} is {result}')

if __name__ == '__main__':
    main()
