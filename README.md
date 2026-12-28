# FOF-annotering

**Kan to læsere finde de samme fund og alligevel være uenige om, hvor de lå?**

> I gruben fandtes to skår.

Begge læsere markerer *gruben* og *skår*. Den ene placerer skårene i gruben. Den anden vender pilen om.

| Læsning | Hvad ligger hvor? | Omtaler | Relation |
| --- | --- | --- | --- |
| [A](eksempler/A.jsonl) | skår → gruben | 2 | `kontekst(2, 1)` |
| [B](eksempler/B.jsonl) | gruben → skår | 2 | `kontekst(1, 2)` |

FOF-annotering er en dansk kodebog og et værktøj til at sammenligne to læsninger af arkæologiske tekster. Metoden er udviklet til Fund og Fortidsminder. Eksemplet er konstrueret, og fejlen i B er bevidst.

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

Værktøjet sammenligner allerede skrevne svar. To læsere kan overse det samme fund. [Metoden](METODE.md) beskriver, hvad tallene siger om enighed, og hvordan man kan efterprøve dem fagligt.

[MIT-licens](LICENSE) · Kildetekster, stednøgler og originale annotationer fra projektet er udeladt. Brug konstruerede eksempler i fejlrapporter.
