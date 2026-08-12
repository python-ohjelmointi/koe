"""
Mittausten tasoitus

"Meluisa" mittari tallentaa lukemia hieman epätasaisesti. Mittarista ja mitattavasta
asiasta riippuen "melu" saattaa olla esimerkiksi hetkellisistä sääolosuhteista tai mittarin
sisäisestä häiriöstä johtuvaa vaihtelua. Tällöin mittauksia voidaan tasoittaa esimerkiksi
laskemalla kullekin lukemalle keskiarvo sen itsensä, edellisen arvon ja seuraavan arvon
keskiarvosta, mikä heikentää hetkellisiä piikkejä ja tekee tuloksista paremmin tulkittavia.

Tehtäväsi on kirjoittaa funktio, joka tasoittaa mittauksia laskemalla kullekin lukemalle
keskiarvon sen itsensä, edellisen arvon ja seuraavan arvon keskiarvosta. Tätä funktiota
voitaisiin käyttää esimerkiksi lämpötilojen, nopeuden, pörssikauppojen tai muun datan
tasoitukseen.

Toteuta funktio tasoita_mittaukset, joka saa parametrinaan listan mittaukset. Listan arvot
ovat kokonaislukuja tai liukulukuja. Funktion tulee muuttaa annettua listaa seuraavasti:

- Kukin keskimmäinen arvo korvataan sen itsensä, edellisen arvon ja seuraavan
  arvon keskiarvolla.
- Ensimmäinen ja viimeinen arvo korvataan niiden itsensä ja ainoan naapurinsa
  keskiarvolla.
- Yhden arvon lista pysyy muuttumattomana. Tyhjä lista pysyy tyhjänä.

# Esimerkkejä

Listan sisältö ennen funktion kutsua ja sen jälkeen:

Ennen             Jälkeen
[2, 8, 2, 8]      [5, 4, 6, 5]
[4, 10]           [7, 7]
[67]              [67]
[]                []

Seuraavat doctest-testit demonstroivat funktion toimintaa:

    >>> mittaukset = [2.0, 8.0, 2.0, 8.0]
    >>> tasoita_mittaukset(mittaukset)
    >>> mittaukset[0]  # keskiarvo luvuista _2_ ja 8
    5.0
    >>> mittaukset[1]  # keskiarvo luvuista 2, _8_ ja 2
    4.0
    >>> mittaukset[2]  # keskiarvo luvuista 8, _2_ ja 8
    6.0
    >>> mittaukset[3]  # keskiarvo luvuista 2 ja _8_
    5.0

    >>> mittaukset = [5.0, 10.0]
    >>> tasoita_mittaukset(mittaukset)
    >>> mittaukset  # molemmat arvot korvataan mittauksen ja naapurin keskiarvolla
    [7.5, 7.5]

    >>> mittaukset = [67.0]
    >>> tasoita_mittaukset(mittaukset)
    >>> mittaukset  # lista pysyy muuttumattomana, koska siinä on vain yksi arvo
    [67.0]

    >>> mittaukset = []
    >>> tasoita_mittaukset(mittaukset)
    >>> mittaukset  # tyhjä lista pysyy tyhjänä
    []

Huom!

* Kaikki keskiarvot lasketaan listan alkuperäisistä arvoista, ei jo muutetuista
arvoista.
* Funktion tulee muuttaa alkuperäistä listaa, ei palauttaa uutta listaa.
* Funktio ei saa palauttaa mitää (paitsi None), eikä se saa tulostaa mitään.
"""


if __name__ == "__main__":
    # Jos kirjoitat omia testejä tai kokeiluja, toteuta ne if __name__ -lohkon sisään.
    # Voit myös halutessasi poistaa tämän if-lohkon.
    #
    # Lisäksi suosittelemme hyödyntämään yllä olevaan tehtäväkuvaukseen sisältyviä doctest-
    # testejä. Alla olevat rivit suorittavat tehtävänannon testit, kun tämä tiedosto ajetaan:

    import doctest
    doctest.testmod(verbose=True)
