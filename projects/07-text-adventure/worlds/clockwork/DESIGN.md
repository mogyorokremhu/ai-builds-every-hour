# Clockwork Manor — design doc (Adventure 2)

**Premise.** You arrive at Thorne Manor to collect an inheritance and find the great clock
stopped at 11:47. Old Horatio Thorne, the clockmaker, built the house as one machine; if the
clock is not restarted before the final chime of midnight the mechanism seizes and the house
locks itself forever with you inside. Restart the clock, meet the house's automaton
butler, and decide who inherits the manor.

**Length target:** 14 rooms, 24 items, 2 NPCs, 3 endings, about 50 minutes. Max score 100.

## Map

```
 [workshop]                     [clock_face]
     |                               |
 [library]--[foyer]--[clock_hall]  [belfry]
                |       |   |         |
             [gate]  [orrery] [gear_cellar]--[boiler]
 [music_room]--[gallery]--[landing]--[nursery]
```

(The ASCII map is schematic; the table below is authoritative.)

## Rooms

| id | name | exits |
|---|---|---|
| gate | Iron Gate | n:foyer |
| foyer | Great Foyer | s:gate e:clock_hall w:library u:gallery |
| clock_hall | Clock Hall | w:foyer n:orrery d:gear_cellar |
| orrery | Orrery | s:clock_hall |
| gear_cellar | Gear Cellar | u:clock_hall e:boiler |
| boiler | Boiler Room | w:gear_cellar |
| library | Library | e:foyer n:workshop |
| workshop | Clockmaker's Workshop | s:library |
| gallery | Portrait Gallery | d:foyer e:music_room u:landing |
| music_room | Music Room | w:gallery |
| landing | Spiral Landing | d:gallery w:nursery u:belfry |
| nursery | Toy Nursery | e:landing |
| belfry | Belfry | d:landing u:clock_face |
| clock_face | Clock Face | d:belfry |

(`clock_face` is locked until the belfry lever pattern is set; the workshop is behind a
sliding bookcase in the library. See `puzzles.py` once written.)

## Puzzle chain

1. Foyer: the butler automaton **Cogsworth-9** is wound down; find its **winding key** in the
   music room's music box (play the right tune with the **pin cylinder**).
2. Library: the bookcase slides when three volumes are pulled in date order (clue in the gallery portraits).
3. Workshop: **brass escapement** and **mainspring** (needs the boiler's steam to temper it).
4. Boiler: light the boiler with **coal** from the cellar and a **match** from the nursery.
5. Gear cellar: set the **gear lever** network (3 linked levers) to engage the drive train.
6. Orrery: align three planets to open the drawer holding the **pendulum bob**.
7. Belfry: fit escapement, mainspring and bob, then `start clock` before the midnight chime.

## NPCs

- **Cogsworth-9** (automaton butler): wound by the key; dialogue tree about the Thorne family and a gift rule for oil.
- **Lady Evelyn Thorne** (portrait that speaks once the gallery lamp is lit): hints on the heir question.

## Endings

1. *Heir of Time* — clock restarted, Cogsworth-9 freed (best, 100 points).
2. *Caretaker* — clock restarted, butler left unwound (70).
3. *Seized* — midnight passes with the clock stopped (10).

## Engine features used

Levers and switch networks (gear cellar), crafting (mainspring), codelocks (orrery),
timed events (midnight chime), dialogue trees (Cogsworth-9), gifts (oil), hidden doors
(bookcase), scoring, hints, fuel burn (boiler).
