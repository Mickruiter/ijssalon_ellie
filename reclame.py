from algemene_functies import mijn_functie_2

def aanbieding_1(smaak, prijs, korting):
    prijs_na_korting = prijs * (1 - korting)
    uitvoer = f"vandaag in de aanbieding: emmertje ijs (1 liter) in de smaak {smaak}, van {prijs} euro voor {prijs_na_korting} euro"
    return uitvoer
print(aanbieding_1("aardbei", 4, 0.1))

def inkomsten_totaal(inkomsten, btw=0.09):
    totaal = 0
    for bedrag in inkomsten:
        totaal += bedrag
    btw_bedrag = totaal * btw
    return f" het totaal van alle inkomsten van deze week is {totaal} euro, waarover {btw_bedrag} euro btw betaald dient te worden"

print(inkomsten_totaal([220, 430, 125, 160, 205, 90, 345]))

def laag_en_hoog(mijn_lijst):
    laagste = min(mijn_lijst)
    hoogste = max(mijn_lijst)
    return laagste, hoogste
print(laag_en_hoog([220, 430, 125, 160, 205, 90, 345]))

def gemiddelde(mijn_lijst):
    totaal = sum(mijn_lijst)
    aantal = len(mijn_lijst)
    return totaal / aantal
print(f"de gemiddelde inkomsten van deze week zijn {gemiddelde([220, 430, 125, 160, 205, 90, 345])} euro")

numbers = [10,5,3,2,1,9]
def meervoudig(invoer_lijst):
    numbers = 10,5,3,2,1,9
    invoer_lijst = laag_en_hoog(invoer_lijst)
    return invoer_lijst
print(meervoudig(numbers))

def combinatie(invoer_lijst_2):
    kort_lijst = laag_en_hoog(invoer_lijst_2)
    return mijn_functie_2(*kort_lijst)
print(combinatie([10,5,3,2,1,9]))


    




