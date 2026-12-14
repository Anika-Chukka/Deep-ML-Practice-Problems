import math
def distance(a, b):
    if len(a)==2 and len(b)==2:
        x=math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
    else:
        x=math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2)
    return x
