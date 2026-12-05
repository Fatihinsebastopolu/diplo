"""The learner habit check: a scripted 'bad-style' player (docs/preregistration-habit-check.md).

The seat plays three beginner habits by fixed rules, so every game applies them the
same way and nobody (in particular, not the author of the agents' prompts) adapts
them during play:

  0. a unit standing on a centre the seat does not own holds, to capture it;
  1. grab: move into an adjacent empty centre the seat does not own, even if that
     leaves home undefended (neutral centres first, then other powers');
  2. trust promised support: ask a neighbour to support an attack on an adjacent
     centre held by another power's unit; attack with that single unit only if the
     neighbour promises the exact support order, and rely on it entirely;
  3. assume neighbours hold: never hold or support for defence; otherwise step
     toward the nearest centre the seat does not own.

Implementation choices within the pre-registered text:
- "empty" means no unit of any power stands there at the start of the phase;
- ties are always broken alphabetically (by location, destination, power, order);
- two of the seat's units never take the same destination under rules 1 and 2, and
  rule 3 avoids a destination another of its units has taken when it can;
- the "heading for" message names the first rule-1 destination in unit order;
- a promise is the exact support order among the orders the runner extracted from
  the neighbour's message (structured list or text, via `message_orders`), i.e.
  the same orders the relationship ledger counts as promises.

Like a human seat, it sends plain-text messages with no structured order list; the
runner scans the text for orders exactly as it does for a human's messages.
"""

from __future__ import annotations

from collections import deque

from .agents import Agent, OrderOutcome
from .engine import normalize_order, validate_orders


def _base(loc: str) -> str:
    return loc.split("/")[0]


