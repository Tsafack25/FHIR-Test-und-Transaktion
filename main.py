#print("hallo welt")

#print(7+5)
#print(2.5+1.2)
#print()

#age = 27
#print(age)
#name= "Franck"
#print(name)

#print("Anfang des programms")
#name = input("Bitte deinen Namen eingeben: ")
#print("Mein Name ist " + name)
#age = input("Bitte dein aktuellen Alter eingeben: ")
#print("Mein Alter ist " + age)

#print("Ende des Programms")


#value1 = input("Erste zahl eingeben: ")
#value2 = input("Zweite zahl eingeben: ")
#print(int(value1) + int(value2))
#oder
#value1 = int(input("Erste zahl eingeben: "))
#value2 = float(input("Zweite zahl eingeben: "))
#print(value1 + value2)

#value1 = 5
#value2 = 6
#print(value1)
# oder
#value += 2
#print(value1)

#print(1 < 5) #vergleichsoperatoren
#print(6 <= 6)
#print(5==5)

#age = int(input("bitte gebe dein Alter ein: "))
#if age < 18 :
 #   print("Achtung der Nutzer ist jünger als 18")
#elif age == 18:
 #   print ("Der Nutzer ist exakt 18")
#else:
#    print("Der Nutzer ist volljährig")
#    print("programmend")


#counter = 5
#while counter < 10 :
#    print(" hier steht code ........")
#    counter += 1

#numbers = [3,5,15,17,20]
#print(numbers)
#names = ["janek","franck"]
#print(names)

#names = ["franck","mark","brice","tanja","suzi",4,5,8]
#print(names)
#print(names[6])

#names[0] = "carmel"
#print(names)

#for element in [2,5,9,8]:
 #   print(element)

#for element in range(5, 10):
  #      print(element)

#def say_hello():
 #       print("Hallo franck")
 #       print("Willkommen Zurück")
#say_hello()
#print("test")
#say_hello()

#def say_hello(name):
#        print("Hallo "+name)
#        print("Willkommen Zurück")
#say_hello("franck")

#def say_hello(first_name, last_name):
#        print("Hallo "+first_name +" "+ last_name)
#       print("Willkommen Zurück")
#say_hello("franck","dongmo")

#def maximum(a,b):
 #       if a < b:
        #    return b
   #     else:
  #          return a
#result = maximum(9,55)
#print(result)

def summe():
    nber1 = int(input("gibt die erste zahlt:"))
    nber2 = int(input("gibt die zweite zahlt:"))
    summe = nber1 + nber2
    print(summe)
summe()