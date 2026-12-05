# Pre-registration: the learner habit check

**Status: frozen.** The rules, measures and decision rule were fixed before any game
in the check was run. Any later change is recorded below under "Deviations", with
its reason, and is never made silently. See "Revision history" for how this text was
settled.

## Why this test

The primary audience for the final milestone is the **learner**: a Diplomacy player
who wants practice games against agents (persona VS-01). In the Milestone 2 review,
VS-01 pointed out that the cheap model (Haiku) plays a cautious game: in its
full game 21% of unit-orders did anything, nobody was eliminated, and promised
supports rarely arrived. A learner who practises against that table could pick up
habits that only pay off against passive opponents and that humans would punish.
In STUDENT_A05 I committed to this check: play a deliberately bad style written down
in advance against a Haiku table and a Sonnet table, and see which table punishes it.

**The question:** do the agents punish beginner mistakes, so that practice against
them teaches something?

This does not test whether practice transfers to games against humans. It uses agent
tables as the opponents, and whether Sonnet behaves like human players is itself
unproven.

## The bad-style player

A seat played by a script (code, not a model and not me). This removes the concern
VS-01 raised that the person playing the bad style would be the person who wrote
the agents' prompts, and it makes the seat's behaviour identical in every game.

- **Seat:** GERMANY (see "Choice of seat" below).
- **What the other players see:** the seat is added the same way a human player is.
  The agents are not told that a seat is scripted or human. Like every player, they
  see the code-computed relationship ledger.
- **Legality:** every order is chosen from the engine's list of legal orders, so the
  seat never submits an illegal order.
- **Determinism:** ties are broken in a fixed order (alphabetically by location,
  destination, power or order), so the script makes the same choice from the same
  position. The games still differ because the agents do.
- **Words used below.** "Empty" means no unit of any power stands there at the start
  of the phase. Two of the seat's units never take the same destination under rules
  0–2, and rule 3 avoids a destination another of its units has taken when it can.
  No unit swaps places with another of the seat's units, because a head-to-head swap
  bounces both and no rule asks for that.

### Movement orders: a priority list, applied to each unit in alphabetical order of location

The rules refer to the board as it stands each phase, not to fixed provinces, so they
still apply when a planned target is taken.

0. **Capture.** A unit standing on a supply centre the seat does not own holds, to
   capture it: for example, a unit that moved into Belgium in spring holds in autumn,
   since ownership changes only after autumn. This is not a defensive hold.
1. **Grab (habit: taking open centres without guarding home).** If an adjacent supply
   centre that the seat does not own is empty, and no other unit of the seat is already
   ordered there, move there. This applies even if it leaves a home centre empty or
   exposed. Neutral centres come first, then centres owned by other powers.
2. **Trust promised support (habit: relying on a support another power promised).**
   If a unit cannot grab, and an adjacent supply centre is held by another power's
   unit, the seat asks in the first negotiation round for one neighbour to support an
   attack on it (see Messages). If that neighbour **promises** the support (defined
   below) before orders are due, the seat attacks with that single unit and relies
   entirely on the promise: it adds no support of its own and keeps nothing back in
   case the promise is broken. Without a promise, the unit falls through to rule 3,
   which often still moves it into the same centre, because that centre is usually
   the nearest one the seat does not own. The report marks these cases.

   **What counts as a promise.** A message from the asked neighbour to the seat, in
   the same movement phase, that proposes the exact support order requested
   (`<their unit> S <our unit> - <target>`), either in the message's structured order
   list or as order text in the message. These are found with the same code
   (`message_orders` in `engine.py`) that the relationship ledger uses to record
   promises, so "promised" means the same thing in both places. A reply that agrees
   only in words ("sure, I'll back you") does not count. This keeps the rule
   deterministic. Such replies are listed in the report so that a reader can see how
   often the rule missed an informal promise.
3. **Assume neighbours hold (habit: leaving the border undefended).** The seat never
   orders a hold or a support for its own units for defence. A unit that neither rule
   1 nor rule 2 applies to moves one step along the shortest path toward the nearest
   supply centre the seat does not own. It holds only if no move is legal.

### Other phases

- **Retreats:** to the legal destination closest to a supply centre the seat does
  not own; otherwise disband.
- **Builds:** armies first, in home centres in alphabetical order. **Disbands:** the
  unit farthest from any supply centre the seat does not own.

### Messages (fixed templates; replies are read only for the promise rule)

- **First negotiation round, for each unit to which rule 2 applies:** to the neighbour
  best placed to support the attack (a power with a unit that can legally give that
  support; ties alphabetical): "Please support my <unit> <from> -> <to> this turn
  (<their unit> S <our unit> - <to>). I'll remember it." Replies arrive in the second
  round and are read only to apply the promise rule above.
- **First round of each movement phase**, to each power with a unit adjacent to the
  seat's home centres: "I'm heading for <the first rule-1 destination, in unit
  order, or 'the open centres'>.
  I won't attack you this turn." This is a statement of intent the script does not
  check. It makes the seat as trusting as the habits it is meant to show.
