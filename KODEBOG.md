# Sådan bruger du kodebogen

[Kodebog v15](codebook.yaml) beskriver 12 typer omtaler og 7 typer relationer i arkæologiske tekster. Markér det, kilden siger. Hvis en udgravning ikke påviser en grav, kan du registrere undersøgelsens negative resultat. Det fortæller i sig selv intet om, hvorvidt en grav er gået tabt.

## Et konstrueret eksempel

> I gruben fandtes to skår.

| Nr. | Ord i teksten | Type | Attribut |
| --- | --- | --- | --- |
| 1 | gruben | `anlaeg` | |
| 2 | skår | `genstand` | `antal` = »to« |

Relationen `kontekst` går fra skårene til gruben. Omtale 2 er det, der placeres, og omtale 1 angiver stedet. Bevar formuleringen »I gruben« som `placering`.

```json
["demo",[["anlaeg","gruben"],["genstand","skår",{"antal":"to"}]],[["kontekst",2,1,{"placering":"I gruben"}]],[]]
```

## Kod din egen tekst

- Brug ét array pr. tekst med tekstens id, omtaler, relationer og flag i den rækkefølge.
- Find den mest specifikke type i `mention_types`. Læs både `definition` og eventuelle undtagelser i `not_when`. Anlæg og genstande arver attributter fra `levn`.
- Kopiér den korteste dækkende ordlyd. Markér gentagelser særskilt. Ved anden forekomst af samme streng skriver du fx `["anlaeg","gruben",{},2]`. Tæl fra 1 fra venstre, også inde i længere ord.
- Brug kategoriens id ved faste svar og ordret tekst ved fritekst. `min` og `max` angiver antal svar. Begge er 1, når de er udeladt. Saml flere svar i en liste. Udelad et frivilligt felt, hvis du har gennemgået det og ikke fundet et svar.
- Se `from` og `to` i `relation_types`. Tallene i relationen henviser til omtalernes rækkefølge i listen fra 1. De er uafhængige af forekomstnummeret i teksten.
- Brug flaget `unsure` ved egen tvivl og `nothing_fits`, når kodebogen mangler en relevant kategori. Hvert flag er en liste med flagets navn, et ordret citat og en kort begrundelse.

## Om den offentlige udgave

De 56 kildeeksempler og deres id'er er udeladt. To korte teksteksempler i reglerne om underforståede navneord og betingede danefæafgørelser er omskrevet til generelle forklaringer. Typer, attributter, kategorier og regler for svar og relationer følger v15.
