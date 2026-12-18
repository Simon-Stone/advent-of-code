def log(s, verbose=False, end="\n"):
    if verbose:
        print(s, end=end)


def apply_effects(state, turn: str, verbose: bool = False, hard=False):
    state = dict(state)

    log(f"-- {turn.title()} -- ", verbose)

    log(
        f"- Player has {state["player_hp"]} hit points, {state["armor"]} armor, {state["mp"]} mana",
        verbose,
    )
    log(f"- Boss has {state["boss_hp"]} hit points", verbose)

    if hard and turn == "player":
        state["player_hp"] -= 1
        log(
            f"Player loses 1 hit point. Now at: {state["player_hp"]}.",
            verbose,
        )
        if state["player_hp"] <= 0:
            return frozendict(state)

    ongoing_effects = state["ongoing_effects"]
    updated_ongoing_effects = set()
    for ongoing_effect in ongoing_effects:
        match ongoing_effect:
            case ("Shield", remaining_rounds):
                remaining_rounds -= 1
                if remaining_rounds > 0:
                    updated_ongoing_effects.add(("Shield", remaining_rounds))
                    log(f"Shield's timer is now {remaining_rounds}", verbose)
                else:
                    state["armor"] = 0
                    log("Shield wears off, decreasing armor by 7.", verbose)
            case ("Poison", remaining_rounds):
                if remaining_rounds > 0:
                    state["boss_hp"] -= 3
                    updated_ongoing_effects.add(("Poison", remaining_rounds - 1))
                    log(
                        f"Poison deals 3 damage; its timer is now {remaining_rounds - 1}",
                        verbose,
                    )
                    if state["boss_hp"] <= 0:
                        return frozendict(state)
            case ("Recharge", remaining_rounds):
                if remaining_rounds > 0:
                    state["mp"] += 101
                    log(
                        f"Recharge provides 101 mana; its timer is now {remaining_rounds - 1}",
                        verbose,
                    )
                    updated_ongoing_effects.add(("Recharge", remaining_rounds - 1))

    state["ongoing_effects"] = updated_ongoing_effects

    if turn == "player":
        log(
            f"Player casts {state["next_spell"]}",
            verbose,
            end="",
        )
        match state["next_spell"]:
            case "Magic Missile":
                cost = 53
                if state["mp"] < cost:
                    raise ValueError("Out of mana!")
                state["mp"] -= cost
                state["mana_spend"] += cost
                state["boss_hp"] -= 4
                log(", dealing 4 damage.", verbose)
            case "Drain":
                cost = 73
                if state["mp"] < cost:
                    raise ValueError("Out of mana!")
                state["mp"] -= cost
                state["mana_spend"] += cost
                state["boss_hp"] -= 2
                state["player_hp"] += 2
                log(", dealing 2 damage, and healing 2 hit points.", verbose)
            case "Shield":
                cost = 113
                if state["mp"] < cost:
                    raise ValueError("Out of mana!")
                state["mp"] -= cost
                state["mana_spend"] += cost
                state["armor"] = 7
                state["ongoing_effects"].add(("Shield", 6))
                log(", increasing armor by 7.", verbose)
            case "Poison":
                cost = 173
                if state["mp"] < cost:
                    raise ValueError("Out of mana!")
                state["mp"] -= cost
                state["mana_spend"] += cost
                state["ongoing_effects"].add(("Poison", 6))
                log(".", verbose)
            case "Recharge":
                cost = 229
                if state["mp"] < cost:
                    raise ValueError("Out of mana!")
                state["mp"] -= cost
                state["mana_spend"] += cost
                state["ongoing_effects"].add(("Recharge", 5))
                log(".", verbose)
        state["next_spell"] = None

    if state["boss_hp"] <= 0:
        return frozendict(state)

    if turn == "boss":
        state["player_hp"] -= state["damage"] - state["armor"]
        log(
            f"Boss attacks for {state["damage"]} - {state["armor"]}={state["damage"] - state["armor"]} damage!",
            verbose,
        )

    return frozendict(state)


