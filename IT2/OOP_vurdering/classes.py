import math


class Bil:
  def __init__(self, regnummer : str, eiernavn : str, tlf : int):
    """ En bil bør ha et registreringsnummer på formatet 'AA12345' et eiernavn, og et telefonnummer på formatet '11111111' """


    if len(regnummer) != 7:
      raise ValueError("Registreringsnummer må ha 7 tegn")
    if not regnummer[:2].isalpha():
      raise ValueError("De to første tegnene må være bokstaver")
    if not regnummer[2:].isdigit():
      raise ValueError("De fem siste tegnene må være siffer")
    if tlf < 10000000 or tlf > 99999999:
      raise ValueError("Telefonnummer må ha 8 siffer og ikke starte på 0")

    self.regnummer = regnummer
    self.eiernavn = eiernavn.capitalize()
    
    self.tlf = tlf

  def __str__(self):
    return f"{self.regnummer}, {self.eiernavn}, {self.tlf}"


class Faktura:
  neste_id = 1
  def __init__(self, bil : object, ankomst : int, avreise : int, pris : int):
    """En faktura skal vite om bilen, tidspunktene bilen ankom og dro, og prisen den skal fakturere for"""
    self.id = Faktura.neste_id
    Faktura.neste_id += 1

    self.bil = bil
    self.ankomst = ankomst
    self.avreise = avreise
    self.pris = pris 

  def __str__(self):
    return f"Faktura {self.id}: {self.bil.regnummer} ({self.bil.eiernavn}, {self.bil.tlf}), {self.ankomst}-{self.avreise}, {self.pris} kr"




class Parkeringshus:

  KAPASITET = 20
  APNER = 6
  STENGER = 23
  PRIS_PER_TIME = 50
  MAKS_PRIS = 500

  def __init__(self):
    """Et parkeringshus er et hus, ikke noe spesielt med det"""
    self.parkerte = {}
    self.fakturaer = []



  def kjor_inn(self, bil : object, tid : float):
    inn = int(tid)

    if len(self.parkerte) >= self.KAPASITET:
      raise IndexError("For mange biler")
    if bil.regnummer in self.parkerte:
      raise IndexError("Bilen står allerede inni") # Er IndexError riktig?
    if inn < self.APNER or inn >= self.STENGER:
      raise ValueError("Utenfor åpningstider") # Er ValueError riktig?

    self.parkerte[bil.regnummer] = (bil, inn)

  def kjor_ut(self, bil: object, tid : float):
    ut = math.ceil(tid)

    if bil.regnummer not in self.parkerte:
      raise IndexError("Bilen står ikke inni") # Er IndexError riktig?

    lagret_bil, inn = self.parkerte[bil.regnummer]

    if ut > self.STENGER:
      raise ValueError("Du kan ikke stå etter stengetid")
    if ut < inn:
      raise ValueError("Du kan ikke dra før du kommer")

    timer = ut - inn
    if timer < 1:
      timer = 1

    pris = timer * self.PRIS_PER_TIME
    if pris > self.MAKS_PRIS:
      pris = self.MAKS_PRIS

    faktura = Faktura(bil, inn, ut, pris)
    self.fakturaer.append(faktura)

    del self.parkerte[bil.regnummer]

    return faktura

  
  def ledige_plasser(self):
    return self.KAPASITET - len(self.parkerte)

  def biler_i_huset(self):
    biler = []

    for regnr in self.parkerte:

      bil, inn = self.parkerte[regnr]
      biler.append(bil)
    return biler


  

hus = Parkeringshus()
bil = Bil("AB12345", "abcdef", 91234567)
hus.kjor_inn(bil, 7.5)
print(hus.ledige_plasser())   # 19
print(hus.kjor_ut(bil, 9.2))  # 7-10, 150 kr
print(hus.ledige_plasser())   # 20