# What needs to exist in this ecosystem

> Written 2026-06-15, after a long day of talking it through. **Material, not
> authority** — a map, not canon. If a line here disagrees with the pinned
> schema or an admitted rule, the rule wins.
>
> Status tags: **[built]** runs today · **[partial]** exists, incomplete ·
> **[missing]** designed, not built.

## The frame (the only thing that is non-negotiable)

```
One primitive:  the LogLine Act (nine flat string slots + AUX + hashes).
One engine:     the gate (the single admission path).
Everything else is a projection, a reactor, a door, a nickname, or a pack.
No second primitive. No second engine. No second ledger. No new authority.
If it can't be expressed as Acts + projections + reactors over the one gate,
it does not belong.
```

Capture is easy; truth is hard. A candidate is not truth. Only the gate admits.

---

## I. The irreducible core — exactly one of each

- **The Act** — nine flat string slots (`who did this when confirmed_by if_ok
  if_doubt if_not status`) + top-level AUX + three hashes (tuple/content/envelope,
  JCS+sha256). `id == content_hash`. The only primitive. **[built]**
- **The Gate** — the one path that turns a candidate into an admitted Act; admission
  is not execution. **[built]**
- **The Ledger** — append-only store of admitted Acts; the table. Custody, never
  authority. **[built]** (Supabase `logline_acts`)
- **Canon** — the pinned rules the gate obeys; loaded, never restated. **[built]**

## II. The reactive loop — the "orchestration engine" (it is just the engine, doing one more job)

- **The Bell** — every admitted Act broadcasts live; listeners wake. **[built]** (Realtime, migration 0007)
- **The Clock / Ruler** — fires scheduled Acts when their time comes; beats are
  candidates, not commands. *For the lab and for you it is the same clock — only the
  hash differs.* **[built]** (`lab-clock`)
- **Selectors** — queries over admitted Acts: due work, open ghosts, "Acts that cite
  my hash." **[partial]** (projections exist; no general selector surface yet)
- **Reactors** — watch a selector → **propose a candidate or send a notification**;
  never admit. The agent runtime, the notifier, the dealer are all reactors. **[partial]** (pattern proven; few concrete ones)
- **The Dealer / router** ("biper") — routes each Act to whose hand it lands in, by
  reading its own slots (`who/if_ok/if_doubt/if_not`/subject) + subscriptions. The one
  genuinely new small piece, and it is a projection + a router, never authority. **[missing]**
- **Projections** — rebuildable views: registry, audit, passports, visas, the
  card-table, "my pager." Droppable; never truth. **[partial]**

## III. Identity & authority — all as Acts

- **Passport** — `registered.*` Act; LAB ID = its content hash. **[built]**
- **Visa** — `issued.visa` Act (scope + class + expiry); revocation is a new Act. **[built]**
- **Auth binding** — `bound.auth_subject` links a rented login organ (Supabase Auth)
  to a passport. **[built]**
- **Presence (strong sensor)** — Touch ID / passkey so *login is the act's witness*,
  not just a token. **[partial]** (passkeys enabled in Supabase; SPA wiring pending)
- **The visa-floor at the gate** — the gate consults visas before admitting a
  consequence-class candidate ("the crown"). **[missing]**

## IV. The bodies — reactors that are alive

- **Agent runtime** — a reactor that reads **recipe Acts** ("what to spawn") and
  spawns bodies; a body's moves come back as candidates. There is no special runtime —
  it is a reactor whose output is a living thing. **[partial]** (`lab-agent` body exists; recipe→spawn wiring pending)
- **The Academy** — reads the same act-stream as evidence, forms agents, turns patterns
  into new cards/instruction. **[partial]** (doctrine drafted; not built; needs the gate's four-outcome drain)
- **Law:** a body's moves are candidates. No body admits.

## V. The surfaces — projections with buttons; never authority

- **Presence home / Card Table** — the human plays cards (records Acts) and sees the
  table; only admitted Acts appear. **[partial]** (record-an-act + live feed live on `passport.minilab.work`; card rendering pending)
- **The Card Lens** — card/board/deck/table/hand/game are nicknames for the one Act;
  playing = admission. **[partial]** (drafted `santo-andre.card-lens.v0`, not admitted)
- **control / places** — cockpit + visual directory. **[partial]** (control live; places disconnected — Clerk + an :8080 control-plane both absent)
- **The Notifier** — a reactor that taps your physical life (WhatsApp/Telegram) when
  your hash is cited. *The ledger reaching out of the abstract and into where you live.* **[missing]**

## VI. The doors — adapters; candidates in, projections out

- **CLI / HTTP / MCP / ACP** — all converge on the one gate; none admits locally. **[built]**
- **Devin (ACP)** — installed and proven. **[built]**
- **GitHub / Google** — outbound polling legal now; webhooks wait on the alfândega. **[missing]**

## VII. The nation — the research program

- **Research Profile + 10 fronts + 4 lanes** — admitted (`c0551d65…`). **[built]**
- **Milestones / Short-term actions / Experiments** — founding chain admitted (13 Acts). **[built]**
- **EXP-001 (pre-ghost detector)** — admitted but inert; needs to *run* and deposit a
  finding. **[partial]**
- **Per-front milestones/actions** — 21 candidates staged; activate per lane. **[partial]**
- **Externalization** — RO-Crate / DOI / model-cards etc. as **projections of the
  ledger**. **[partial]** (declared; not wired)

## VIII. The places — where it physically lives

- **Capital (lab-8gb)** — the only pen; holds binaries, never repos. **[built]**
- **Workforce (lab-512)** · **Desktop / draft seat (lab-256)**. **[built]**
- **GitHub `Santo-Andre-Laboratory`** (CORPUS, ATLAS) — source/material home. **[built]**
- **Supabase** — custody + projections + the bell. **[built]**

---

## The laws that bind all of it

1. **One primitive** — the LogLine Act.
2. **One gate** — only it admits; everything else proposes or notifies.
3. **One engine** — no parallel runtime, engine, or ledger.
4. **Append-only** — change is a new Act; supersede, never edit.
5. **Projections are not authority** — droppable, rebuildable, or they are clandestine state.
6. **Capture is easy; truth is hard** — candidate ≠ truth; generated ≠ admitted.
7. **Names are opinions** — card/board/deck create no authority; only the Act behind them does.
8. **Canon is loaded, never restated** — the schema wins, silently.
9. **Consequence needs a signer** — T3 / external effect requires a human hand; the gate consults visas.
10. **Material is pointed at, never custodied as truth** — files by hash; the Act carries the meaning.

---

## The shortest path to "alive" (tonight's order)

```
1. submit the Card Lens — let the gate speak, not us
2. the Notifier — your hash cited → your phone buzzes (the abstract touches your life)
3. Touch ID login — presence becomes physical
4. the Card Table — the ledger, rendered as cards you play
5. EXP-001 breathes — the clock deals, the agent answers, a finding lands on the table
```

> Everything above already is, or reduces to: **Acts on one ledger, a gate that
> admits them, a bell that announces them, reactors that propose the next one.**
> Nothing else needs to exist. Everything else is a nickname.
