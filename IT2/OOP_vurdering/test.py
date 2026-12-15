import random
from classes import Bil, Parkeringshus

BOKSTAVER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def rand_regnr():
  regnr = ""

  for i in range(2):
    regnr = regnr + random.choice(BOKSTAVER)
  for i in range(5):
    regnr = regnr + str(random.randint(0, 9))

  return regnr

def rand_navn():
  navn = ""

  for i in range(6):
    navn = navn + random.choice(BOKSTAVER)

  return navn

def rand_tlf():
  return random.randint(10000000, 99999999)

def rand_car():
  regnr = rand_regnr()
  navn = rand_navn()
  tlf = rand_tlf()

  Bil(regnr, navn, tlf)

biler = []
for i in range(100):
  biler.append(rand_car())