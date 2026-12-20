# Pelaajien kyselykieli

Kyselykielellä voi muodostaa pelaajiin kohdistuvia ehtoja ja yhdistää niitä
loogisilla operaattoreilla. `query_parser.parse` muuntaa kyselymerkkijonon
matcher-olioksi, jota voi käyttää esimerkiksi `Statistics.matches`-metodissa.

## Kyselykielen syntaksi

Kieliopin yksinkertaistettu kuvaus:

```text
kysely      ::= tai-lauseke
tai-lauseke ::= ja-lauseke ("or" ja-lauseke)*
ja-lauseke  ::= ei-lauseke ("and" ei-lauseke)*
ei-lauseke  ::= "not" ei-lauseke | perusehto
perusehto   ::= "(" kysely ")" | ehto
ehto        ::= "team" "=" joukkue
              | ominaisuus (">=" | "<") kokonaisluku
```

Loogisten operaattorien etusijajärjestys on `not`, sitten `and` ja lopuksi
`or`. Sulkeilla voi muuttaa laskentajärjestystä. Operaattorit kirjoitetaan
pienillä kirjaimilla.

| Ehtotyyppi | Esimerkki | Merkitys |
| --- | --- | --- |
| Joukkue | `team = NYR` | Pelaajan joukkue on NYR. |
| Vähintään | `goals >= 10` | Ominaisuuden arvo on vähintään 10. |
| Alle | `assists < 5` | Ominaisuuden arvo on alle 5. |
| Kieltävä ehto | `not team = NYR` | Pelaaja ei ole NYR:n joukkueessa. |
| AND | `goals >= 10 and assists >= 5` | Molemmat ehdot toteutuvat. |
| OR | `team = NYR or team = PHI` | Ainakin toinen ehto toteutuu. |

Numeroehtojen ominaisuuksia voivat olla pelaajaolion numeeriset attribuutit,
kuten `goals`, `assists` ja laskettu `points`. Joukkueen nimi on yksi
tunniste, esimerkiksi `NYR`. Numeerinen arvo kirjoitetaan kokonaislukuna.

### Esimerkkejä

```text
team = NYR and goals >= 10 and goals < 20
```

Valitsee NYR:n pelaajat, joilla on vähintään 10 mutta alle 20 maalia.

```text
not (team = NYR or goals < 10)
```

Valitsee pelaajat, jotka eivät ole NYR:stä eivätkä alita kymmenen maalin
rajaa.

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

Koska `and` sitoo vahvemmin kuin `or`, tämä vastaa kahta vaihtoehtoista
ryhmää: (PHI ja vähintään 10 syöttöpistettä ja alle 10 maalia) tai (EDM ja
vähintään 50 tehopistettä).

Kysely otetaan käyttöön näin:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10")
players = statistics.matches(matcher)
```

Virheellinen kysely aiheuttaa `ValueError`-poikkeuksen. `parse` vaatii
syötteeksi merkkijonon ja aiheuttaa muun tyyppisellä syötteellä
`TypeError`-poikkeuksen.

## Toteutuksen rakenne

Parseri tokenisoi merkkijonon säännöllisellä lausekkeella. Rekursiivisen
laskeutumisen metodit käsittelevät operaattorit etusijajärjestyksessä:
`_parse_or` kutsuu `_parse_and`-metodia, joka kutsuu `_parse_not`-metodia.
Perusehdot ja sulkeet käsitellään `_parse_primary`-metodissa. Sulkeiden
sisällä aloitetaan uuden kyselyn jäsennys, joten sama kielioppi toimii myös
ryhmitellyissä ilmauksissa.

Jäsentämisen aikana parseri rakentaa `QueryBuilder`-oliolla matcher-puun.
Lopuksi `build()` palauttaa puun juuren. Jokaisella matcherilla on
`test(player)`-metodi, ja `And`, `Or` sekä `Not` yhdistävät ehtojen tulokset.

```mermaid
flowchart TD
    A["Kyselymerkkijono"] --> B["Tokenisointi: tunnisteet, luvut ja operaattorit"]
    B --> C["_parse_or"]
    C --> D["_parse_and"]
    D --> E["_parse_not"]
    E --> F["_parse_primary: sulkeet tai ehto"]
    F --> G["QueryBuilder muodostaa matcher-puun"]
    G --> H["build() palauttaa matcher-olion"]
    H --> I["matcher.test(player)"]
```

Operaattorien etusija näkyy parserin kutsurakenteessa:

```mermaid
flowchart BT
    O["or: _parse_or"] --> A["and: _parse_and"]
    A --> N["not: _parse_not"]
    N --> P["ehto tai sulkeistettu kysely: _parse_primary"]
```
