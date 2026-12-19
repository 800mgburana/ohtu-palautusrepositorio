---
description: Katselmoi koko projektin koodin
agent: plan
---
Katselmoi projektin koodi.
- katselmointi kohdistuu koko projektiin, eikä sitä saa rajata git diffiin eli viimeisimpiin muutoksiin
- agentti muodostaa ensin luettelon projektin kaikista lähdekoodi- ja testitiedostoista ja käy jokaisen läpi
- agentti tekee katselmoinnin itse, eikä delegoi sitä aliagentille
- agentti ei muuta tiedostoja katselmoinnin aikana
- jokainen näkökulma käsitellään omassa osiossaan, ja jos jostain näkökulmasta ei löydy huomautettavaa, se kerrotaan perusteluineen
- jokaisesta löydöksestä kerrotaan tiedosto ja rivit sekä korjausehdotus
- raportin lopussa luetellaan kaikki läpikäydyt tiedostot
- katselmoinnin tulee tarkastellam ainakin seuraavia asioita:
    - toisteisuus
    - turhat riippuvuudet
    - testien kattavuus ja laatu
    - tietoturva, esim. onko sovellus käynnistetty debug=True-asetuksella, onko koodissa kovakoodattuja salaisuuksia ja validoidaanko käyttäjän syöte
