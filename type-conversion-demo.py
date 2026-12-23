'''
      Area of a circle          : πr²
      Circumference of a circle : 2πr

      Calculate the area and circumference of a circle
      with a given radius, using 3.14 for π.
'''
pi = 3.14

r = float(input("Radius: "))

area = pi * (r ** 2)
circumference = 2 * pi * r

print("Area: " + str(area) + " Circumference: " + str(circumference))
