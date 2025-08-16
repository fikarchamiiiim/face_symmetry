def hitung_range(OldMax, OldMin, NewMax, NewMin, OldValue):
    """Scales a value from one range to another.

    This function takes a value from an old range [OldMin, OldMax] and
    scales it to a new range [NewMin, NewMax].

    Parameters
    ----------
    OldMax : float or int
        The maximum value of the original range.
    OldMin : float or int
        The minimum value of the original range.
    NewMax : float or int
        The maximum value of the target range.
    NewMin : float or int
        The minimum value of the target range.
    OldValue : float or int
        The value to be scaled.

    Returns
    -------
    float
        The scaled value in the new range.
    """
    OldRange = (OldMax - OldMin)  
    NewRange = (NewMax - NewMin)  
    NewValue = (((OldValue - OldMin) * NewRange) / OldRange) + NewMin
    return NewValue

def midpoint(x1,y1,x2,y2):
    """Calculates the midpoint between two points.

    Parameters
    ----------
    x1 : int or float
        The x-coordinate of the first point.
    y1 : int or float
        The y-coordinate of the first point.
    x2 : int or float
        The x-coordinate of the second point.
    y2 : int or float
        The y-coordinate of the second point.

    Returns
    -------
    tuple
        A tuple containing the integer coordinates of the midpoint (x_mid, y_mid).
    """
    x_mid = (x1 + x2)/2
    y_mid = (y1 + y2)/2
    return int(x_mid),int(y_mid)