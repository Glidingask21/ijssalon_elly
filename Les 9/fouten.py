import math
def discriminant (a,b,c):  
    try:
        D1 = (-b + math.sqrt (b**2 - 4*a*c))/(2*a)
        D2 = (-b - math.sqrt (b**2 - 4*a*c))/(2*a)
    except: 
        D1 = "geen oplossing"
        D2 = "geen oplossing"
    uitvoer = [D1,D2]
    return uitvoer
d = int(input ("Voor de formule ax^2 + bx + c: geef a"))
e = int(input ("Voor de formule ax^2 + bx + c: geef b"))
f = int(input ("Voor de formule ax^2 + bx + c: geef c"))
print (discriminant(d,e,f))
uitkomst = discriminant (d,e,f)
D1 = uitkomst[0]
D2 = uitkomst[1]
print (f"We gaan een wiskundige vergelijking oplossen. De waarde van a is {d}, de waarde van b is {e}, de waarde van c is {f}. De uitkomst van de vergelijking is {D1}, of {D2}.")
