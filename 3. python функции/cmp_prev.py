last, lastlast = 0, 0

def cmp_prev(val):
    global last, lastlast
    res = val > last + lastlast
    lastlast = last
    last = val
    return res