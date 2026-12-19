---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
1. Käynnistä sovellus komennolla uv run python src/web.py. Sovellus toimii portissa http://127.0.0.1:8000.
2. Testaa sovellusken ominaisuudet selaimessa PLaywright MCP:n avulla.
    2.1. Testaa "Kaksi pelaaja" pelimuoto.
    2.2. Testaa "Rento tekoäly" pelimuoto.
    2.3  Testaa "Haastava tekoäly" pelimuoto.
   Varmista, että jokaisessa pelimoodissa peli päättyy, kun toisella pelajalla on ainakin kahden voitto. 
   Varmista, että virhellinen syöte päättyy pelin.
3. Raportoi tulokset. Kerro mikä ja missä olosuhdessa toimii väärin.
