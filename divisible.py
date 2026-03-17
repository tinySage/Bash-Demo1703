"""Functions to work with divisibility"""
def is_divisible(x,y):
    """Check if a number is divisible by another number.
    
    Args:
        x (int): The number to be divided.
        y (int): The number to divide by.
        
    Returns:
        bool: True if x is divisible by y, False otherwise.
    Raises: 
        :obj: 'ZeroDivisionError' if y is 0.
    """
    if x % y == 0:
        return True
    else:
        return False
    