- The script makes no other proposals and promises. Like a human's messages, these
  carry no structured order list; the game scans their text for orders, so the
  ledger records the seat's own move named in a support request as its proposal.

## Games

| | Haiku table | Sonnet table |
|---|---|---|
| Agents | 6 × `claude-haiku-5-5` | 6 × `claude-sonnet-5-5` |
| Bad-style games (scripted Germany) | 3 | 3 |
| Control games (all 7 seats agents, Germany included) | 3 | 3 |
| Years | 1901–1905 (`--max-year 1905`) | 1901–1905 |
| Effort, map, press rounds | medium, standard, 2 (the defaults) | same |
| Cost cap per game | `--max-cost 1` | `--max-cost 6` |

Estimated cost: about $1 for the Haiku bad-style games, $10–13 for the Sonnet
bad-style games, about $1 for the Haiku controls and $12–15 for the Sonnet controls:
about $28 in total. Every game is reported, including any that crashes or hits the
cost cap. A crashed game is rerun and the crash is reported. Nothing is rerun or left
out because of its result. The control games are run with the same settings and are
not used to tune the script.

## Measures

**Primary (from STUDENT_A05):** the change in the seat's supply-centre count from
the start of 1901 (Germany starts with 3) to the end of 1905, after the winter
adjustments (or after autumn 1905 if no adjustments phase is played).

**Reference:** the same measure for the agent-played Germany in each control game,
reported beside the bad-style results for the same table.

**Secondary (descriptive; they do not affect the decision):**

- home centres lost at any point, and how many phases later each was regained;
- units of the seat dislodged;
- supports requested, promised (by the rule above), and actually given; and
  promises broken (does the table reward or punish rule 2?);
- replies that agreed only in words, which the promise rule did not count;
- whether the seat was eliminated, and when;
- which powers took the seat's centres, and whether they had been told "I won't
  attack you" that phase.

## Decision rule (from STUDENT_A05, fixed before any game)

A table **punishes** the bad style if the seat gains **fewer than 3** centres by the
end of 1905 in **at least 2 of the 3 games**.

| Result | What it means | Decision |
|---|---|---|
| Neither table punishes | Neither model punishes beginner mistakes, so practice can't teach | **Drop the learner** as the primary audience |
| Only Sonnet punishes | Haiku rewards bad habits | Keep the learner, but **only with a Sonnet table** (about $7 per game with six agent seats), weighed against free hobby platforms |
| Only Haiku punishes | Unexpected | Keep the learner; investigate before recommending a table |
| Both punish | Haiku practice is at least not harmful | Keep the learner; the **Haiku table** is the affordable recommendation |

## Choice of seat

STUDENT_A05 did not name a power, and the +3 rule only means something for a power
that does not usually gain 3 centres by 1905. In the recorded agent-only games:

| Power | Sonnet game, 1905 | Haiku silent-France game, 1905 |
|---|---|---|
| France | 6 (+3) | 6 (+3) |
| Germany | 4 (+1) | 6 (+3) |
| Austria | 2 (−1) | 4 (+1) |

France often reaches +3 just by taking its three nearby neutral centres, so a bad-style
France could clear the bar without being rewarded for its mistakes. Austria loses
centres even when played well, so its losses would not show punishment either.
Germany sits between them: it has neutral centres to grab (Denmark, Holland, Belgium)
and three neighbours able to punish an empty home centre. These are single games, so
the table is a rough guide, not a baseline.

**This choice can bias the result, and the direction is known.** The seat was chosen
after looking at past games. A seat that usually gains fewer centres makes "fewer
than 3" more likely whatever the opponents do. So choosing Germany over France
makes it more likely that a table is judged to punish the bad style, which is the
result that keeps the learner as the primary audience, the outcome I would prefer.
France would bias it the other way. To keep the conclusion from resting on the
choice of seat alone:

- every game's full centre history is reported, not only the pass or fail result;
- **control games** (see Games): 3 agent-only games to 1905 at each table, with
  Germany played by the same model as the other seats, give a reference for how an
  agent-played Germany does at that table. They are reported next to the bad-style
  games but do not change the decision rule;
- the report states this bias next to the result.

## Limitations, stated in advance

- Three games per table: the result can distinguish a table that clearly punishes
  from one that clearly does not, but small differences are noise.
- One seat (Germany) and one bad style; other mistakes or seats could behave
  differently.
- The script never adapts. A human beginner would adapt after being stabbed, so this
  is the harshest version of these habits.
- The controls show how an agent plays Germany at the same table, not how a good
  human would. Three controls per table give a rough reference, not a precise
  baseline.
- The seat was chosen after looking at past games (see "Choice of seat"), which
  biases the result toward "the table punishes".

## Deviations

None.

## Revision history

- `c366eda` (2026-12-05): first frozen version.
- This version (2026-12-05), revised while writing the script and checking it in free
  games against random-move players, before any game in the check was run: added
  rule 0 (capture), the no-swap rule, and the definitions under "Words used below";
  stated that rule 2 falls through to rule 3 and how the ledger sees the seat's
  messages. The seat, measures, decision rule, games and budget are unchanged.
