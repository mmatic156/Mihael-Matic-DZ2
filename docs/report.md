# Tko odlučuje o Pythonu? Analiza PEP procesa

Sve brojke u ovom izvještaju proizvodi naredba `python3 -m pepstudy` nad jednim commitom repozitorija
[python/peps](https://github.com/python/peps):

`e003f7d714e00bf9432f4caffe9b7f8e3a69282d` (24. prosinca 2026.)

Ista naredba provjerava podudaraju li se brojke i tablice u ovom dokumentu s ispisom. Upute su u
[README-u](../README.md), a popis izvora u [links.md](links.md).

- [1. dio: Mapa dionika](#1-dio-mapa-dionika)
- [2. dio: Proces u podacima](#2-dio-proces-u-podacima)
- [3. dio: Praćenje jedne promjene, PEP 680](#3-dio-praćenje-jedne-promjene-pep-680)
- [4. dio: Tumačenje](#4-dio-tumačenje)

## 1. dio: Mapa dionika

### 1.1. Tko sudjeluje i s kojom ulogom

| Dionik | Uloga u promjeni jezika | Izvor |
| --- | --- | --- |
| Autor (*champion*) | Piše PEP, vodi raspravu, gradi konsenzus i bilježi suprotna mišljenja. Može biti bilo tko; pravo na commit nije uvjet. | [PEP 1, Start with an idea for Python](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#start-with-an-idea-for-python) |
| Sponzor | Mentor kroz postupak. Obavezan je ako nijedan suautor sam ne ispunjava uvjete za sponzora. Mogu biti članovi jezgrenog tima, urednici PEP-ova, članovi Typing Councila i Packaging Councila te osobe koje imenuju Steering Council ili Packaging Council. | [PEP 1, Finding a sponsor](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#finding-a-sponsor) |
| Urednici PEP-ova | Provjeravaju oblik i potpunost, dodjeljuju brojeve i spajaju nacrt. Ne ocjenjuju vrijednost prijedloga („don't pass judgment on PEPs”). | [PEP 1, PEP Editor Responsibilities & Workflow](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-editor-responsibilities--workflow) |
| Steering Council | Peteročlano tijelo s konačnom ovlašću prihvaćanja i odbijanja PEP-ova. | [PEP 13, Powers](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#powers), [PEP 1, PEP Review & Resolution](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-review--resolution) |
| PEP-Delegate | Osoba koja uz odobrenje Vijeća odlučuje o jednom PEP-u. U starijim zaglavljima zove se BDFL-Delegate. | [PEP 1, PEP Review & Resolution](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-review--resolution) |
| Packaging Council | Trajno ovlašten odlučivati o PEP-ovima o pakiranju; ovlast mu je delegirao Steering Council. | [PEP 772, Delegations](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0772.rst#delegations), [Standing Delegations](https://github.com/python/steering-council/blob/main/process/standing-delegations.md) |
| Typing Council | Daje mišljenje o PEP-ovima o tipovima. O njima i dalje odlučuje Steering Council, osim ako pojedini PEP delegira. Manje promjene specifikacije tipova Typing Council donosi sam. | [PEP 729, Relationship with the Steering Council](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0729.rst#relationship-with-the-steering-council) |
| C API Working Group | Odlučuje o promjenama C API-ja, a o povezanim PEP-ovima daje preporuke Vijeću. | [PEP 731](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0731.rst) |
| Jezgreni tim | Bira Vijeće, može mu izglasati nepovjerenje, sponzorira PEP-ove te pregledava i spaja kôd. | [PEP 13, The core team](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#the-core-team), [Devguide, Accepting pull requests](https://devguide.python.org/core-team/committing/) |
| Voditelj izdanja | U završnoj fazi jedini smije mijenjati granu izdanja. | [Devguide, Development cycle](https://devguide.python.org/developer-workflow/development-cycle/) |

**Odakle proizlazi ovlast.** Do srpnja 2018. konačnu je riječ imao tvorac jezika kao doživotni dobronamjerni
diktator (BDFL). PEP 1 danas izričito suprotstavlja ta dva izvora: nekad je sva ovlast potjecala od
jedne osobe, a ovlast Vijeća „derives from their election by the currently active core developers”
([PEP 1, Python's BDFL](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pythons-bdfl)).
Vijeće se bira nakon svakog izdanja s novim mogućnostima, a najviše dva člana smiju raditi za istog
poslodavca ([PEP 13, Term](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#term) i
[Conflicts of interest](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#conflicts-of-interest)). Ovlast ima i granice: Vijeće ne može
samo mijenjati PEP 13, za to su potrebne dvije trećine glasova jezgrenog tima
([PEP 13, Changing this document](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#changing-this-document)).

**Gdje se raspravlja.** Ideja se najprije iznosi u kategoriji Ideas na forumu
[discuss.python.org](https://discuss.python.org/), a objavljeni PEP u kategoriji PEPs, odnosno Typing ili Packaging.
Rasprava mora biti javna, a poveznica na nju upisana u PEP
([PEP 1, Discussing a PEP](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#discussing-a-pep)). Pisati može svatko s korisničkim
računom, osim u kategoriji Committers
([Devguide, Following Python's development](https://devguide.python.org/developer-workflow/communication-channels/)).
Komentari su ulaz za odluku, a ne glasovanje.

**Tko implementira.** PEP 1 ne određuje implementatora. Traži da referentna implementacija bude dovršena
i spojena prije statusa *Final*
([PEP 1, PEP Review & Resolution](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-review--resolution)).
U praksi kôd može napisati i autor bez prava na commit, ali ga u CPython mora spojiti član jezgrenog tima (primjer je u 3. dijelu).

**Na koga ishod utječe bez formalne uloge.**

- Korisnici jezika: „every Python programmer” mora naučiti promjenu
  ([Devguide, Changing Python](https://devguide.python.org/developer-workflow/lang-changes/)). Štiti ih
  politika kompatibilnosti ([PEP 387](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0387.rst)), ali o prijedlogu ne glasaju.
- Razvijatelji drugih implementacija jezika: PEP 1 navodi ih kao publiku, a ne kao odlučitelje
  ([PEP 1, PEP Audience](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-audience)).
- Održavatelji biblioteka, alata za pakiranje i provjeru tipova. Typing Council, primjerice, nema izravnu
  ovlast nad alatima za provjeru tipova ([PEP 729, Relationship with type checkers](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0729.rst#relationship-with-type-checkers)).

### 1.2. Životni ciklus prijedloga

1. **Ideja** se javno provjerava prije pisanja. Većina poboljšanja i ispravaka uopće ne treba PEP
   ([PEP 1, Start with an idea for Python](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#start-with-an-idea-for-python)).
2. **Sponzor** pristaje voditi autora ako je potreban.
3. **Nacrt** se predaje kao pull request. Urednici provjeravaju oblik, a spajanje nacrta nije prihvaćanje
   ([PEP 1, Submitting a PEP](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#submitting-a-pep)).
4. **Rasprava** se vodi na jednoj navedenoj javnoj niti.
5. **Odluka** počinje kada autori otvore issue Vijeću. Odlučuje Vijeće ili PEP-Delegate, a objava se
   povezuje u polju `Resolution`.
6. **Implementacija** se dovršava i spaja, nakon čega PEP postaje *Final*.

Statusi prema odjeljku [PEP Review & Resolution](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-review--resolution) i
[dijagramu tijeka](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001/process_flow.svg):

| Status | Značenje |
| --- | --- |
| Draft | Nacrt je objavljen i otvoren za raspravu i izmjene. |
| Accepted | Prijedlog je prihvaćen, a implementacija još nije dovršena. Iznimno može prijeći u Rejected ili Withdrawn dok promjena nije izdana. |
| Provisional | Privremeno prihvaćen: ulazi u implementaciju, ali se čekaju povratne informacije. Može biti odbijen ili povučen i nakon izdanja. |
| Final | Implementacija je dovršena i spojena. |
| Active | Informational ili Process PEP koji se nikad ne dovršava, primjerice PEP 1. |
| Deferred | Nema napretka ili nema prikladnog delegata. Može se vratiti u Draft. |
| Rejected | Prijedlog je odbijen, a zapis ostaje sačuvan. |
| Withdrawn | Autor je odustao ili je prihvatio da je konkurentski prijedlog bolji. |
| Superseded | Zamijenio ga je noviji PEP. |

Popis dopuštenih vrijednosti nalazi se u odjeljku
[PEP Header Preamble](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst#pep-header-preamble).

### 1.3. Kada se proces mijenjao

Datumi su utvrđeni pretragom povijesti dokumenata PEP 1 i PEP 13 na fiksiranom commitu.

| Datum | Promjena | Dokaz |
| --- | --- | --- |
| 5. 5. 2012. | PEP 1 uvodi mogućnost da o PEP-u umjesto BDFL-a odluči druga osoba („PEP czar”); sljedećeg dana dobiva polje `BDFL-Delegate`. | [fcbc01e](https://github.com/python/peps/commit/fcbc01ee4544d614ffa4f9ab80b54a7e169ca842), [73310d4](https://github.com/python/peps/commit/73310d446896704e8a434fcd704463fd47b0364b) |
| 12. 7. 2018. | BDFL se povlači iz odlučivanja i ne imenuje nasljednika. | [python-committers](https://mail.python.org/pipermail/python-committers/2018-July/005664.html) |
| 17. 12. 2018. | Jezgreni tim glasanjem bira model Steering Councila (PEP 8016). | [Rezultati glasanja](https://discuss.python.org/t/python-governance-vote-december-2018-results/546) |
| 4. 2. 2019. | PEP 13 dobiva popis prvog izabranog Vijeća. | [9b05b18](https://github.com/python/peps/commit/9b05b181d0b8e199e43b2ee81b0fd9ca58185fdd) |
| 4. 3. 2019. | Uvodi se obavezni sponzor za autore izvan jezgrenog tima. | [c58d32c](https://github.com/python/peps/commit/c58d32c33bd06eb386d3f33963a1434510528f68) |
| 20. 9. 2022. | Glavno mjesto rasprave prelazi s popisa python-dev na Discourse. | [b18ca66](https://github.com/python/peps/commit/b18ca66cb5bcbad28b938752fc650839a1cce63d) |
| 20. 11. 2023. | Prihvaćen je PEP 729, kojim nastaje Typing Council. | [PEP 729](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0729.rst) |
| 16. 4. 2026. | Prihvaćen je PEP 772, kojim nastaje Packaging Council. | [PEP 772](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0772.rst) |

## 2. dio: Proces u podacima

### 2.1. Što je mjereno i kako

Kôd čita 749<!--=svi--> PEP-ova iz fiksiranog commita i 18007<!--=podaci.verzije--> povijesnih verzija njihovih datoteka
iz 11751<!--=podaci.commiti--> commita koji mu prethode. Iz svake verzije čita status pa tako dobiva vremensku crtu svakog PEP-a.

Glavni uzorak čini 590<!--=st--> PEP-ova vrste *Standards Track*, jer oni predlažu promjenu jezika, biblioteke ili
standarda. *Informational* i *Process* PEP-ovi uključuju rasporede izdanja i izbore za Vijeće, gdje „prihvaćen”
ne znači da je netko odlučivao o prijedlogu.

- **Početak** je datum iz polja `Created`.
- **Odluka** je datum iz polja `Resolution`, a ako ga nema, dan kada je u Gitu počeo današnji ishod.
- **Prihvaćen** obuhvaća Accepted, Provisional i Final te Active kao današnji status. Superseded zadržava
  odluku koja mu je prethodila.

### 2.2. Ishodi

<!--tablica statusi-->

| Status | Standards Track | Informational | Process | Ukupno |
| --- | --- | --- | --- | --- |
| Final | 309 | 52 | 16 | 377 |
| Accepted | 11 | 1 | 1 | 13 |
| Provisional | 1 | 0 | 0 | 1 |
| Active | 0 | 18 | 19 | 37 |
| Superseded | 16 | 6 | 3 | 25 |
| Rejected | 116 | 12 | 3 | 131 |
| Withdrawn | 55 | 11 | 9 | 75 |
| Deferred | 33 | 2 | 1 | 36 |
| Draft | 49 | 4 | 0 | 53 |
| April Fool! | 0 | 0 | 1 | 1 |
| **Ukupno** | 590 | 106 | 53 | 749 |

<!--/tablica-->

Status pokazuje današnje stanje, a ne uvijek i odluku. Zato druga tablica statuse svodi na ishode:

<!--tablica ishodi-->

| Ishod | Svi PEP-ovi | Udio | Standards Track | Udio |
| --- | --- | --- | --- | --- |
| prihvaćen | 439 | 58,6 % | 328 | 55,6 % |
| odbijen | 133 | 17,8 % | 118 | 20,0 % |
| povučen | 76 | 10,1 % | 56 | 9,5 % |
| odgođen | 36 | 4,8 % | 33 | 5,6 % |
| nacrt | 53 | 7,1 % | 49 | 8,3 % |
| zamijenjen bez odluke | 11 | 1,5 % | 6 | 1,0 % |
| izvan skupa | 1 | 0,1 % | 0 | 0,0 % |

<!--/tablica-->

Od 502<!--=st.odluceni--> odlučenih Standards Track PEP-ova prihvaćeno je 328<!--=st.prihvaceni--> (65,3 %<!--=st.prihvaceni.udio-->).
Odgovor je bio niječan u 34,7 %<!--=st.nijecni.udio--> slučajeva: donositelji odluka odbili su 118<!--=st.odbijeni-->
(23,5 %<!--=st.odbijeni.udio-->), a autori povukli 56<!--=st.povuceni--> (11,2 %<!--=st.povuceni.udio-->).

**Što ta brojka mjeri.** Mjeri uspjeh ideja koje su već postale PEP, a ne svih ideja za Python. Devguide
upozorava da se većina predloženih promjena odbija
([Changing Python](https://devguide.python.org/developer-workflow/lang-changes/)). To ne proturječi
tablici: neuspješne ideje uglavnom otpadnu na forumu i u ovom repozitoriju ne ostavljaju trag.

### 2.3. Vrijeme do odluke

Trajanje u danima, Standards Track:

<!--tablica vrijeme-->

| Ishod | Odlučeno | Izmjereno | Q1 | Medijan | Q3 | Unutar 365 dana |
| --- | --- | --- | --- | --- | --- | --- |
| prihvaćen | 328 | 324 | 47 | 126 | 364 | 75,0 % |
| odbijen | 118 | 114 | 52 | 378 | 1323 | 48,2 % |
| povučen | 56 | 55 | 96 | 631 | 1359 | 36,4 % |

<!--/tablica-->

Prihvaćanje je najbrže (medijan 126<!--=vrijeme.prihvaceni--> dana), odbijanje sporije (378<!--=vrijeme.odbijeni-->), a
povlačenje najsporije (631<!--=vrijeme.povuceni-->). Razlika ima smisla: prihvaćanje zahtijeva nečiji rad i zagovaranje, a
odbijeni i povučeni prijedlozi često prvo godinama miruju.

Dio te razlike ipak je umjetan. Urednici su u 10<!--=skupno.dani--> dana skupno promijenili status najmanje četiri
PEP-a, ukupno 62<!--=skupno.pepovi-->:

<!--tablica skupne-promjene-->

| Dan | Prihvaćeno | Odbijeno | Povučeno |
| --- | --- | --- | --- |
| 2001-08-14 | 3 | 1 | 0 |
| 2005-01-29 | 4 | 1 | 0 |
| 2005-06-17 | 0 | 8 | 0 |
| 2005-06-28 | 1 | 6 | 0 |
| 2007-02-17 | 5 | 0 | 0 |
| 2007-05-10 | 4 | 5 | 0 |
| 2007-05-18 | 3 | 7 | 1 |
| 2012-03-12 | 1 | 3 | 0 |
| 2016-09-07 | 5 | 0 | 0 |
| 2019-05-26 | 4 | 0 | 0 |

<!--/tablica-->

Bez tih dana medijan odbijenih osjetno pada, dok se ostala dva malo mijenjaju:

<!--tablica osjetljivost-->

| Ishod | n | Medijan | n bez skupnih dana | Medijan bez skupnih dana |
| --- | --- | --- | --- | --- |
| prihvaćen | 324 | 126 | 294 | 138 |
| odbijen | 114 | 378 | 83 | 246 |
| povučen | 55 | 631 | 54 | 627 |

<!--/tablica-->

Poredak ostaje isti, ali točnu vrijednost za odbijene ne treba uzimati doslovno.

### 2.4. Sudjelovanje

Autora je 370<!--=autori-->, s ukupno 1170<!--=autorstva--> autorstava (jedan par autor i PEP). Više od polovice,
201<!--=autori.jednom--> (54,3 %<!--=autori.jednom.udio-->), napisalo je samo jedan PEP.

<!--tablica koncentracija-->

| Najaktivnijih autora | Autorstava | Udio autorstava | PEP-ova s barem jednim | Udio PEP-ova |
| --- | --- | --- | --- | --- |
| 1 | 53 | 4,5 % | 53 | 7,1 % |
| 5 | 219 | 18,7 % | 200 | 26,7 % |
| 10 | 311 | 26,6 % | 266 | 35,5 % |
| 20 | 438 | 37,4 % | 361 | 48,2 % |
| 50 | 647 | 55,3 % | 505 | 67,4 % |

<!--/tablica-->

Deset najaktivnijih drži 26,6 %<!--=top10.autorstva--> autorstava, a barem jedan od njih potpisuje 35,5 %<!--=top10.pepovi-->
PEP-ova. Autorstvo je dakle koncentrirano u jezgri, uz dug rep povremenih autora.

Novi autori i odluke po godinama (odluke su brojene prema godini odluke, za sve vrste PEP-ova):

<!--tablica godine-->

| Godina | Novi PEP-ovi | Autori | Novi autori | Udio novih | Prihvaćeno | Odbijeno | Povučeno |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2000 | 40 | 23 | 22 | 95,7 % | 8 | 1 | 0 |
| 2001 | 50 | 37 | 22 | 59,5 % | 21 | 5 | 0 |
| 2002 | 30 | 26 | 16 | 61,5 % | 14 | 2 | 1 |
| 2003 | 27 | 36 | 23 | 63,9 % | 5 | 1 | 2 |
| 2004 | 11 | 11 | 2 | 18,2 % | 10 | 2 | 0 |
| 2005 | 16 | 12 | 3 | 25,0 % | 11 | 18 | 3 |
| 2006 | 23 | 19 | 10 | 52,6 % | 8 | 6 | 8 |
| 2007 | 32 | 23 | 11 | 47,8 % | 34 | 21 | 1 |
| 2008 | 10 | 15 | 9 | 60,0 % | 5 | 3 | 1 |
| 2009 | 25 | 22 | 7 | 31,8 % | 6 | 1 | 1 |
| 2010 | 7 | 10 | 2 | 20,0 % | 11 | 0 | 1 |
| 2011 | 16 | 16 | 8 | 50,0 % | 8 | 0 | 4 |
| 2012 | 28 | 26 | 15 | 57,7 % | 25 | 6 | 1 |
| 2013 | 27 | 32 | 15 | 46,9 % | 18 | 5 | 3 |
| 2014 | 24 | 23 | 9 | 39,1 % | 9 | 0 | 3 |
| 2015 | 29 | 31 | 14 | 45,2 % | 14 | 3 | 5 |
| 2016 | 30 | 28 | 13 | 46,4 % | 19 | 2 | 4 |
| 2017 | 26 | 24 | 7 | 29,2 % | 14 | 12 | 2 |
| 2018 | 26 | 32 | 12 | 37,5 % | 10 | 7 | 7 |
| 2019 | 32 | 40 | 21 | 52,5 % | 22 | 10 | 3 |
| 2020 | 36 | 43 | 17 | 39,5 % | 23 | 3 | 4 |
| 2021 | 30 | 40 | 17 | 42,5 % | 16 | 5 | 2 |
| 2022 | 25 | 33 | 12 | 36,4 % | 25 | 6 | 3 |
| 2023 | 35 | 57 | 27 | 47,4 % | 29 | 4 | 2 |
| 2024 | 34 | 41 | 18 | 43,9 % | 24 | 2 | 5 |
| 2025 | 45 | 61 | 25 | 41,0 % | 25 | 4 | 4 |
| 2026 | 33 | 43 | 11 | 25,6 % | 25 | 4 | 6 |

<!--/tablica-->

Udio novih u 2000. godini nije nalaz: repozitorij je tada nastao pa je gotovo svatko „nov”. Godina 2026.
nije potpuna jer snimka završava 24. prosinca.

### 2.5. Promjena kroz vrijeme

Razdoblja slijede promjene iz odjeljka [1.3](#13-kada-se-proces-mijenjao). Obična usporedba medijana po
razdoblju bila bi nepoštena jer noviji PEP-ovi još nisu imali vremena dugo čekati:

<!--tablica vrijeme-razdoblja-->

| Razdoblje nastanka | Prihvaćeni n | medijan | Odbijeni n | medijan | Povučeni n | medijan |
| --- | --- | --- | --- | --- | --- | --- |
| BDFL | 121 | 216 | 69 | 808 | 20 | 1102 |
| BDFL + delegati | 75 | 79 | 19 | 581 | 19 | 960 |
| Međurazdoblje | 0 | – | 0 | – | 0 | – |
| Steering Council | 128 | 143 | 26 | 178 | 16 | 264 |

<!--/tablica-->

Zato se svakom PEP-u gleda stanje točno 730 dana nakon nastanka. Uzorak čini 521<!--=rok.uzorak--> Standards Track
PEP-ova, a 69<!--=rok.premladi--> ih je izostavljeno jer su mlađi od toga.

<!--tablica rok-razdoblja-->

| Razdoblje nastanka | PEP-ova | Prihvaćeno | Odbijeno | Povučeno | Bez odluke | Medijan prihvaćenih |
| --- | --- | --- | --- | --- | --- | --- |
| BDFL | 240 | 42,1 % | 15,8 % | 3,3 % | 38,8 % | 105 |
| BDFL + delegati | 128 | 55,5 % | 10,2 % | 7,0 % | 27,3 % | 73 |
| Međurazdoblje | 0 | – | – | – | – | – |
| Steering Council | 153 | 61,4 % | 14,4 % | 6,5 % | 17,6 % | 143 |

<!--/tablica-->

Da bi se vidjelo je li pomak nastao baš s promjenom upravljanja, isti je izračun napravljen po trogodišnjim
odsječcima:

<!--tablica rok-odsjecci-->

| Godine nastanka | PEP-ova | Prihvaćeno | Odbijeno | Povučeno | Bez odluke | Medijan prihvaćenih |
| --- | --- | --- | --- | --- | --- | --- |
| 2000.–2002. | 91 | 30,8 % | 8,8 % | 2,2 % | 58,2 % | 99 |
| 2003.–2005. | 46 | 32,6 % | 23,9 % | 4,3 % | 39,1 % | 263 |
| 2006.–2008. | 55 | 61,8 % | 25,5 % | 3,6 % | 9,1 % | 84 |
| 2009.–2011. | 35 | 42,9 % | 5,7 % | 5,7 % | 45,7 % | 290 |
| 2012.–2014. | 60 | 61,7 % | 10,0 % | 3,3 % | 25,0 % | 54 |
| 2015.–2017. | 71 | 54,9 % | 12,7 % | 5,6 % | 26,8 % | 45 |
| 2018.–2020. | 62 | 59,7 % | 16,1 % | 9,7 % | 14,5 % | 144 |
| 2021.–2023. | 75 | 64,0 % | 14,7 % | 4,0 % | 17,3 % | 130 |
| 2024.–2026. | 26 | 50,0 % | 7,7 % | 15,4 % | 26,9 % | 191 |

<!--/tablica-->

- **Delegati (2012.).** Medijan prihvaćanja pao je s 105<!--=rok.bdfl.medijan--> na 73<!--=rok.delegati.medijan--> dana, a
  udio neodlučenih s 38,8 %<!--=rok.bdfl.otvoreni--> na 27,3 %<!--=rok.delegati.otvoreni-->.
- **Steering Council (2019.).** Neodlučenih je još manje, 17,6 %<!--=rok.sc.otvoreni-->, ali prihvaćanje traje dulje:
  medijan je 143<!--=rok.sc.medijan--> dana. Usporenje je u odsječcima vidljivo od 2018.–2020. i nije se vratilo.
- **Udio prihvaćenih** porastao je s 55,5 %<!--=rok.delegati.prihvaceni--> na 61,4 %<!--=rok.sc.prihvaceni-->, ali odsječci ne pokazuju nagli
  skok 2019. Taj rast ne treba pripisati Vijeću.
- **Međurazdoblje.** Između povlačenja BDFL-a i izbora Vijeća nijedan Standards Track PEP nema datum nastanka
  (0<!--=rok.medu.n--> u uzorku). PEP 582 tada je ušao u repozitorij, ali mu je `Created` raniji. Nastajali su
  gotovo samo PEP-ovi o upravljanju, pa je predlaganje promjena jezika praktički stalo.

Sudjelovanje po razdobljima (sve vrste PEP-ova):

<!--tablica sudjelovanje-razdoblja-->

| Razdoblje | PEP-ova | PEP-ova godišnje | Novih autora | Novih autora godišnje | PEP-ovi samo novih autora | Autora po PEP-u |
| --- | --- | --- | --- | --- | --- | --- |
| BDFL | 305 | 19,1 | 146 | 9,1 | 30,5 % | 1,35 |
| BDFL + delegati | 163 | 26,4 | 72 | 11,6 | 18,4 % | 1,48 |
| Međurazdoblje | 12 | 21,2 | 5 | 8,8 | 0,0 % | 2,50 |
| Steering Council | 269 | 34,1 | 147 | 18,6 | 18,6 % | 1,81 |

<!--/tablica-->

Pod Vijećem godišnje nastaje 34,1<!--=tempo.sc--> PEP-ova umjesto 26,4<!--=tempo.delegati-->, a pojavljuje se
18,6<!--=novi.sc--> novih autora umjesto 11,6<!--=novi.delegati-->. Udio PEP-ova koje pišu isključivo novi autori ostao je
gotovo jednak (18,4 %<!--=prvijenci.delegati--> prema 18,6 %<!--=prvijenci.sc-->), dok je broj autora po PEP-u porastao s
1,48<!--=autora_po_pepu.delegati--> na 1,81<!--=autora_po_pepu.sc-->. Novi ljudi dakle češće ulaze kao suautori.

<!--tablica uspjeh-novih-->

| Razdoblje | Autori | Odlučeno | Prihvaćeno | Udio |
| --- | --- | --- | --- | --- |
| BDFL | samo novi autori | 72 | 36 | 50,0 % |
| BDFL | barem jedan iskusan | 146 | 88 | 60,3 % |
| BDFL + delegati | samo novi autori | 22 | 13 | 59,1 % |
| BDFL + delegati | barem jedan iskusan | 92 | 63 | 68,5 % |
| Međurazdoblje | samo novi autori | 0 | 0 | – |
| Međurazdoblje | barem jedan iskusan | 0 | 0 | – |
| Steering Council | samo novi autori | 33 | 26 | 78,8 % |
| Steering Council | barem jedan iskusan | 137 | 102 | 74,5 % |

<!--/tablica-->

### 2.6. Tko odlučuje i tko sponzorira

Standards Track PEP-ovi s imenovanim delegatom, prema temi i razdoblju odluke:

<!--tablica delegati-->

| Tema | Razdoblje odluke | Odlučeno | S delegatom | Udio |
| --- | --- | --- | --- | --- |
| Packaging | BDFL | 9 | 0 | 0,0 % |
| Packaging | BDFL + delegati | 15 | 14 | 93,3 % |
| Packaging | Međurazdoblje | 0 | 0 | – |
| Packaging | Steering Council | 50 | 36 | 72,0 % |
| Typing | BDFL | 0 | 0 | – |
| Typing | BDFL + delegati | 5 | 1 | 20,0 % |
| Typing | Međurazdoblje | 0 | 0 | – |
| Typing | Steering Council | 31 | 6 | 19,4 % |
| bez teme | BDFL | 186 | 1 | 0,5 % |
| bez teme | BDFL + delegati | 95 | 21 | 22,1 % |
| bez teme | Međurazdoblje | 1 | 0 | 0,0 % |
| bez teme | Steering Council | 110 | 16 | 14,5 % |

<!--/tablica-->

Pod Vijećem je delegat zabilježen za 72,0 %<!--=delegat.Packaging.sc--> odluka o pakiranju, ali samo za
14,5 %<!--=delegat.bez.sc--> odluka bez posebne teme, a to je uglavnom sam jezik i standardna biblioteka.

<!--tablica koncentracija-uloga-->

| Uloga | Tema | PEP-ova s poljem | Različitih osoba | Imenovanja prve trojke | Udio prve trojke |
| --- | --- | --- | --- | --- | --- |
| Delegati | svi | 120 | 30 | 55 | 45,5 % |
| Delegati | Packaging | 62 | 10 | 46 | 74,2 % |
| Sponzori | svi | 110 | 35 | 41 | 37,3 % |
| Sponzori | Packaging | 36 | 14 | 21 | 58,3 % |

<!--/tablica-->

Tri osobe nose 74,2 %<!--=delegati.paketi.top3--> svih imenovanja delegata za pakiranje. U 4<!--=delegat.autor--> PEP-a delegat je
naveden i kao autor.

Od uvođenja pravila o sponzoru nastalo je 267<!--=sponzor.nakon--> PEP-ova, a sponzora ima 109<!--=sponzor.nakon.s-->
(40,8 %<!--=sponzor.nakon.udio-->). Ostali ga prema pravilu ne trebaju jer je suautor već kvalificiran.

<!--tablica sponzori-->

| Standards Track od 4. 3. 2019. | PEP-ova | Odlučeno | Prihvaćeno | Odbijeno | Povučeno | Udio prihvaćenih |
| --- | --- | --- | --- | --- | --- | --- |
| sa sponzorom | 91 | 68 | 52 | 11 | 5 | 76,5 % |
| bez sponzora | 129 | 100 | 74 | 15 | 11 | 74,0 % |

<!--/tablica-->

Uspješnost je gotovo jednaka (76,5 %<!--=sponzor.uspjeh.s--> prema 74,0 %<!--=sponzor.uspjeh.bez-->). To ne dokazuje da sponzor
pomaže: prijedlozi bez sponzora nikad nisu ni ušli u repozitorij.

Uspoređeno po temama pod Vijećem, s istim rokom od 730 dana:

<!--tablica rok-teme-->

| Tema (Steering Council) | PEP-ova | Prihvaćeno | Odbijeno | Povučeno | Bez odluke | Medijan prihvaćenih |
| --- | --- | --- | --- | --- | --- | --- |
| Packaging | 42 | 59,5 % | 9,5 % | 9,5 % | 21,4 % | 90 |
| Typing | 33 | 75,8 % | 3,0 % | 6,1 % | 15,2 % | 269 |
| bez teme | 78 | 56,4 % | 21,8 % | 5,1 % | 16,7 % | 110 |

<!--/tablica-->

### 2.7. Čišćenje podataka

| Odluka | Zahvaćeno | Razlog |
| --- | --- | --- |
| Povijest se čita iz svih commita osim spajanja, a ne samo po prvom roditelju. | 106<!--=podaci.commiti.spajanja--> spajanja preskočeno | Spajanje [7914641](https://github.com/python/peps/commit/791464129f7b3e35b822f57aeaeb8f60503bbe27) iz srpnja 2018. ima zastarjelu granu kao prvog roditelja, pa bi mjeseci promjena dobili pogrešan datum. |
| Uzima se datum commita, a ne datum autora. | 6<!--=podaci.commiti.razlika_datuma--> commita s razlikom većom od tjedan dana | Datum commita bliži je trenutku objave. |
| Stari nazivi statusa prevode se u današnje (Incomplete u Draft, Replaced u Superseded i slično). | 204<!--=podaci.verzije.stari_status--> verzija | Nazivi su se mijenjali, značenje nije. |
| Verzije bez valjanog statusa preskaču se. | 13<!--=podaci.verzije.bez_statusa--> verzija | Prazno polje ili „April Fool!”. |
| Active se u povijesti čita kao nacrt ako nije današnji status i ne slijedi nakon prihvaćanja. | 72<!--=podaci.active.nacrt--> PEP-ova | Rani su autori tako označavali PEP u izradi. |
| Superseded zadržava prethodnu odluku. | 2<!--=podaci.superseded.odbijen--> odbijena, 1<!--=podaci.superseded.povucen--> povučen, 11<!--=podaci.superseded.bez_odluke--> bez odluke | Zamijenjen PEP nije nužno bio prihvaćen. |
| Izravna zamjena Rejected i Withdrawn zadržava prvi datum. | 7<!--=podaci.preimenovani--> PEP-ova | To je preimenovanje iste odluke (PEP 242). |
| Datum u `Resolution` raniji od `Created` zanemaruje se. | 1<!--=podaci.resolution.tipfeler--> PEP | PEP 820 navodi 2025. umjesto 2026. |
| Trajanje se ne računa za PEP koji je u repozitorij ušao već odlučen, ako nema datuma odluke. | 9<!--=podaci.bez_trajanja.st--> Standards Track PEP-ova isključeno iz trajanja | Nije vidljivo kada je odluka donesena. |
| Isto za ostale vrste. | 26<!--=podaci.bez_trajanja--> ukupno, od toga 1<!--=podaci.bez_trajanja.negativno--> zbog datuma nastanka nakon odluke | PEP 13 ima `Created` kasniji od ulaska u repozitorij. |
| Različiti zapisi iste osobe spajaju se. | 6<!--=podaci.alias--> PEP-ova | Primjerice bez dijakritičkog znaka ili s drukčijim velikim slovima. |
| Sufiks „Jr.” ne čini zasebnog autora. | 2<!--=podaci.sufiks--> PEP-a | Zarez u imenu inače stvara lažnu osobu. |
| Skupine se ne broje kao osobe. | 2<!--=podaci.nije_osoba--> PEP-a | PEP 13 zato ostaje bez autora (1<!--=podaci.bez_autora-->). |
| Prazno polje delegata čita se kao da delegata nema. | 7<!--=podaci.prazan_delegat--> PEP-ova | Polje postoji, ali nema vrijednosti. |
| PEP 401 stoji izvan ishoda. | 1<!--=status.April Fool!--> PEP | Status je „April Fool!”; to je šala. |

Nijedan PEP nije isključen iz brojanja statusa ni autora.

### 2.8. Ručna provjera

Deset PEP-ova različitih ishoda i razdoblja provjereno je naredbom `git log -G'^Status:'` i čitanjem
zaglavlja u fiksiranom commitu:

<!--tablica provjera-->

| PEP | Created | Statusi u povijesti | Ishod | Odluka | Dana |
| --- | --- | --- | --- | --- | --- |
| 215 | 2000-07-24 | Draft 2000-07-24 → Rejected 2005-01-29 → Superseded 2011-03-04 | odbijen | 2005-01-29 (Git) | 1650 |
| 242 | 2001-03-17 | Draft 2001-03-20 → Rejected 2003-02-14 → Withdrawn 2024-04-14 | povučen | 2003-02-14 (Git) | 699 |
| 308 | 2003-02-07 | Active 2003-02-07 → Draft 2003-02-09 → Rejected 2003-08-13 → Accepted 2005-09-30 → Final 2006-02-27 | prihvaćen | 2005-09-30 (Git) | 966 |
| 380 | 2009-02-13 | Draft 2009-03-20 → Accepted 2011-06-26 → Final 2012-01-13 | prihvaćen | 2011-06-26 (Git) | 863 |
| 572 | 2018-02-28 | Draft 2018-02-27 → Accepted 2018-07-12 → Final 2022-11-06 | prihvaćen | 2018-07-12 (Git) | 134 |
| 654 | 2021-02-22 | Draft 2021-02-22 → Accepted 2021-10-02 → Final 2023-10-10 | prihvaćen | 2021-10-02 (Git) | 222 |
| 680 | 2022-01-01 | Draft 2022-01-10 → Accepted 2022-02-22 → Final 2023-10-10 | prihvaćen | 2022-02-22 (Git) | 52 |
| 708 | 2023-02-20 | Draft 2023-02-23 → Provisional 2023-08-05 → Rejected 2026-04-17 | odbijen | 2026-04-17 (Git) | 1152 |
| 723 | 2023-08-04 | Draft 2023-08-06 → Provisional 2023-11-03 → Accepted 2024-01-10 → Final 2024-05-16 | prihvaćen | 2024-01-08 (Resolution) | 157 |
| 820 | 2025-12-19 | Draft 2026-01-06 → Accepted 2026-04-29 → Final 2026-07-29 | prihvaćen | 2026-04-29 (Git) | 131 |

<!--/tablica-->

- **PEP 242** otkrio je pogrešku. Commit iz 2003. glasi
  [„rejected by the author”](https://github.com/python/peps/commit/fc14790f4cff87a571b197f7cb883e752141ff3e),
  dakle povlačenje, a status je u Withdrawn preimenovan tek 2024. Prva verzija koda računala je dva
  desetljeća čekanja. Nakon toga je dodano pravilo o preimenovanju.
- **PEP 820** ima tipfeler: [objava odluke](https://discuss.python.org/t/105552/24) je od 23. travnja 2026., a zaglavlje navodi 2025.
- **PEP 654** pokazuje kašnjenje: [odluka je objavljena](https://discuss.python.org/t/accepting-pep-654-exception-groups-and-except/10813/1)
  24. rujna 2021., a status je promijenjen 2. listopada.
- **PEP 308** pokazuje da odbijanje nije uvijek kraj: odbijen je 2003., a prihvaćen 2005.
- **PEP 708** bio je privremeno prihvaćen gotovo tri godine pa odbijen, što PEP 1 za Provisional dopušta.

### 2.9. Kojim brojkama najmanje vjerovati

1. **Vrijeme do odbijanja i povlačenja.** Često mjeri kada je netko pospremio repozitorij, a ne kada je odluka
   pala (odjeljak 2.3).
2. **Datumi iz Gita općenito.** Datum u polju `Resolution` upotrebljiv je za samo 71<!--=podaci.odluka.resolution--> od 648<!--=podaci.odluceni-->
   odlučenih PEP-ova. Na 71<!--=kasnjenje.n--> PEP-u gdje se izvori mogu usporediti medijan kašnjenja Gita je
   1<!--=kasnjenje.medijan--> dan, a 80,3 %<!--=kasnjenje.tjedan--> razlika je unutar tjedna. Krajnosti su -66<!--=kasnjenje.min--> i
   73<!--=kasnjenje.max--> dana. Ti su PEP-ovi gotovo svi novi, pa za rane godine pogreška može biti veća.
3. **Udio odluka s delegatom.** Prazno polje može značiti da je odlučilo Vijeće, ali i da delegat nije zapisan.
4. **Teme.** Polje `Topic` dodano je naknadno pa ovisi o procjeni urednika.
5. **Male skupine.** Primjerice, PEP-ova o tipovima u usporedbi po temama samo je 33<!--=rok.tipovi.n-->; nekoliko njih
   mijenja postotak za više bodova.

## 3. dio: Praćenje jedne promjene, PEP 680

[PEP 680](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0680.rst) dodao je u standardnu biblioteku modul `tomllib` za čitanje formata TOML. Ima
status Final, a korisnici su ga dobili u Pythonu 3.11.

| Faza | Datum | Što se dogodilo | Uloge | Dokaz |
| --- | --- | --- | --- | --- |
| Prvi javni prijedlog | 15. 5. 2019. | Prijedlog modula na popisu python-dev, više od dvije godine prije PEP-a. | Član zajednice koji kasnije nije autor PEP-a | [python-dev](https://mail.python.org/pipermail/python-dev/2019-May/157405.html) |
| Zahtjev u trackeru | 25. 3. 2020. | Otvoren je issue za modul (bpo-40059, danas gh-84240). U prosincu 2021. član Vijeća ondje traži cjelovit prijedlog. | Zajednica, jezgreni tim | [Issue 84240](https://github.com/python/cpython/issues/84240), [zahtjev za prijedlogom](https://github.com/python/cpython/issues/84240#issuecomment-1093866642) |
| Rasprava prije PEP-a | od 3. 5. 2020. | Zajednica za pakiranje raspravlja koji parser preporučiti. | Održavatelji alata za pakiranje | [Discourse 4068](https://discuss.python.org/t/adopting-recommending-a-toml-parser/4068) |
| Ponovljena ideja | 9. 12. 2021. | Nova nit na popisu python-ideas. | Član zajednice | [python-ideas](https://mail.python.org/archives/list/python-ideas@python.org/thread/IWJ3I32A4TY6CIVQ6ONPEBPWP4TOV2V7/) |
| Nacrt PEP-a | 8.–10. 1. 2022. | Pull request s nacrtom otvoren je i spojen. | Dva autora, sponzor iz jezgrenog tima, održavatelj repozitorija koji spaja | [PR 2218](https://github.com/python/peps/pull/2218), [commit](https://github.com/python/peps/commit/5056f2a964cd97835d2d5ac49f36b022d60fb7b7) |
| Službena rasprava | od 11. 1. 2022. | Rasprava o nazivu modula, izostanku pisanja i čitanju binarnih datoteka. | Autori, javnost | [Discourse 13040](https://discuss.python.org/t/pep-680-tomllib-support-for-parsing-toml-in-the-standard-library/13040) |
| Predaja na odluku | 8. 2. 2022. | Autor otvara issue Vijeću sa sažetkom rasprave. | Autor, Steering Council | [Issue 104](https://github.com/python/steering-council/issues/104) |
| Odluka | 22. 2. 2022. | Vijeće jednoglasno prihvaća PEP; status se mijenja isti dan. | Steering Council; delegata nema | [Objava](https://mail.python.org/archives/list/python-dev@python.org/thread/3AHGWYY562HHO55L4Z2OVYUFZP5W73IS/), [commit](https://github.com/python/peps/commit/d7224f2a2da09d6d63dbe5f6e9331016d42aa9f3) |
| Implementacija | 22. 2.–8. 3. 2022. | Autor otvara pull request isti dan kada je PEP prihvaćen. Odobrava ga i spaja član jezgrenog tima. | Autor kao implementator, sponzor kao recenzent | [PR 31498](https://github.com/python/cpython/pull/31498), [commit](https://github.com/python/cpython/commit/591f6754b56cb7f6c31fce8c22528bdf0a99556c) |
| Prvo probno izdanje | 5. 4. 2022. | `tomllib` je u verziji 3.11.0 alpha 7. | Voditelj izdanja | [Changelog 3.11](https://docs.python.org/3.11/whatsnew/changelog.html), [3.11.0a7](https://www.python.org/downloads/release/python-3110a7/) |
| Stabilno izdanje | 24. 10. 2022. | Korisnici dobivaju modul u Pythonu 3.11.0. | Voditelj izdanja, korisnici | [What's New 3.11](https://docs.python.org/3.11/whatsnew/3.11.html), [raspored izdanja, PEP 664](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0664.rst) |
| Status Final | 10. 10. 2023. | PEP je označen dovršenim gotovo godinu dana nakon izdanja. | Urednici PEP-ova | [PR 3193](https://github.com/python/peps/pull/3193), [commit](https://github.com/python/peps/commit/ad2f54ba43649d5da391f50b27001e0b2be75883) |

### Gdje se slučaj poklapa s općim procesom

Redoslijed je onakav kakav opisuje odjeljak [1.2](#12-životni-ciklus-prijedloga): ideja, sponzor, nacrt, jedna javna nit, issue
Vijeću, objava odluke i tek potom implementacija u CPythonu. Rasprava je imala učinak: nakon nje
obrazloženje čitanja binarnih datoteka dopunjeno je u [PR-u 2281](https://github.com/python/peps/pull/2281).

### Gdje odstupa

- **Ista osoba u četiri uloge.** Sponzor PEP-a bio je u tom mandatu i član Vijeća
  ([PEP 8103, Results](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-8103.rst#results)), objavio je odluku u ime Vijeća te odobrio i spojio
  implementaciju. PEP 1 dopušta sponzoru i druge uloge, a PEP 13 traži suzdržavanje samo pri sukobu interesa. Javni
  zapis ne govori kako je pojedini član glasao, samo da je odluka bila jednoglasna.
- **Implementacija je prethodila prijedlogu.** Modul se temelji na postojećoj biblioteci `tomli`
  ([PEP 680, Rationale](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0680.rst#rationale)), pa je posao nakon odluke bio kratak.
- **Dokument nije uredan zapis.** `Post-History` službenu nit datira 27. siječnja, a nit je otvorena 11. siječnja.
  Status Final kasnio je gotovo godinu za izdanjem, iako PEP 1 traži promjenu kada je implementacija spojena.
- **Najsporiji dio nije bio PEP.** Od prve ideje do nacrta prošle su više od dvije godine, a od predaje Vijeću
  do odluke dva tjedna. Mjerenje iz 2. dijela tu predpovijest ne vidi.

## 4. dio: Tumačenje

### Gdje se nalazi moć odlučivanja

Formalno je moć u Vijeću (1.1). U praksi ovisi o temi. Odluke o pakiranju uglavnom su donosili delegati, i to
malobrojni: tri osobe nose 74,2 %<!--=delegati.paketi.top3--> imenovanja (2.6). Kod samog jezika delegat je
zabilježen za tek 14,5 %<!--=delegat.bez.sc--> odluka, pa je ondje najvjerojatnije odlučivalo Vijeće kao cjelina.

Postoji i manje vidljiva moć: moć da se nešto uopće počne razmatrati. Imaju je sponzori, a i ona je
koncentrirana, jer tri osobe čine 37,3 %<!--=sponzori.top3--> svih sponzorstava (2.6). Slučaj PEP-a 680 pokazuje kako se
te uloge mogu sastati u jednoj osobi, a da nijedno pravilo nije prekršeno (3. dio). Formalna podjela uloga zato nije isto što i
podjela moći među različitim ljudima.

### Koliko je proces otvoren

Dokumentacija kaže da ideju može iznijeti svatko i da je rasprava javna (1.1). Podaci to djelomično potvrđuju:
54,3 %<!--=autori.jednom.udio--> autora napisalo je samo jedan PEP, a pod Vijećem godišnje dolazi
18,6<!--=novi.sc--> novih autora, više nego ranije (2.4, 2.5). Novi autori pritom ne prolaze lošije: pod Vijećem je prihvaćeno
78,8 %<!--=uspjeh.sc.novi--> njihovih odlučenih prijedloga, prema 74,5 %<!--=uspjeh.sc.iskusni--> kod iskusnih (2.5).

Otvorenost ipak ima vrata. Sponzor je kontrola kvalitete prije nego što se sadržaj uopće ocjenjuje, a u podacima se vide samo oni
koji su kroz ta vrata prošli (2.6). Deset najaktivnijih autora sudjeluje u 35,5 %<!--=top10.pepovi--> PEP-ova (2.4). Točnije je zato
reći da je proces otvoren za raspravu, uvjetno otvoren za predlaganje, a zatvoren za odlučivanje.

### Gdje su uska grla

1. **Prije PEP-a.** Kod PEP-a 680 najviše je vremena prošlo dok se nije našao netko tko će ideju pretvoriti u cjelovit
   prijedlog (3. dio).
2. **Prijedlozi koje nitko ne gura.** Povlačenje ima medijan 631<!--=vrijeme.povuceni--> dana prema
   126<!--=vrijeme.prihvaceni--> za prihvaćanje (2.3). Proces dobro obrađuje prijedloge sa zagovornikom, a slabo zatvara
   napuštene, što se vidi i po skupnim čišćenjima statusa.
3. **Vijeće.** Medijan prihvaćanja porastao je s 73<!--=rok.delegati.medijan--> na 143<!--=rok.sc.medijan--> dana (2.5). Pet
   ljudi s jednakim glasom sporije je od jednog delegata, a uz to PEP-ova godišnje nastaje više. Podaci pokazuju
   vremensko poklapanje, a ne dokazuju uzrok.

Ritam rada je dvostruk. Izdanja imaju čvrst raspored, dok PEP nema rok. Slično je i s definicijom gotovog: *Final* znači
da je implementacija spojena (1.2), ali se oznaka u praksi zna dodati i godinu kasnije (3. dio).

### Zašto se proces promijenio baš tada

Prva promjena, delegati iz 2012., rasteretila je jednu osobu. Druga je nastala iz krize: BDFL se povukao
odmah nakon teške rasprave o PEP-u 572 i napisao da se više ne želi toliko boriti za jedan PEP
([poruka](https://mail.python.org/pipermail/python-committers/2018-July/005664.html)). Uže grlo i jedinstvena
točka kvara bili su ista osoba. Da je sustav o njoj doista ovisio, pokazuje međurazdoblje bez
ijednog novog Standards Track PEP-a (2.5).

Novi model namjerno je oprezan: autori PEP-a 8016 htjeli su da bude dosadan, jednostavan i prilagodljiv
([PEP 8016, Rationale](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-8016.rst#rationale)). Kasniji Typing Council i Packaging Council (1.3)
nastavljaju istu logiku: ovlast se dijeli tijelima koja poznaju područje.

### Jesu li se podaci promijenili kako je projekt namjeravao

- **Da, za kontinuitet.** Proces više ne ovisi o jednoj osobi, a udio prijedloga bez odluke nakon dvije godine pao je na
  17,6 %<!--=rok.sc.otvoreni--> (2.5).
- **Da, uz ogradu, za pristupačnost.** Novih je autora više, ali oni češće dolaze kao suautori, a udio PEP-ova
  isključivo novih autora nije porastao (2.5).
- **Ne, za suzdržanost.** PEP 13 savjetuje Vijeću da radije odredi postupak nego da odlučuje o pojedinim PEP-ovima
  ([PEP 13, Powers](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst#powers)). Izvan pakiranja delegat je i dalje rijetkost: 14,5 %<!--=delegat.bez.sc--> odluka bez teme i
  19,4 %<!--=delegat.Typing.sc--> odluka o tipovima (2.6). Osnivanje Packaging Councila 2026. može se čitati kao pokušaj da se to
  promijeni, ali je prerano da bi se učinak vidio u podacima.

Zaključno, Python je osobnu vlast zamijenio izabranom, a brzinu dijelom zamijenio legitimitetom. Odluke su postale
redovitije, ali ne i brže, a krug ljudi koji ih oblikuju ostao je znatno uži od kruga onih koji smiju raspravljati.
