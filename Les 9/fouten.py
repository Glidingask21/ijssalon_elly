import math
def discriminant (a,b,c): 
    global D1
    global D2 
    D1 = (-b + math.sqrt (b**2 - 4*a*c))/(2*a)
    D2 = (-b - math.sqrt (b**2 - 4*a*c))/(2*a)
    uitvoer = [D1,D2]
    return uitvoer
d = int(input ("Voor de formule ax^2 + bx + c: geef a"))
e = int(input ("Voor de formule ax^2 + bx + c: geef b"))
f = int(input ("Voor de formule ax^2 + bx + c: geef c"))
print (discriminant (d,e,f))