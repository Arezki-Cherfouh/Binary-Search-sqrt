def mySqrt(x: float, precision: float = 1e-7) -> float:
    if x < 0: return None
    if x == 0: return 0
    left = 0.0
    right = max(1.0, float(x))
    while (right - left) > precision:
        m = (left + right) / 2
        msqr = m * m
        if msqr == x:
            return m
        elif msqr < x:
            left = m
        else:
            right = m

    res = (left + right) / 2
    rounded = round(res)
    if abs(rounded * rounded - x) < 1e-12:
        return rounded
    return res
