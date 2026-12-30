# Dnevnik rada

Koraci su navedeni redom kojim su napravljeni. Sav je rad obavljen 30. prosinca 2026.

## 1. Snimka stanja

```bash
git clone https://github.com/python/peps.git data/peps
git -C data/peps log -1 --format='%H %cI %s'
```

- Odabran je tada najnoviji commit, `e003f7d714e00bf9432f4caffe9b7f8e3a69282d` od 24. 12. 2026.
- **Slijepa ulica:** prvo kloniranje na Windowsima palo je uz `Filename too long` jer je radna mapa bila
  preduboko. Projekt je premješten u kraću putanju.

## 2. Čitanje dokumentacije

- Pročitani su PEP 1 i PEP 13, a iz PEP-ova 729, 731, 772 i 8016 dijelovi o ovlastima. Iz Devguidea su pročitane stranice
  o promjenama jezika, komunikaciji, razvojnom ciklusu i spajanju koda.
- Datumi promjena procesa traženi su u povijesti samih dokumenata:

```bash
git -C data/peps log e003f7d --follow --format='%h %as %s' -- peps/pep-0001.rst
git -C data/peps log e003f7d --reverse --format='%h %as %s' -- peps/pep-0013.rst pep-0013.rst
```

- **Slijepa ulica:** kombinacija `--follow` i `-S` nije vratila ništa za tražene izraze, pa su commiti
  odabrani čitanjem popisa i provjereni naredbom `git show`.

## 3. Pregled podataka

- Prebrojena su sva polja i vrijednosti u zaglavljima svih PEP-ova.
- Uočeno: samo dio polja `Resolution` sadrži datum, sedam polja delegata je prazno, ista osoba negdje je zapisana na dva
  načina, a „Jr.” iza zareza izgleda kao zaseban autor.
- Odluka: Python bez vanjskih biblioteka. Analiza tako ovisi samo o Pythonu i Gitu, a Ruff je potreban samo za
  provjere kvalitete.

## 4. Povijest statusa

- Iz svake verzije datoteke čita se status i gradi vremenska crta PEP-a.
- **Slijepa ulica:** prva verzija koristila je `git log --first-parent`. PEP 572 ispao je „prihvaćen pri ulasku u
  repozitorij” 20. 7. 2018., iako je nacrt iz veljače. Spajanje `79146412` ima zastarjelu granu kao prvog
  roditelja. Sada se čitaju svi commiti osim spajanja, poredani po datumu.
- **Slijepa ulica:** status Active isprva se uvijek brojio kao prihvaćanje. U ranim godinama, i kod PEP-ova
  8010 do 8015, označavao je PEP u izradi. Sada vrijedi kao prihvaćanje samo ako je i današnji status ili
  slijedi nakon prihvaćanja.
- Superseded se ne broji automatski kao prihvaćen: PEP 215 bio je odbijen, a o PEP-u 433 nije ni odlučeno.
- Kôd prekida rad ako povijest nekog PEP-a ne završava statusom iz snimke. To se nije dogodilo ni jednom.

## 5. Mjerenja

- Standards Track odabran je kao glavni uzorak jer u ostalim vrstama ima rasporeda izdanja i izbora.
- Usporedba razdoblja po običnom medijanu odbačena je kao glavni dokaz jer su noviji PEP-ovi nužno kraći.
  Uveden je jednak rok od 730 dana.
- Dodani su trogodišnji odsječci da se vidi je li pomak nastao baš s promjenom upravljanja. Zbog njih se rast
  udjela prihvaćenih ne pripisuje Vijeću.
- Dodana je provjera osjetljivosti bez dana sa skupnim promjenama statusa.
- **Pogreška:** jedan PEP ima datum nastanka prije 2000., pa je određivanje razdoblja palo. Prvo razdoblje sada
  nema donju granicu.

## 6. Ručna provjera

```bash
git -C data/peps log e003f7d --no-merges --format='%cs %h %s' -G'^Status:' -- pep-0242.txt pep-0242.rst peps/pep-0242.rst
```

- Isto je ponovljeno za PEP-ove 215, 308, 380, 572, 654, 680, 708, 723 i 820.
- **Pogreška:** PEP 242 imao je trajanje od 8429 dana. Commit iz 2003. kaže „rejected by the author”, a status
  je 2024. samo preimenovan. Izravna zamjena Rejected i Withdrawn sada zadržava prvi datum.
- PEP 820 ima datum odluke prije nastanka. Objava na Discourseu potvrđuje da je godina tipfeler.

## 7. Praćenje PEP-a 680

- Odabran je jer ima sponzora, jasnu predaju Vijeću i poznato izdanje.
- Datumi i uloge očitani su iz GitHubova javnog API-ja, arhive popisa i Discoursea, a ne iz samog PEP-a. Tako je
  otkriveno da `Post-History` navodi 27. 1. 2022., a nit je otvorena 11. 1. 2022.
- Sastav Vijeća provjeren je u PEP-u 8103.
- **Ispravak:** poveznica na poziv za cjelovit prijedlog isprva je vodila na sljedeći komentar, koji ga samo
  citira. Zamijenjena je izvornim komentarom.

## 8. Izvještaj i provjera brojki

- Brojke u tekstu nose oznaku prema kojoj ih kôd uspoređuje s izračunom. Tako se ne mogu razići s ispisom.
- **Ispravak:** prva verzija tvrdila je da u međurazdoblju nije nastao nijedan Standards Track PEP. PEP 582 tada
  je ušao u repozitorij, ali s ranijim `Created`, pa je rečenica precizirana.
- Provjereno je da se svaka poveznica iz izvještaja nalazi u [links.md](links.md) i da svaka stranica odgovara
  statusom 200.

## 9. Provjera u čistom Linuxu

- Korišten je službeni Ubuntu Base 24.04.5 uvezen kao privremena WSL distribucija, jer Docker nije bio dostupan.
  Instalirani su samo alati iz README-a.
- Repozitorij je kloniran i pokrenut kao običan korisnik, prema README-u.
- Analiza, formatiranje, linter i testovi prošli su. Datoteke u `results/` imaju isti SHA-256 kao na Windowsima.
- Izvan repozitorija zapisana je samo pipova predmemorija. Dopuštena je, ali je uputa ipak dopunjena opcijom
  `--no-cache-dir`.
