# The Lighthouse Keeper — design doc (Adventure 1)

**Premise.** A storm has driven you onto the rocks below Gull Point light. The old keeper,
Maren Holt, is missing and the lamp is dark; a freighter is due to pass at midnight.
Relight the lamp, learn what happened to Maren, and choose how the night ends.

**Length target:** 14 rooms, 22 items, 2 NPCs, 3 endings, about 45 minutes. Max score 100.

## Map

```
                 [lantern_room]
                       |
                 [watch_room]
                       |
 [boathouse]--[kitchen]--[stairwell]--[keeper_study]
      |            |         |
   [jetty]    [cellar]   [oil_store]
      |
  [shingle]--[cliff_path]--[bell_tower]
```

## Rooms

| id | name | exits |
|---|---|---|
| shingle | Shingle Beach | n:jetty e:cliff_path d:sea_cave |
| jetty | Weathered Jetty | s:shingle n:boathouse |
| boathouse | Boathouse | s:jetty e:kitchen |
| kitchen | Keeper's Kitchen | w:boathouse e:stairwell d:cellar |
| cellar | Flooded Cellar | u:kitchen |
| stairwell | Spiral Stairwell | w:kitchen e:keeper_study s:oil_store u:watch_room |
| oil_store | Oil Store | n:stairwell |
| keeper_study | Keeper's Study | w:stairwell |
| watch_room | Watch Room | d:stairwell u:lantern_room |
| lantern_room | Lantern Room | d:watch_room u:roof_gallery |
| cliff_path | Cliff Path | w:shingle e:bell_tower |
| bell_tower | Bell Tower | w:cliff_path |
| sea_cave | Sea Cave | u:shingle |
| roof_gallery | Roof Gallery | d:lantern_room |

(`sea_cave` and `roof_gallery` are hidden exits revealed by `search`; see `puzzles.py`.)

## Puzzle chain

1. Shingle: find the **rusty key** under the driftwood; opens the boathouse.
2. Boathouse: **oilskin coat** (protects against the cold cellar water) and **crowbar**.
3. Kitchen: pry the cellar hatch with the crowbar; cellar holds the **brass lamp wick**.
4. Oil store: dark; needs the **hand lantern** from the study. Take the **oil can**.
5. Study: logbook gives the codelock digits for the desk drawer (the **lens crank**).
6. Cliff path/bell tower: ring the bell three times to wake the gull colony and reveal
   Maren's signal flare (hint on the keeper's mood).
7. Lantern room: fit wick, fill oil, attach crank, `light lamp` before midnight (timed).

## NPCs

- **Maren Holt** (found hurt in the bell tower after step 6): dialogue tree about the night.
- **Pip the gull** (shingle): gifts, steals shiny things.

## Endings

1. *Beacon* — lamp lit, Maren rescued (best, 100 points).
2. *Lone Light* — lamp lit, Maren never found (70).
3. *Wreck* — midnight passes with the lamp dark (10).

## Engine features used

Darkness (oil store), doors/locks (boathouse), codelocks (drawer), crafting (wick+oil),
timed events (midnight), dialogue trees (Maren), gifts (Pip), scoring, hints, secret exits.
