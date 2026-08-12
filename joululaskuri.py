"""
Joululaskuri

Kirjoita funktio `joululaskuri(paivamaara)`, joka laskee jäljellä olevien öiden määrän ennen jouluaattoa.

Funktiolle annetaan parametri `paivamaara`, joka on aina merkkijono, muodossa "pp.kk.vvvv". Päivä, kuukausi
ja vuosi on siis erotettu pisteillä, esimerkiksi "01.12.2026".

Funktion tulee hyödyntää annettua päivämäärää ja palauttaa teksti alla olevien sääntöjen mukaisesti,
esimerkiksi "23 yötä jouluun".

Tehtävästä voi saada myös osittaisia pisteitä, jos kaikki erikoistapaukset eivät ole toteutettuina,
mutta osa testeistä menee läpi.


# Joulukuun päivät ennen jouluaattoa (1.-23.12.)

Joulukuussa ennen jouluaattoa funktion tulee palauttaa merkkijono, jossa kerrotaan montako yötä
jouluaattoon on jäljellä. Jos öitä on vain yksi, paluuarvo on "yksi yö jouluun":

    "X yötä jouluun" (normaalitapaus, esim. "11 yötä jouluun")
    "yksi yö jouluun" (erikoistapaus, kun jouluun on 1 yö)

Esimerkit:

    >>> joululaskuri("13.12.2026")
    '11 yötä jouluun'

    >>> joululaskuri("23.12.2026")  # erikoistapaus: yksi yö jouluun
    'yksi yö jouluun'


# Jouluaatto

Jos funktiolle annettu päivämäärä on jouluaatto (24.12.), tulee funktion palauttaa teksti "hyvää joulua!"

    >>> joululaskuri("24.12.2026")  # jouluaatto
    'hyvää joulua!'


# Joulukuun päivät jouluaaton jälkeen (25.-31.12.)

Jos funktiolle annettu päivämäärä on joulukuussa jouluaaton jälkeen, tulee funktion palauttaa
teksti "joulu meni jo".

    >>> joululaskuri("26.12.2026")
    'joulu meni jo'

    >>> joululaskuri("31.12.2026")
    'joulu meni jo'


# Muut kuukaudet (joulukuun ulkopuolella)

Jos annettu päivämäärä ei ole joulukuussa, funktion tulee palauttaa teksti "jouluun on vielä aikaa".

    >>> joululaskuri("01.01.2026")
    'jouluun on vielä aikaa'

    >>> joululaskuri("15.06.2026")
    'jouluun on vielä aikaa'


Funktiosi täytyy toimiva millä tahansa vuosiluvuilla ja laskea aina joulukuussa öitä annetun
vuoden jouluaattoon (voit siis jättää vuosiluvun huomioimatta laskennassa):

    >>> joululaskuri("20.12.2026")
    '4 yötä jouluun'

    >>> joululaskuri("10.12.2049")
    '14 yötä jouluun'


Huomaa, että funktiosi ei saa tulostaa mitään, vaan sen tulee aina palauttaa merkkijono.

    >>> joululaskuri("20.12.2026") == '4 yötä jouluun'  # palauta teksti, älä tulosta
    True


Vinkit:

* Päivämäärän osat voidaan pilkkoa joko pisteiden kohdalta (esim. paivamaara.split('.')) tai poimia
  merkkijonon osajonoina (esim. paivamaara[0:2]).

* Voit olettaa, että annettu päivämäärä on aina oikeassa muodossa ja kelvollinen. Päivämäärät ovat
  myös aina yhtä pitkiä, ja tarvittaessa päivä- ja kuukausiosat sisältävät etunollan: "01.01.2026".

* Vuosiluvulla ei ole merkitystä laskennassa, joten voit jättää sen huomioimatta.

* Vain joulukuun päivillä on merkitystä laskennassa. Jos kuukausi on jokin muu kuin 12,
  voit palauttaa suoraan "jouluun on vielä aikaa".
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