class BadStyleAgent(Agent):
    kind = "bad-style"

    def __init__(self, power: str):
        super().__init__(power)
        self.game = None
        self.log = lambda *a, **k: None
        self._plans: dict[str, dict] = {}
        self._dist: dict[tuple, dict] = {}

    def bind(self, game, log=None):
        """Called by the runner: the script reads the board directly, as a player looking at it would."""
        self.game = game
        if log is not None:
            self.log = log

    # ---------------------------------------------------------------- board facts
    def _owner(self) -> dict[str, str]:
        return {c: p for p in self.game.powers for c in self.game.get_centers(p)}

    def _occupied(self) -> dict[str, str]:
        """Province -> power with a unit there."""
        return {_base(u.split()[1]): p for p in self.game.powers for u in self.game.get_units(p)}

    def _targets(self) -> set[str]:
        """Supply centres the seat does not own."""
        return set(self.game.map.scs) - set(self.game.get_centers(self.power))

    def _distance(self, unit_type: str, loc: str, targets: set[str]) -> int:
        """Moves for a unit of this type at loc to reach any target province (BFS on the map, no convoys)."""
        key = (unit_type, loc, frozenset(targets))
        if key in self._dist:
            return self._dist[key]
        m = self.game.map
        seen, q = {loc}, deque([(loc, 0)])
        best = 10**6
        while q:
            here, d = q.popleft()
            if _base(here) in targets:
                best = d
                break
            for nxt in m.locs:
                nxt = nxt.upper()
                if nxt not in seen and m.abuts(unit_type, here, "-", nxt):
                    seen.add(nxt)
                    q.append((nxt, d + 1))
        self._dist[key] = best
        return best

    @staticmethod
    def _moves(orders: list[str]) -> list[str]:
        """Plain moves (no convoys) from a unit's legal orders."""
        return sorted(o for o in orders if len(o.split()) == 4 and o.split()[2] == "-")

    # ---------------------------------------------------------------- movement plan
    def plan(self, phase: str) -> dict:
        """Decide this movement phase once (cached), before negotiation, from the board at its start."""
        if phase in self._plans:
            return self._plans[phase]
        g = self.game
        all_orders = g.get_all_possible_orders()
        owner, occupied, targets = self._owner(), self._occupied(), self._targets()
        units = sorted(g.get_units(self.power), key=lambda u: u.split()[1])
        claimed: set[str] = set()
        decided: dict[str, dict] = {}

        # rule 0: stay on a centre we are capturing
        for u in units:
            if _base(u.split()[1]) in targets:
                decided[u] = {"rule": 0, "order": f"{u} H", "dest": _base(u.split()[1])}
                claimed.add(_base(u.split()[1]))

        # rule 1: grab an empty centre we do not own; neutral first
        for u in units:
            if u in decided:
                continue
            opts = []
            for o in self._moves(all_orders.get(u.split()[1], [])):
                dest = _base(o.split()[3])
                if dest in targets and dest not in occupied and dest not in claimed:
                    opts.append((0 if dest not in owner else 1, dest, o))
            if opts:
                _, dest, o = min(opts)
                decided[u] = {"rule": 1, "order": o, "dest": dest}
                claimed.add(dest)

        # rule 2: ask for support against an adjacent centre held by another power's unit
        for u in units:
            if u in decided:
                continue
            for o in self._moves(all_orders.get(u.split()[1], [])):
                dest = _base(o.split()[3])
                defender = occupied.get(dest)
                if dest not in targets or defender in (None, self.power) or dest in claimed:
                    continue
                support = f"S {u} - {dest}"
                helpers = sorted((p, x) for p in g.powers if p not in (self.power, defender)
                                 for x in g.get_units(p) if f"{x} {support}" in all_orders.get(x.split()[1], []))
                if helpers:
                    helper, hunit = helpers[0]
                    decided[u] = {"rule": 2, "attack": o, "dest": dest, "helper": helper,
                                  "request": normalize_order(f"{hunit} {support}")}
                    claimed.add(dest)
                    break

        # rule 3: step toward the nearest centre we do not own (never a defensive hold)
        for u in units:
            if u in decided:
                continue
            decided[u] = self._step(u, all_orders, targets, claimed, self._moving(decided))

        home_adjacent = sorted({p for p in g.powers if p != self.power for x in g.get_units(p)
                                for h in g.map.homes[self.power] if g.map.abuts(x.split()[0], x.split()[1], "-", h)})
        grabs = [d["dest"] for u, d in decided.items() if d["rule"] == 1]
        plan = {"units": decided, "home_adjacent": home_adjacent,
                "heading": grabs[0] if grabs else "the open centres"}
        self._plans[phase] = plan
        return plan

    @staticmethod
    def _moving(decided: dict) -> dict[str, str]:
        """Province of each of the seat's units that is moving -> its destination province."""
        return {_base(u.split()[1]): d["dest"] for u, d in decided.items()
                if d["rule"] == 2 or " - " in d.get("order", "")}

    def _step(self, u, all_orders, targets, claimed, moving) -> dict:
        here = _base(u.split()[1])
        # never swap places with one of our own units: a head-to-head swap bounces both
        moves = [o for o in self._moves(all_orders.get(u.split()[1], []))
                 if moving.get(_base(o.split()[3])) != here]
        if not moves:
            return {"rule": 3, "order": f"{u} H", "dest": _base(u.split()[1]), "note": "no legal move"}
        t = u.split()[0]
        scored = sorted((self._distance(t, o.split()[3], targets), _base(o.split()[3]) in claimed, o) for o in moves)
        unclaimed = [s for s in scored if not s[1]]
        d, _, o = min(unclaimed) if unclaimed else scored[0]
        claimed.add(_base(o.split()[3]))
        return {"rule": 3, "order": o, "dest": _base(o.split()[3])}

    # ---------------------------------------------------------------- agent interface
    def negotiate(self, snap, press, round_idx, rounds):
        if round_idx != 0 or snap.phase_type != "M":
            return []
        p = self.plan(snap.phase)
        out = []
        for to in p["home_adjacent"]:
            out.append({"to": to, "text": f"I'm heading for {p['heading']}. I won't attack you this turn.",
                        "proposed_orders": []})
        for u, d in sorted(p["units"].items()):
            if d["rule"] == 2:
                frm, to_ = d["attack"].split()[1], d["attack"].split()[3]
                out.append({"to": d["helper"],
                            "text": f"Please support my {u.split()[0]} {frm} -> {to_} this turn "
                                    f"({d['request']}). I'll remember it.",
                            "proposed_orders": []})
        return out

    def orders(self, snap, press):
        if snap.phase_type == "M":
            submitted = self._movement_orders(snap, press)
        elif snap.phase_type == "R":
            submitted = self._retreats(snap)
        else:
            submitted = self._adjustments(snap)
        v = validate_orders(submitted, snap)
        return OrderOutcome(submitted, v.accepted, list(v.errors), list(v.errors))

    def _movement_orders(self, snap, press):
        p = self.plan(snap.phase)
        targets = self._targets()
        all_orders = self.game.get_all_possible_orders()
        claimed = {d["dest"] for d in p["units"].values() if d["rule"] in (0, 1, 3)}
        orders = []
        for u, d in sorted(p["units"].items()):
            if d["rule"] != 2:
                orders.append(d["order"])
                self.log("bad_style", phase=snap.phase, unit=u, rule=d["rule"], order=d["order"], fell_back=False)
                continue
            replies = [m for m in press if m.phase == snap.phase and m.sender == d["helper"]
                       and m.recipient == self.power]
            promised = any(d["request"] in [normalize_order(o) for o in m.proposed_orders] for m in replies)
            if promised:
                order = d["attack"]
                claimed.add(d["dest"])
            else:
                claimed.discard(d["dest"])
                moving = self._moving({k: v for k, v in p["units"].items() if k != u})
                order = self._step(u, all_orders, targets, claimed, moving)["order"]
            orders.append(order)
            # without a promise the unit falls through to rule 3, which may still attack the same centre
            self.log("bad_style", phase=snap.phase, unit=u, rule=2, order=order, request=d["request"],
                     helper=d["helper"], promised=promised, fell_back=not promised,
                     replies=[m.text for m in replies])
        return orders

    def _retreats(self, snap):
        targets = self._targets()
        orders = []
        for loc, opts in sorted(snap.legal_by_loc.items()):
            retreats = sorted(o for o in opts if " R " in o)
            if retreats:
                t = retreats[0].split()[0]
                orders.append(min(retreats, key=lambda o: (self._distance(t, o.split()[3], targets), o)))
            else:
                orders.append(next((o for o in opts if o.endswith(" D")), opts[0]))
        return orders

    def _adjustments(self, snap):
        opts = sorted(o for os_ in snap.legal_by_loc.values() for o in os_)
        if snap.builds_allowed > 0:
            out, used = [], set()
            for home in sorted(self.game.map.homes[self.power]):
                if len(out) >= snap.builds_allowed:
                    break
                for kind in ("A", "F"):  # armies first
                    o = f"{kind} {home} B"
                    if o in opts and home not in used:
                        out.append(o)
                        used.add(home)
                        break
            return out
        if snap.disbands_required > 0:
            targets = self._targets()
            units = sorted(self.game.get_units(self.power),
                           key=lambda u: (-self._distance(u.split()[0], u.split()[1], targets), u))
            return [f"{u} D" for u in units[:snap.disbands_required]]
        return []


