# Hvad måler værktøjet?

I Fund og Fortidsminder kan samme beskrivelse rumme en observation, en tidligere tolkning og en senere revurdering. Kodebogen bevarer forbindelsen fra en påstand til de ord, den bygger på. Det gør det muligt at undersøge, om to læsere har tillagt det samme fund den samme egenskab.

## Fra tekst til måling

- **Omtaler** matcher ved samme tekst-id, type, citat og forekomstnummer. Mellemrum normaliseres. Store og små bogstaver tæller. Antal og andre attributter påvirker ikke matchet.
- **Relationer** matcher ved samme type og to matchende omtaler i samme retning. Omtalernes rækkefølge i filen må gerne variere, når henvisningerne følger med.
- **Mikro-F1** er to gange antallet af fælles elementer divideret med summen af læsernes antal på tværs af tekster. To tomme lister giver en udefineret værdi, vist som `-`.
- **Fejlretning** tager udgangspunkt i A. Hver relation uden match i B tælles én gang. Første passende forklaring vælges i rækkefølgen forskellige omtaler, modsat retning med samme type, anden type i samme retning eller manglende relation. Ekstra relationer i B påvirker F1.
- **Krippendorffs alfa** beregnes for hvert kategorifelt på matchende enheder. Et felt uden svar tæller som et tomt valg. Flere valg sammenlignes uafhængigt af rækkefølge. Når alle valg er ens, er alfa udefineret. Derfor står der en streg ved bevaring i eksemplet. Frie citater kontrolleres mod teksten og indgår ikke i alfa.
- **Flag** tælles pr. tekst, hvis mindst én læser har sat flaget. En tekst kan både rumme tvivl og et hul i kodebogen. Tavshed garanterer ikke fuldstændighed.

## Fra enighed til faglig kontrol

I det oprindelige forsøg læste den samme sprogmodel hver tekst i to adskilte samtaler. Formålet var at undersøge, hvor stabilt modellen anvender kodebogen. Det medfølgende eksempel viser beregningen med en bevidst fejl. Det er ikke en måling af modellen.

Ved en ny undersøgelse bør man fastlåse kodebog og måleregler før kodning. Hold tilfældigt udvalgte tekster adskilt fra målrettede og særligt vanskelige tilfælde. Kør værktøjet på hver gruppe for sig. Gem begge oprindelige svar og gentag en del af læsningerne uden adgang til tidligere svar.

Lad to arkæologer læse et uafhængigt udvalg hver for sig, inden de ser modellens svar. Dokumentér deres uenigheder og fælles afgørelser. Sammenlign derefter modellens fund med den faglige reference. Se især efter oplysninger, begge modellæsninger har overset.

## Afprøv ændringer

Kør `python3 -m unittest -v` i projektmappen. [schema.json](schema.json) indeholder de strukturelle regler for typer, felter og kategorier. Kontrollen kan afvise et ukendt citat eller en ugyldig reference. Den kan ikke afgøre, om placeringen giver arkæologisk mening.

Hvis du ændrer kodebogens felter, så gendan skemaet med `python3 build_schema.py` i et miljø med PyYAML 6. Gennemgå også arvereglerne for `anlaeg` og `genstand` i generatoren og kontrollen, hvis du ændrer typehierarkiet.
