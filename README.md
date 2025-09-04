## Csillagközi Utazásszolgáltató – Jegykezelő rendszer

Egy csillagrendszeri közlekedési vállalat új útvonalat indít. Készíts egy szerver-kliens alkalmazást, ami a jegyvásárlást és jegyellenőrzést modellezi.

### 1. rész – Utazó (TCP kliens)

- Az Utazó vagy vásárol jegyet, vagy bemutatja a meglévő jegyét.
- Jegyvásárlás: küld egy üzenetet a járatszám megadásával; a szerver vagy visszaad egy azonosítót, vagy jelez sikertelenséget.
- Jegybemutatás: az Utazó elküldi a jegy azonosítóját; a szerver visszaigazolja, sikeres vagy sikertelen.
- Ha előre van jegy, az azonosítót argumentumként adjuk meg; különben először vásároljon.
- A járatszámot a felhasználótól kérje.

### 2. rész – Sofőr (TCP szerver)

- Egyszerre több Utazót kezeljen.
- Induláskor kapja meg a járatszámot és egy JSON fájlt a már kiadott jegyekkel.
- Jegyvásárlásnál ellenőrizze a járatszámot, és generáljon egy véletlenszerű azonosítót, ha minden rendben.
- Jegybemutatásnál ellenőrizze a jegy érvényességét, és válaszoljon.

### 3. rész – Bankkártyás fizetés

- A jegyigénylő üzenet most tartalmaz kártyaszámot.
- 75% eséllyel kártyával fizet, egyébként készpénzzel (00000000 kártyaszám).
- Kártyaszám véletlenszerűen generálódik.

### 4. rész – Bank (UDP szerver)

- Ha kártyával fizetnek, a Sofőr ellenőrzi a fedezetet a Banknál.
- Küld egy lekérdezést a kártyaszámra, a Bank 50% eséllyel engedélyezi a fizetést.
- Ha nincs fedezet, a jegyvásárlás sikertelen.