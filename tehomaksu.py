"""
Tehomaksu

Tehomaksu on sähkön hinnoittelumalli, jossa sähkönkulutuksen huippuarvo vaikuttaa kuukausittaiseen laskutukseen.
Tehomaksu lasketaan siten, että jokaisen tunnin osalta lasketaan keskimääräinen teho kilowatteina (kW).
Mitä korkeampi yksittäisen tunnin huipputehon arvo on kuukauden aikana, sitä korkeampi on tehomaksu.

Kuvitteellisessa sähköyhtiössämme tehomaksun kohtuullistamiseksi käytetään korkeimman tehon sijasta kolmanneksi
korkeimman tunnin tehoarvoa. Näin yksittäinen kulutushuippu ei vielä nosta tehomaksua kohtuuttomasti.
Kolmanneksi korkein teho kerrotaan vakiolla 2 €/kW, jolloin saadaan kuukausittainen tehomaksu euroina.

Esimerkiksi, jos asiakkaan kolmen suurimman tunnin tehon arvot ovat 5 kW, 7 kW ja 10 kW, on kolmanneksi korkein
teho 5 kW. Tällöin tehomaksu on 5 kW * 2 €/kW = 10 €.

Kirjoita funktio `tehomaksu`, joka saa parametrinaan listan eri tuntien tehoarvoista (kW) ja laskee asiakkaan
tehomaksun edellä esitetyn logiikan sekä vakion perusteella ja palauttaa sen kokonaislukuna.

Voit olettaa, että listassa on aina vähintään kolme arvoa ja että arvot ovat aina kokonaislukuja.
Myös tehomaksu tulee palauttaa kokonaislukuna. Yksinkertaisuuden vuoksi listan ei tarvitse sisältää koko
kuukauden kaikkia tunteja, vaan funktion tulee toimia millä tahansa vähintään kolmen tunnin tehon arvojen listalla.

Esimerkit:

    >>> tehomaksu([5, 7, 10])       # sama kuin yllä olevassa esimerkissä, 5 kW * 2 €/kW = 10 €
    10

    >>> tehomaksu([10, 5, 7])       # luvut voivat olla missä järjestyksessä tahansa (sama kuin yllä)
    10

    >>> tehomaksu([2, 1, 4, 3, 5])  # kolmanneksi korkein on 3: 3 kW * 2 €/kW = 6 €
    6

    >>> tehomaksu([20, 20, 20, 20, 40, 5]) # listassa voi olla toistuvia arvoja (kolmanneksi korkein on 20 kW)
    40

Huomaa, että funktiosi ei saa tulostaa mitään, vaan sen tulee palauttaa tulos paluuarvona:

    >>> tehomaksu([5, 3, 0]) == 0   # funktio palauttaa arvon, ei tulosta sitä
    True

Listassa voi olla myös hyvin paljon arvoja:

    >>> tehomaksu(list(range(1, 100)))  # kolmanneksi korkein on 97: 97 kW * 2 €/kW = 194 €
    194

Voit olettaa, että listassa on aina vähintään kolme arvoa ja että kaikki arvot ovat kelvollisia.
"""


# Toteuta tänne uusi funktio, jonka nimi, parametrit ja paluuarvot
# noudattavat tehtävänantoa.


if __name__ == "__main__":
    """
    Jos kirjoitat omia testejä tai kokeiluja, toteuta ne if __name__
    -lohkon sisään. Voit myös halutessasi poistaa tämän if-lohkon.

    Lisäksi suosittelemme hyödyntämään myös tehtävänantoon sisältyviä doctest-
    testejä. Alla olevat rivit suorittavat testit, kun tämä tiedosto ajetaan:
    """
    import doctest
    doctest.testmod(verbose=True)
