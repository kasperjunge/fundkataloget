# Fundkataloget

*På vej mod et åbent forskningsdatasæt over Danmarks arkæologiske fund og undersøgelser.*

**Hvad kunne vi opdage om Danmarks fortid, hvis vi kunne læse alle de arkæologiske beskrivelser på én gang?**

Forestil dig et kort over bronzealderens bopladser. Langs én å ligger de tæt. I den næste ådal er der næsten tomt. Boede der færre mennesker i den anden ådal, eller har vi bare ledt mindre dér?

For at undersøge det har vi brug for at vide, hvor arkæologerne gravede, hvor store arealer de undersøgte, og hvad de ledte efter. Også dér, hvor de ingenting fandt.

## Fra fritekst til et åbent forskningsdatasæt

Vores udtræk af Fund og Fortidsminder fra december 2026 rummer omkring 242.000 lokaliteter og 735.000 registrerede begivenheder. I friteksterne kan en enkelt sætning fortælle, hvilken del af et hus der blev dateret, eller hvorfor en arkæolog senere forkastede en tidligere tolkning.

Med Fundkataloget vil vi bruge sprogmodeller til at gøre de oplysninger søgbare på tværs af landet. Målet er et åbent datasæt, hvor forskere kan følge hver oplysning tilbage til den præcise formulering i kilden, se forbeholdene og efterprøve tolkningen.

En forsker skal kunne nøjes med at vise direkte daterede huse på kortet og lægge de undersøgte arealer ovenpå. Holder forskellen mellem de to ådale stadig?

## Første skridt er at få sammenhængen med

Vi har udgivet [kodebog v15](KODEBOG.md) og et Python-værktøj, der måler, hvor enige to læsere er om en tekst. Det giver os en måde at teste, hvor stabilt en sprogmodel læser arkæologiske beskrivelser. Det landsdækkende datasæt er endnu ikke udgivet.

Her er et konstrueret eksempel.

> I gruben fandtes to skår.

Begge læsere finder *gruben* og *skår*. I læsning B har vi med vilje vendt pilen om. En søgning efter skår fundet i gruber ville derfor overse fundet i B.

| Læsning | Hvad ligger hvor? | Omtaler | Relation |
| --- | --- | --- | --- |
| [A](eksempler/A.jsonl) | skår → gruben | 2 | `kontekst(2, 1)` |
| [B](eksempler/B.jsonl) | gruben → skår | 2 | `kontekst(1, 2)` |

## Prøv selv

Kør fra projektmappen med Python 3.9 eller nyere. Eksemplet kræver kun standardbiblioteket og kører lokalt.

```sh
python3 score.py
```

De første tre linjer viser, hvor læserne er uenige.

```text
Omtaler: F1 = 1.000 (fælles 2, A 2, B 2)
Relationer: F1 = 0.000 (fælles 0, A 1, B 1)
Relationer i A uden match i B (modsat retning): 1
```

Skift `"kontekst",1,2` til `"kontekst",2,1` i [B.jsonl](eksempler/B.jsonl), og kør igen. Nu er begge F1-værdier 1.000. Gendan eksemplet før test.

## Brug dine egne tekster

1. Læs [kodeguiden](KODEBOG.md). [Kodebog v15](codebook.yaml) har 12 typer omtaler og 7 typer relationer.
2. Kopiér [eksempelmappen](eksempler/) til en lokal mappe uden for repoet. Skriv én linje pr. tekst i `input.jsonl`, fx `{"id":"demo","text":"I gruben fandtes to skår."}`.
3. Lad to læsere annotere hver tekst uafhængigt. Gem ét svar pr. id i henholdsvis `A.jsonl` og `B.jsonl`. Brug UTF-8 i alle tre filer.
4. Kør `python3 score.py ../min-proeve` med stien til din mappe. Undersøg uenighederne i teksten, før du ændrer kodebogen.

Værktøjet sammenligner allerede skrevne svar. To læsere kan overse det samme fund. [Metoden](METODE.md) beskriver, hvad tallene siger om enighed, og hvordan arkæologer kan efterprøve resultaterne.

[MIT-licens](LICENSE) · Kildetekster, stednøgler og originale annotationer fra projektet er udeladt. Brug konstruerede eksempler i fejlrapporter.
