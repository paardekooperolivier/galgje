def vraagCijfer():
  cijfer = float(input("Voer het cijfer in:"))
  while cijfer < 1.0 or cijfer > 10.0:
    cijfer = float(input("Dat is geen geldig schoolcijfer! Voer het opnieuw in:"))
  return cijfer

#Hoofdprogramma
cijfer1 = vraagCijfer()
cijfer2 = vraagCijfer()
gemiddelde = (cijfer1 + cijfer2) / 2 
print("Je gemiddelde is een " + str(gemiddelde))