# Fundkataloget

*På vej mod et åbent forskningsdatasæt over Danmarks arkæologiske fund og undersøgelser.*

**Hvorfor ligger bronzealderens bopladser tæt i én ådal, mens den næste ser næsten tom ud på kortet?** Måske boede der færre mennesker i den anden ådal. Måske har arkæologerne bare undersøgt mindre af den.

Et kort over fund viser kun en del af historien. For at sammenligne de to ådale skal en forsker også kunne se, hvor arkæologerne ledte, hvor store arealer de undersøgte, og hvad de ledte efter uden at finde det.

Et udtræk af Fund og Fortidsminder fra december 2026 rummer omkring 242.000 lokaliteter og 735.000 registrerede begivenheder. Mange af de afgørende detaljer står i fritekst. Målet med Fundkataloget er at bruge sprogmodeller til at gøre oplysningerne søgbare på tværs af landet og bevare forbindelsen til de ord, der ligger til grund for hver tolkning.

**Projektet indeholder i dag** en [kodebog](KODEBOG.md), otte konstruerede eksempler og et værktøj til at sammenligne to læsninger. Det landsdækkende datasæt er endnu ikke udgivet.

## Fra otte tekster til tre forskningsspørgsmål

Eksemplerne er opdigtede. Tabellen viser et udvalg af felterne i [de strukturerede svar](eksempler/katalog/svar.jsonl) ved siden af [teksterne](eksempler/katalog/input.jsonl).

### Hvor blev der fundet skår i gruber?

| Id | Tekst | Placering | Forbehold |
| --- | --- | --- | --- |
| 01 | I gruben fandtes to skår. | I gruben | Ingen angivet |
| 02 | Tre skår lå uden for gruben. | uden for gruben | Ingen angivet |
| 03 | Et skår stammer muligvis fra gruben. | fra gruben | muligvis |

En søgning på *skår* og *gruben* giver tre træffere. Kun **01** placerer skårene i gruben uden forbehold. En forsker kan behandle **03** som et muligt fund og undersøge, om konklusionen ændrer sig, når det tælles med.

### Hvor blev der ledt efter stolpehuller?

| Id | Tekst | Undersøgt areal | Resultat for stolpehuller |
| --- | --- | --- | --- |
| 04 | Ved fladeafdækning af 800 m² blev der påvist stolpehuller. | 800 m² | Påvist |
| 05 | Ved fladeafdækning af 600 m² blev der ikke påvist stolpehuller. | 600 m² | Ikke påvist |
| 06 | Ingen fund. | Ukendt | Ukendt |

**05** dokumenterer en undersøgelse, som ville forsvinde fra et kort over fund. **06** siger hverken, hvor stort et areal der blev undersøgt, eller om nogen ledte efter stolpehuller. Den kan derfor ikke tælles med på samme grundlag.

### Hvad er det egentlig, der er dateret?

| Id | Tekst | Husets datering | Genstandens datering |
| --- | --- | --- | --- |
| 07 | Huset blev dateret til yngre bronzealder. | yngre bronzealder | Ingen genstand nævnt |
| 08 | I huset lå en bronzenål fra yngre bronzealder. | Ikke angivet | yngre bronzealder |

Kun **07** daterer selve huset. I **08** gælder dateringen nålen. Selv i **07** er dateringsmetoden ukendt.

## Sådan hænger data sammen

Hver linje i en JSONL-fil er én tekst eller ét svar. Et fælles id forbinder dem. Sådan ser **01** ud i de to filer.

```json
{"id":"01","text":"I gruben fandtes to skår."}
```

```json
["01",[["anlaeg","gruben"],["genstand","skår",{"antal":"to"}]],[["kontekst",2,1,{"placering":"I gruben"}]],[]]
```

Svaret har fire dele i fast rækkefølge.

| Del | Betydning i eksempel 01 |
| --- | --- |
| **Id** | `"01"` peger tilbage på teksten. |
| **Omtaler** | Nr. 1 er *gruben*, et anlæg. Nr. 2 er *skår*. Feltet `antal` bevarer ordet *to*. |
| **Relationer** | `kontekst` går fra nr. 2 til nr. 1. Ordene *I gruben* dokumenterer placeringen. |
| **Flag** | `[]` betyder, at læseren hverken har markeret egen tvivl eller et hul i kodebogen. |

Et forbehold i kilden, som *muligvis* i **03**, hører til selve oplysningen. Læserens egen tvivl registreres separat. [Kodeguiden](KODEBOG.md) beskriver de 12 typer omtaler og 7 typer relationer.

## Fra enkelttekster til et kort over Danmark

Næste skridt er at knytte hver tekst til den rigtige undersøgelse og lokalitet. Et hus kan optræde i flere beskrivelser. Før husene kan tælles, skal det være muligt at se, hvilke omtaler der handler om det samme hus. Arealer og dateringer skal også kunne sammenlignes på tværs af forskellige formuleringer. I dag gemmes de som citater.

På et fremtidigt kort kunne en forsker skifte mellem tre visninger af de to ådale.

1. **Bopladser.** Vis kun huse, hvor kilden knytter en datering til selve huset.
2. **Undersøgelser.** Læg de undersøgte arealer ovenpå, også hvor eftersøgningen ikke gav fund. Markér områder, hvor dækningen er ukendt.
3. **Kilder.** Vælg et hus, læs den oprindelige beskrivelse, og se, om senere undersøgelser har ændret dateringen.

Så kan forskeren sammenligne ådalene igen på steder, hvor arkæologerne har ledt lige grundigt. Er forskellen der stadig?

## Prøv selv at sammenligne to læsninger

Det lille [testeksempel](eksempler/) bruger sætningen fra **01**. [Læser A](eksempler/A.jsonl) placerer skårene i gruben. I [svar B](eksempler/B.jsonl) er retningen bevidst vendt om. Begge svar finder de samme ord, men de giver forskellige svar på, hvad der lå hvor.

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
4. Kør `python3 score.py ../proeve` med stien til din mappe. Undersøg uenighederne i teksten, før du ændrer kodebogen.

Værktøjet sammenligner allerede skrevne svar. To læsere kan overse det samme fund. [Metoden](METODE.md) beskriver, hvad tallene siger om enighed, og hvordan arkæologer kan efterprøve resultaterne.

[MIT-licens](LICENSE) · Kildetekster, stednøgler og originale annotationer fra projektet er udeladt. Brug konstruerede eksempler i fejlrapporter.