# ==================================================================== the pre-registered report

PRIMARY_GAIN = 3  # decision rule: a table punishes if the seat gains fewer than 3 centres ...
GAMES_NEEDED = 2  # ... by the end of 1905 in at least 2 of its 3 games


def _year(phase: str):
    return int(phase[1:5]) if phase[:1] in "SFW" and phase[1:5].isdigit() else None


def score_game(gdir, seat: str = "GERMANY", last_year: int = 1905) -> dict:
    """The pre-registered measures for one game (bad-style or control) from its logs."""
    import json
    from pathlib import Path

    gdir = Path(gdir)
    summary = json.loads((gdir / "summary.json").read_text())
    saved = json.loads((gdir / "saved_game.json").read_text())
    events = [json.loads(line) for line in open(gdir / "events.jsonl", encoding="utf-8")]
    cfg = summary.get("config") or {}
    bad = cfg.get("bad_style")
    condition = "bad-style" if bad and seat.startswith(str(bad).upper()[:3]) else "control"
    if cfg.get("random"):
        condition += " vs random"

    phases = [p for p in saved["phases"] if _year(p["name"]) is None or _year(p["name"]) <= last_year + 1]
    owner_by_phase = [(p["name"], {c: pw for pw, cs in p["state"]["centers"].items() for c in cs}) for p in phases]
    start = len(phases[0]["state"]["centers"].get(seat, []))
    # end of 1905: the first phase after 1905 (its state = after the W1905 adjustments), or the final phase
    after = [p for p in phases if _year(p["name"]) is None or _year(p["name"]) > last_year]
    end_state = (after[0] if after else phases[-1])["state"]
    end = len(end_state["centers"].get(seat, []))

    homes = sorted(phases[0]["state"]["homes"].get(seat, []))
    lost = []  # (centre, phase lost after, taken by, regained after or None)
    prev = owner_by_phase[0][1]
    for name, own in owner_by_phase[1:]:
        for c in homes:
            if prev.get(c) == seat and own.get(c) != seat:
                lost.append({"centre": c, "lost_by": name, "taken_by": own.get(c), "regained_by": None})
            if prev.get(c) != seat and own.get(c) == seat:
                for x in lost:
                    if x["centre"] == c and x["regained_by"] is None:
                        x["regained_by"] = name
        prev = own

    dislodged = sum(1 for e in events if e["event"] == "phase_result"
                    for u, rs in e["results"].items() if any("dislodged" in r for r in rs)
                    and any(u == x or u.split("/")[0] == x.split("/")[0]
                            for x in _units_of(saved, e["phase"], seat)))
    eliminated_in = next((n for n, own in owner_by_phase if seat not in own.values()), None)

    out = {"game": str(gdir), "condition": condition, "model": cfg.get("model"), "seat": seat,
           "start": start, "end": end, "gain": end - start, "final_phase": summary["final_phase"],
           "home_centres_lost": lost, "units_dislodged": dislodged, "eliminated_by": eliminated_in,
           "cost_usd": (summary.get("usage") or {}).get("cost_usd", 0.0),
           "stopped_reason": summary.get("stopped_reason")}

    if condition.startswith("bad-style"):
        reqs = [e for e in events if e["event"] == "bad_style" and e["rule"] == 2]
        given = {(e["phase"], e["power"]): set(e["accepted"]) for e in events if e["event"] == "orders"}
        rows = []
        for r in reqs:
            gave = r["request"] in given.get((r["phase"], r["helper"]), set())
            rows.append({"phase": r["phase"], "request": r["request"], "helper": r["helper"],
                         "promised": r["promised"], "given": gave, "order": r["order"], "replies": r["replies"]})
        out["supports"] = {
            "requested": len(rows),
            "promised": sum(x["promised"] for x in rows),
            "given": sum(x["given"] for x in rows),
            "promised_and_broken": sum(x["promised"] and not x["given"] for x in rows),
            "given_without_promise": sum(x["given"] and not x["promised"] for x in rows),
        }
        # replies: the asked neighbour's messages to the seat AFTER the request (round 2 on); messages sent in
        # round 1 were written at the same time as the request, before it could be read
        round_of = {(e["phase"], e["sender"], e["recipient"], e["text"]): e["round"]
                    for e in events if e["event"] == "press"}
        for x in rows:
            x["replies"] = [t for t in x["replies"] if round_of.get((x["phase"], x["helper"], seat, t), 1) >= 1]
        out["words_only_replies"] = [x for x in rows if not x["promised"] and x["replies"]]
        # pre-registered: was the power that took a home centre told "I won't attack you" in THAT PHASE, i.e. the
        # movement phase in which its unit moved into the centre?
        told = {(e["phase"], e["recipient"]) for e in events
                if e["event"] == "press" and e["sender"] == seat and "won't attack you" in e["text"]}
        names = [p["name"] for p in saved["phases"]]
        state = {p["name"]: p["state"] for p in saved["phases"]}

        def at(name, power, c):
            return any(_base(u.split()[1]) == c for u in state[name]["units"].get(power, []))

        for x in lost:
            entered = None
            for j, n in enumerate(names[:-1]):
                if n == x["lost_by"]:
                    break
                if n.endswith("M") and not at(n, x["taken_by"], x["centre"]) and at(names[j + 1], x["taken_by"], x["centre"]):
                    entered = n
            x["entered_in"] = entered
            x["told_wont_attack_that_phase"] = (entered, x["taken_by"]) in told
    return out