def init_game(player_hp, player_mp, boss_hp, boss_damage):
    return frozendict(
        {
            "player_hp": player_hp,
            "mp": player_mp,
            "armor": 0,
            "boss_hp": boss_hp,
            "damage": boss_damage,
            "mana_spend": 0,
            "next_spell": None,
            "ongoing_effects": set(),
        }  # type: ignore
    )  # noqa: F821


def prune_stack(stack, winning_spend):
    return [state for state in stack if state["mana_spend"] < min(winning_spend)]


def part_01():
    initial_game_state = init_game(50, 500, 55, 8)

    spells = ["Magic Missile", "Drain", "Shield", "Poison", "Recharge"]
    stack = [initial_game_state | {"next_spell": spell} for spell in spells]
    winning_spends = set()
    while stack:
        state = stack.pop()
        try:
            state = apply_effects(state, turn="player")
        except ValueError:
            continue

        if state["boss_hp"] <= 0:
            winning_spends.add(state["mana_spend"])
            stack = prune_stack(stack, winning_spends)
            continue

        state = apply_effects(state, turn="boss")
        if state["boss_hp"] <= 0:
            winning_spends.add(state["mana_spend"])
            stack = prune_stack(stack, winning_spends)
            continue
        if state["player_hp"] <= 0:
            continue
        possible_spells = [
            spell
            for spell in spells
            if spell not in (x[0] for x in state["ongoing_effects"])
        ]
        stack.extend([state | {"next_spell": spell} for spell in possible_spells])

    return min(winning_spends)


def part_02():
    initial_game_state = init_game(50, 500, 55, 8)

    spells = ["Magic Missile", "Drain", "Shield", "Poison", "Recharge"]
    stack = [initial_game_state | {"next_spell": spell} for spell in spells]
    winning_spends = set()
    while stack:
        state = stack.pop()
        try:
            state = apply_effects(state, turn="player", hard=True)
        except ValueError:
            continue

        if state["player_hp"] <= 0:
            continue
        if state["boss_hp"] <= 0:
            winning_spends.add(state["mana_spend"])
            stack = prune_stack(stack, winning_spends)
            continue

        state = apply_effects(state, turn="boss", hard=True)
        if state["boss_hp"] <= 0:
            winning_spends.add(state["mana_spend"])
            stack = prune_stack(stack, winning_spends)
            continue
        if state["player_hp"] <= 0:
            continue

        blocked_spells = [x[0] for x in state["ongoing_effects"] if x[1] > 1]
        possible_spells = [spell for spell in spells if spell not in blocked_spells]
        stack.extend([state | {"next_spell": spell} for spell in possible_spells])

    return min(winning_spends)


# ********** Tests ***************


def test_apply_effects():
    initial_state = init_game(10, 250, 14, 8)
    state = initial_state | {"next_spell": "Recharge"}

    new_state = apply_effects(state, turn="player", verbose=True)

    new_state = apply_effects(new_state, turn="boss", verbose=True)

    new_state = apply_effects(
        new_state | {"next_spell": "Shield"}, turn="player", verbose=True
    )

    new_state = apply_effects(new_state, turn="boss", verbose=True)

    new_state = apply_effects(
        new_state | {"next_spell": "Drain"}, turn="player", verbose=True
    )

    new_state = apply_effects(new_state, turn="boss", verbose=True)

    new_state = apply_effects(
        new_state | {"next_spell": "Poison"}, turn="player", verbose=True
    )

    new_state = apply_effects(new_state, turn="boss", verbose=True)

    new_state = apply_effects(
        new_state | {"next_spell": "Magic Missile"},
        turn="player",
        verbose=True,
    )

    new_state = apply_effects(
        new_state,
        turn="boss",
        verbose=True,
    )


if __name__ == "__main__":
    print(part_01())
    print(part_02())
