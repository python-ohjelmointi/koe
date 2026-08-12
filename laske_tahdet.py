"""
Laske tähdet

Tehtäväsi on toteuttaa funktio `laske_tahdet`, joka saa parametrinaan tuotearvostelun
merkkijonona ja laskee, kuinka monta tähteä arvostelussa on. Funktion tulee palauttaa
tähtien määrän kokonaislukuna.

Arvostelussa tähdet esitetään "⭐" -merkillä ja arvostelu voi sisältää myös mitä
tahansa muita merkkejä, esimerkiksi "Hyvä kurssi ⭐⭐⭐⭐⭐" tai "Huono palvelu ⭐":

    >>> laske_tahdet("Hyvä kurssi ⭐⭐⭐⭐⭐")
    5

    >>> laske_tahdet("Huono palvelu ⭐")
    1

Tähdet voivat esiintyä missä tahansa kohdassa arvostelua, eikä niiden tarvitse olla peräkkäin.
Esimerkiksi seuraava arvostelu sisältää kolme tähteä:

    >>> laske_tahdet("Hyvä kurssi ⭐ + ⭐ + ⭐! Tein kovasti töitä.")
    3

Jos arvostelussa ei ole lainkaan tähtiä, funktion tulee palauttaa 0:

    >>> laske_tahdet("Nolla tähteä 💩.")
    0

Huomaa, että funktio ei saa tulostaa mitään, vaan tähtien määrä täytyy palauttaa paluuarvona:

    >>> laske_tahdet("⭐⭐") == 2     # älä tulosta, vaan palauta!
    True


Huomaa myös, että tähtiä voi olla tavattoman paljon:

    >>> laske_tahdet("⭐" * 1_000_000)
    1000000


Jos kirjoitat omia testejä tai kokeiluja, toteuta ne if __name__ -lohkon sisään.
"""

# voit käyttää tätä merkkijonoa apuna, mutta voit myös käyttää suoraan ⭐-merkkiä
TAHTI = "⭐"

def laske_tahdet(arvostelu: str) -> int:
    """
    Toteuta ratkaisusi tänne.
    """


if __name__ == "__main__":
    # Jos kirjoitat omia testejä tai kokeiluja, toteuta ne if __name__ -lohkon sisään.
    # Voit myös halutessasi poistaa tämän if-lohkon.
    #
    # Lisäksi suosittelemme hyödyntämään yllä olevaan tehtäväkuvaukseen sisältyviä doctest-
    # testejä. Alla olevat rivit suorittavat tehtävänannon testit, kun tämä tiedosto ajetaan:

    import doctest
    doctest.testmod(verbose=True)