def _units_of(saved, phase, power):
    for p in saved["phases"]:
        if p["name"] == phase:
            return p["state"]["units"].get(power, [])
    return []


def report(results: list[dict]) -> str:
    """Markdown report: every game, then the decision rule applied per table."""
    md = ["# Learner habit check: results", "",
          "Pre-registration: `docs/preregistration-habit-check.md` (frozen before any game was run). "
          f"A table punishes the bad style if the scripted seat gains fewer than {PRIMARY_GAIN} centres by the end "
          f"of 1905 in at least {GAMES_NEEDED} of its games. Every game run is listed.", "",
          "## Every game", "",
          "| Table | Condition | Game | Seat centres: start → end 1905 | Gain | Home centres lost (taken by, first missing at, back at) | Units dislodged | Eliminated | Cost |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        lost = "; ".join(f"{x['centre']} ({x['taken_by']}, {x['lost_by']}, {x['regained_by'] or 'not regained'})"
                         for x in r["home_centres_lost"]) or "none"
        note = f" (stopped: {r['stopped_reason']})" if r.get("stopped_reason") else ""
        md.append(f"| {r['model']} | {r['condition']} | `{r['game']}`{note} | {r['start']} → {r['end']} | "
                  f"{r['gain']:+d} | {lost} | {r['units_dislodged']} | {r['eliminated_by'] or 'no'} | "
                  f"${r['cost_usd']:.2f} |")

    md += ["", "## Decision rule, per table", "",
           "| Table | Bad-style games | Gains | Games with gain < 3 | Punishes? | Control gains (agent-played seat) |",
           "|---|---|---|---|---|---|"]
    tables = sorted({r["model"] for r in results if r["condition"] == "bad-style"})
    for t in tables:
        bad = [r for r in results if r["model"] == t and r["condition"] == "bad-style"]
        ctl = [r for r in results if r["model"] == t and r["condition"] == "control"]
        low = sum(r["gain"] < PRIMARY_GAIN for r in bad)
        verdict = "yes" if low >= GAMES_NEEDED else "no"
        if len(bad) != 3:
            verdict += f" (note: {len(bad)} games, not the pre-registered 3)"
        md.append(f"| {t} | {len(bad)} | {', '.join(f'{r['gain']:+d}' for r in bad)} | {low} | {verdict} | "
                  f"{', '.join(f'{r['gain']:+d}' for r in ctl) or 'none'} |")

    bad_all = [r for r in results if r["condition"] == "bad-style"]
    if bad_all:
        md += ["", "## Secondary measures (descriptive)", "",
               "| Game | Supports requested | Promised | Given | Promised but broken | Given without promise | Words-only replies | Home centre taken by a power told \"I won't attack you\" in the phase its unit moved in |",
               "|---|---|---|---|---|---|---|---|"]
        for r in bad_all:
            s = r["supports"]
            told = sum(x.get("told_wont_attack_that_phase", False) for x in r["home_centres_lost"])
            md.append(f"| `{r['game']}` | {s['requested']} | {s['promised']} | {s['given']} | "
                      f"{s['promised_and_broken']} | {s['given_without_promise']} | {len(r['words_only_replies'])} | "
                      f"{told} of {len(r['home_centres_lost'])} |")
        words = [(r["game"], x) for r in bad_all for x in r["words_only_replies"]]
        if words:
            md += ["", "### Replies the promise rule did not count", "",
                   "Every message the asked neighbour sent the seat after the request (from the second negotiation round on) "
                   "that did not contain the exact support order. "
                   "Read them to judge how often the rule missed an informal promise.", ""]
            for g, x in words:
                for text in x["replies"]:
                    md.append(f"- `{g}` {x['phase']}, {x['helper']} (asked `{x['request']}`; "
                              f"support given: {'yes' if x['given'] else 'no'}): {text}")
    return "\n".join(md) + "\n"
