# The Card Lens — a nickname, not a primitive

> **Status: candidate material.** A blob, not authority. It becomes citable only
> when `declared_card_lens.candidate.act.json` passes the gate.
>
> **One primitive only.** The LogLine Act is the single primitive of the whole
> system. *Card* is an opinion — a nickname for talking, for UI. Agents may call
> it *board*. The surface may call it *deck*, *hand*, *table*, *game*. Inside the
> system it is the same LogLine Act that registered the Constitution. If a "card"
> ever needs to be anything other than an Act, that is drift — stop.

## The lens

A UI lens does not change what exists; it changes how we *talk* about what
exists. The Card Lens lets a human or an agent speak in cards while the system
keeps minting nothing but Acts.

| Nickname | What it actually is |
| --- | --- |
| **card** | a LogLine Act, rendered |
| **front** | how the surface shows the Act's nine slots + AUX |
| **play a card** | submit a candidate to the gate (admission) |
| **table** | the ledger — admitted Acts only |
| **board** | agent-facing name for the table |
| **deck** | a pack (loadable vocabulary) — never canon |
| **hand** | a projection of cards available to play now |
| **game** | a run — one bounded cycle of Acts |
| **move** | a single Act inside a game |

## The law that keeps it honest

The danger of any card UI is a beautiful table backed by nothing — a card shown
"down" that the ledger never accepted (UI-green-without-evidence). So:

- **no card is down until the gate admits it;**
- **the table renders only admitted Acts;** a candidate on screen must be
  visibly *held*, not *played*;
- **the vocabulary is a pack, never canon;**
- **the nickname creates no authority — only the Act behind it does.**

Playing *is* admission. The gate is the only thing that turns a held card into a
played one. This is already proven: the presence home's "record an act" box
(passport.minilab.work) is the first card, the live feed is the first table — a
blank note card played onto the real ledger, through the real gate.

## Why one stream, three readers

The same act-stream is read three ways, which is the whole elegance:

- the **human** plays cards and watches the table;
- the **agent** plays moves onto the board and is *formed* by the cycle;
- the **Academy** reads the identical stream as evidence and proposes new cards.

One medium, three readers, one primitive. The Card Lens is the human-facing
half of the `human-ai-relay-as-actstream` front: the relay between Dan, agents,
Devin, local models, and Apps when every consequential handoff has Act shape.
