# Tko odlučuje o Pythonu?

Analiza procesa kojim se mijenja jezik Python: tko predlaže, tko odlučuje, koliko to traje i što se promijenilo
kada je projekt promijenio upravljanje. Izvor je svih 749<!--=svi--> Python Enhancement Proposala (PEP-ova) i njihova Git
povijest od 2000. godine.

## Glavni nalazi

- **Odgovor je često ne.** Od 502<!--=st.odluceni--> odlučenih prijedloga vrste Standards Track odbijeno je
  23,5 %<!--=st.odbijeni.udio-->, a autori su povukli još 11,2 %<!--=st.povuceni.udio-->.
- **Prihvaćanje je brže od odustajanja.** Medijan do prihvaćanja je 126<!--=vrijeme.prihvaceni--> dana, do odbijanja
  378<!--=vrijeme.odbijeni-->, a do povlačenja 631<!--=vrijeme.povuceni-->.
- **Izabrano Vijeće odlučuje redovitije, ali sporije.** Nakon dvije godine bez odluke ostaje 17,6 %<!--=rok.sc.otvoreni-->
  prijedloga umjesto ranijih 27,3 %<!--=rok.delegati.otvoreni-->, no medijan prihvaćanja porastao je s 73<!--=rok.delegati.medijan--> na
  143<!--=rok.sc.medijan--> dana.
- **Rasprava je otvorena, odlučivanje nije.** PEP-ove je pisalo 370<!--=autori--> ljudi, ali deset najaktivnijih sudjeluje u
  35,5 %<!--=top10.pepovi--> PEP-ova, a tri osobe nose 74,2 %<!--=delegati.paketi.top3--> imenovanja delegata za pakiranje.

Cijela analiza, s ogradama uz svaku brojku: **[docs/report.md](docs/report.md)**

## Fiksirana snimka

Analizira se isključivo ovaj commit repozitorija [python/peps](https://github.com/python/peps):

```text
e003f7d714e00bf9432f4caffe9b7f8e3a69282d
```

Hash je upisan u [pepstudy/config.py](pepstudy/config.py). Kôd čita Git objekte tog commita i njegovih
prethodnika, a radno stablo ne koristi.

## Potrebni alati

| Alat | Verzija | Čemu služi |
| --- | --- | --- |
| Ubuntu | 24.04.5 LTS | distribucija na kojoj je projekt testiran |
| Python | 3.12.3 | analiza; koristi se samo standardna biblioteka |
| python3-venv | 3.12.3 | izolirano okruženje za provjere kvalitete |
| git | 2.43.0 | preuzimanje i čitanje repozitorija python/peps |
| ca-certificates | 20261130ubuntu0.24.04.1 | HTTPS veze prema GitHubu i PyPI-ju |

Ruff 0.17.8 jedina je vanjska biblioteka. Fiksiran je u [requirements.txt](requirements.txt) i nije potreban za analizu.
Pri izgradnji kontejnera alati se instaliraju s `apt-get install python3 python3-venv git ca-certificates`.
Za pokretanje projekta root ovlasti nisu potrebne.

## Pokretanje analize

Iz korijenskog direktorija repozitorija:

```bash
python3 -m pepstudy
```

Naredba redom:

1. klonira python/peps u `data/peps` (oko 50 MB, samo prvi put)
2. izračuna sve iz fiksiranog commita
3. ispiše sve tablice i brojke te ih zapiše u `results/`
4. provjeri podudara li se svaka brojka i tablica u ovom dokumentu i izvještaju s izračunom

Ako se nešto ne podudara, naredba ispiše koji je dokument u pitanju i završi s kodom 1. Rezultati su:

- `results/results.md`: sve tablice i pojedinačne brojke
- `results/values.json`: pojedinačne brojke
- `results/peps.csv`: očišćeni podaci, jedan redak po PEP-u

## Provjere kvalitete

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir -r requirements.txt
.venv/bin/ruff format --check .
.venv/bin/ruff check .
python3 -m unittest
```

## Što se gdje nalazi

| Putanja | Sadržaj |
| --- | --- |
| [docs/report.md](docs/report.md) | izvještaj, 1. do 4. dio |
| [docs/worklog.md](docs/worklog.md) | dnevnik rada, odluke i slijepe ulice |
| [docs/links.md](docs/links.md) | svi vanjski izvori s datumom pristupa |
| `pepstudy/config.py` | fiksirani commit, putanje i granice razdoblja |
| `pepstudy/gitrepo.py` | kloniranje i čitanje Git povijesti |
| `pepstudy/headers.py` | raščlamba i čišćenje zaglavlja |
| `pepstudy/proposals.py` | vremenska crta, ishod i datum odluke svakog PEP-a |
| `pepstudy/metrics.py` | sva mjerenja i tablice |
| `pepstudy/output.py` | zapis rezultata i provjera dokumenata |
| `tests/` | testovi pravila čišćenja |
| `data/`, `results/` | preuzeto i generirano, nije u Gitu |

Brojke u dokumentima u izvornom Markdownu nose nevidljivu oznaku, primjerice `749` pa `svi` u HTML komentaru. Prema njoj
ih kôd uspoređuje s izračunom. Nakon promjene koda osvježava ih `python3 -m pepstudy --update`.

Projekt ne zapisuje ništa izvan svojeg direktorija. Brisanjem direktorija uklanja se sve što je stvorio.

## Licenca

[MIT](LICENSE)
