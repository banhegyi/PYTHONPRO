
nevek = ['peter', 'Kati', 'Lajos', 1, 1, True]
print(nevek[1:3])

szoveg = 'Hello world'
print(len(szoveg))

mondat = 'A szó többszörös sőt elég hosszúra sikerült'
szavak: list[str] = mondat.split()
print(len(szavak))

# egy adott listát fordítsunk meg
lista: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lista.sort(reverse=True)
print(lista)

# az üres karaktereket szedjök ki egy stringból
szoveg = '   peter   '
szoveg2 = str(szoveg.split())
print(szoveg2, type(szoveg2), type(szoveg))


#listában keresünk egy adott betűt
fruits = ['alma', 'dió', 'meggy', 'citrom']
newlist = []

for x in fruits:
    if "y" in x:
        newlist.append(x)
print(newlist)
print(fruits)

a, b, c = 3, 5, 7
print('a=', a, 'b=', b, 'c=', c)

d = b % c
print(d)

print(17 + 3)

h, m, s = 13, 53, 20
print('Éjfél óta eltelt másodpercek száma:', h*3600 + m*60 + s)

a = 20
if a > 100:
    print('a meghaladja a százat')
else:
    print('a nem haladja meg a százat')


a = 0
if (a % 2 == 0):
   print("a páros")
   print("mert 2-vel való osztása esetén a maradék nulla")
else:
   print("a páratlan")

a, b, c, d = 3, 4, 5, 6
print(a, b, c, d)
a, b = b, a
print(a, b, c, d)

a = 0
while (a < 12):
    a = a + 1
    print(a, a**2, a**3)

n = 3
while n < 5:
    print('Hello')
    break

# Fibonacci sor

print()
print('Ez egy Fibonacci sor:', end=" ")

a, b, c = 1, 1, 1
while c < 11 :
    print(b, end=" ")
    a, b, c = b, a+b, c+1 


print()
#kamatos kamat számítás
# a tőke
# b kamat
#c év

a, b, c = 1000000, 1.043, 0

while (c < 20):
    a, b, c, = a*b, b, c+1
    print(c,". év:", end=" ")
    d = int(a)
    print(" {:,}".format(d).replace(",", " "))