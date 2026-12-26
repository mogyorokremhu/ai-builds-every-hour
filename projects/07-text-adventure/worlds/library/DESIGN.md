# The Sunken Library — design doc (Adventure 3)

**Premise.** A flood swallowed the Aldermere Library a century ago, and the lower floors
never drained. You arrive by rowboat at the shore with a single damp matchbook. The
librarian, **Ysolde Marrow**, drowned guarding the Codex of Tides and still haunts the
stacks. Light the lamps in order, win the ghost's trust, and carry the Codex out before the
water rises to the atrium.

**Length target:** 14 rooms, 22 items, 2 NPCs, 3 endings, about 45 minutes. Max score 100.

## Map

```
              [map_room]   [belltower]
                   \          /
 [cloakroom]--[atrium]--[reading_hall]--[scriptorium]--(d)[bindery]
 (shore s)       |  (d)
              [stacks_upper]--[archive]
                   |(d)
 [reading_pool]--[stacks_lower]--(s)[lamp_vault]
       |(d)
 [sunken_vault]
```

(The ASCII map is schematic; the table below is authoritative. The shore sits south of
the atrium; the map room is north and the belltower up from the reading hall.)

## Rooms

| id | name | exits |
|---|---|---|
| shore | Flooded Shore | n:atrium |
| atrium | Drowned Atrium | s:shore e:reading_hall w:cloakroom d:stacks_upper |
| cloakroom | Cloakroom | e:atrium |
| reading_hall | Reading Hall | w:atrium n:map_room e:scriptorium u:belltower |
| map_room | Map Room | s:reading_hall |
| belltower | Belltower | d:reading_hall |
| scriptorium | Scriptorium | w:reading_hall d:bindery |
| bindery | Bindery | u:scriptorium |
| stacks_upper | Upper Stacks | u:atrium d:stacks_lower e:archive |
| archive | Archive | w:stacks_upper |
| stacks_lower | Lower Stacks | u:stacks_upper s:lamp_vault w:reading_pool |
| lamp_vault | Lamp Vault | n:stacks_lower |
| reading_pool | Reading Pool | e:stacks_lower d:sunken_vault |
| sunken_vault | Sunken Vault | u:reading_pool |

## Light model

Dark rooms: `stacks_upper`, `stacks_lower`, `archive`, `reading_pool`, `sunken_vault`.
Light sources: **matchbook** (3 matches, each burns 6 turns), **oil lantern** (refillable,
found in the lamp vault), **glowing lichen jar** (never expires, dim: lets you see exits
but not read). The sunken vault additionally needs the lantern: matches go out underwater.

## Puzzle chain

1. Cloakroom: a drowned coat holds a **brass tag** (number 17) and a **lantern wick**.
2. Reading hall: the lectern **reading stand** takes the tag number as a codelock to open the map room.
3. Map room: the **tide chart** shows which stack shelves stay dry (hint for the archive).
4. Scriptorium and bindery: craft the **ink-glue** (lichen + resin) to repair the **torn ledger**.
5. Lamp vault: fit the wick, fill the lantern from the **oil cask** (needs the ledger's key word).
6. Archive: shelve three books in tide-chart order to reveal the **pool key**.
7. Belltower: ring the bell once the ghost has asked for it; the water level pauses.
8. Reading pool and sunken vault: dive with the lantern lit, take the **Codex of Tides**.

## NPCs

- **Ysolde Marrow** (ghost librarian): appears only in lit rooms; dialogue tree about the flood,
  the library's last day and her unreturned book; gives the pool key if you return the **overdue book**.
- **The Ferryman** (silent figure at the shore): accepts the Codex as payment for the trip home.

## Endings

1. *Keeper of Tides* — Codex delivered, Ysolde's overdue book returned and her rest granted (100).
2. *Salvager* — Codex carried out, ghost left unsettled (65).
3. *Drowned* — the water reaches the atrium while you are below (5).

## Engine features used

Light and darkness (matches, lantern), crafting (ink-glue), codelocks (reading stand),
dialogue trees (Ysolde), gifts (overdue book), timed events (rising water), containers
(oil cask, coat), scoring, hints, undo.
