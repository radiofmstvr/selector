# PRS Selector

Z PRS Word dokumentu (.docx) vytiahne zoznamy skladieb:

1. skladby s číslom v `TRACK #` → `composer - label`
2. skladby s `TRACK #` = `AFTER DARK` → `artist⇥title⇥composer⇥label` (oddelené tabulátorom)

Riadky `BED` a ostatné sa preskočia.

## Web

Otvor stránku z GitHub Pages a pretiahni na ňu .docx súbor. Súbor sa spracuje
iba v prehliadači a nikam sa neodosiela.

## Lokálne (Python)

```
python selector.py "cesta\k\suboru.docx"
```

alebo pretiahni .docx na `selector.bat`. Výsledok sa uloží ako `<nazov>_selector.txt` vedľa dokumentu.
