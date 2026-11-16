from typing import TYPE_CHECKING

from worlds.generic.Rules import add_rule
from .Locations import food_locations, shop_locations, gleeok_locations, gohma_locations, stepladder_locations, digdogger_locations
from .ItemPool import dangerous_weapon_locations
from .Options import StartingPosition

if TYPE_CHECKING:
    from . import TLoZWorld

def set_rules(tloz_world: "TLoZWorld"):
    player = tloz_world.player
    options = tloz_world.options

    if options.SecondQuestShuffle:
        tloz_world.multiworld.completion_condition[player] = lambda state: state.has("Rescued Zelda again!", player)
    else:
        tloz_world.multiworld.completion_condition[player] = lambda state: state.has("Rescued Zelda!", player)
    ganon = tloz_world.multiworld.get_location("Ganon", player)
    ganon.place_locked_item(tloz_world.create_event("Triforce of Power"))
    add_rule(ganon, lambda state: state.has("Silver Arrow", player) and state.has("Bow", player))

    tloz_world.multiworld.get_location("Zelda", player).place_locked_item(tloz_world.create_event("Rescued Zelda!"))
    add_rule(tloz_world.multiworld.get_location("Zelda", player),
             lambda state: state.has("Triforce of Power", player))
    if options.SecondQuestShuffle:
        ganon = tloz_world.multiworld.get_location("Q2 Ganon", player)
        ganon.place_locked_item(tloz_world.create_event("Q2 Triforce of Power"))
        add_rule(ganon, lambda state: state.has("Q2 Silver Arrow", player) and state.has("Bow", player))

        tloz_world.multiworld.get_location("Q2 Zelda", player).place_locked_item(tloz_world.create_event("Rescued Zelda again!"))
        add_rule(tloz_world.multiworld.get_location("Q2 Zelda", player),
                lambda state: state.has("Q2 Triforce of Power", player))

    # Boss events for a nicer spoiler log play through
    for level in range(1, 9):
        boss = tloz_world.get_location(f"Level {level} Boss")
        boss_event = tloz_world.get_location(f"Level {level} Boss Status")
        status = tloz_world.create_event(f"Boss {level} Defeated")
        boss_event.place_locked_item(status)
        add_rule(boss_event, lambda state, b=boss: state.can_reach(b, "Location", player))
        if options.SecondQuestShuffle:
            boss = tloz_world.get_location(f"Q2 Level {level} Boss")
            boss_event = tloz_world.get_location(f"Q2 Level {level} Boss Status")
            status = tloz_world.create_event(f"Q2 Boss {level} Defeated")
            boss_event.place_locked_item(status)
            add_rule(boss_event, lambda state, b=boss: state.can_reach(b, "Location", player))

    # No dungeons without weapons except for the dangerous weapon locations if we're dangerous, no unsafe dungeons
    for quest in range(1,3):
        if quest == 2 and not options.SecondQuestShuffle:
            continue
        pre = "Q2 " if quest == 2 else ''

        for i, level in enumerate(tloz_world.levels[quest][1:10]):
            for location in level.locations:
                if options.StartingPosition < StartingPosition.option_dangerous \
                        or location.name not in dangerous_weapon_locations:
                    add_rule(tloz_world.get_location(location.name),
                            lambda state: state.has_group(pre + "weapons", player))
                #  This part of the loop sets up an expected amount of defense needed for each dungeon
                if tloz_world.options.DefenseLogic == 0: # Easy Defense Logic. One heart per dungeon plus three extra.
                    add_rule(tloz_world.get_location(location.name),
                            lambda state, hearts=i: state.has(pre + "Heart Container", player, hearts + 3))
                    if i >= 4: # Blue Ring guaranteed before level 5 on Easy.
                        add_rule(tloz_world.get_location(location.name), lambda state: state.has(pre + "Blue Ring", player))
                if tloz_world.options.DefenseLogic == 1: # Moderate Defense Logic. One effective heart per dungeon.
                    if i > 0:  # Don't need an extra heart for Level 1
                        add_rule(tloz_world.get_location(location.name),
                                lambda state, hearts=i: state.has(pre + "Heart Container", player, hearts) or
                                            (state.has(pre + "Blue Ring", player) and
                                                state.has(pre + "Heart Container", player, int(hearts / 2))) or
                                            (state.has(pre + "Red Ring", player) and
                                                state.has(pre + "Heart Container", player, int(hearts / 4))))
                if "Pols Voice" in location.name:  # This enemy needs specific weapons
                    add_rule(tloz_world.get_location(location.name),
                            lambda state: state.has_group(pre + "swords", player) or
                                        (state.has(pre + "Bow", player) and state.has_group(pre + "arrows", player)))
                if options.WeaponLogic == 0:
                    if 0 <= i < 3 or i == 6:
                        add_rule(tloz_world.get_location(location.name),
                                lambda state: state.has(pre + "Sword", player) or
                                            state.has(pre + "White Sword", player) or
                                            state.has(pre + "Magical Sword", player))
                    elif 3 <= i < 5:
                        add_rule(tloz_world.get_location(location.name),
                                lambda state: state.has(pre + "White Sword", player) or
                                            state.has(pre + "Magical Sword", player))
                    elif 5 <= i < 9:
                        add_rule(tloz_world.get_location(location.name),
                                lambda state: state.has(pre + "Magical Sword", player))

                elif tloz_world.options.WeaponLogic == 1:
                    if 0 <= i < 3:
                        add_rule(tloz_world.get_location(location.name),
                                lambda state: state.has_group(pre + "swords", player) or 
                                            state.has(pre + "Magical Rod", player))
                    elif 3 <= i < 9:
                        add_rule(tloz_world.get_location(location.name),
                                lambda state: state.has(pre + "White Sword", player)
                                            or state.has(pre + "Magical Sword", player)
                                            or state.has(pre + "Magical Rod", player))
            # Everything from 4 on up has dark rooms
            if (quest == 1 and 3 <= i) or (quest == 2 and 3 <= i):
                add_rule(tloz_world.get_location(location.name),
                        lambda state: state.has_group(pre + "candles", player)
                                    or (state.has(pre + "Magical Rod", player) and state.has(pre + "Book of Magic", player)))
            # Everything from 5 on up has gaps (7 on up in Q2)
            if (quest == 1 and 4 <= i) or (quest == 2 and 6 <= i):
                add_rule(tloz_world.get_location(location.name),
                        lambda state: state.has_group(pre + "Stepladder", player))

            if location in gohma_locations:
                add_rule(tloz_world.get_location(location),
                        lambda state: state.has(pre + "Bow", player) and state.has_group(pre + "arrows", player))
            if location in food_locations:
                add_rule(tloz_world.get_location(location),
                        lambda state: state.has(pre + "Food", player))
            if location in gleeok_locations:
                add_rule(tloz_world.get_location(location),
                        lambda state: state.has_group(pre + "swords", player) or state.has(pre + "Magical Rod", player))
            if location in digdogger_locations:
                add_rule(tloz_world.get_location(location),
                        lambda state: state.has(pre + "Recorder", player))
            if location in stepladder_locations:
                add_rule(tloz_world.get_location(location),
                        lambda state: state.has(pre + "Stepladder", player))

    # No requiring anything in a shop until we can farm for money
    for location in shop_locations:
        add_rule(tloz_world.get_location(location),
                 lambda state: state.has_group("weapons", player))
        if options.SecondQuestShuffle:
            add_rule(tloz_world.get_location("Q2 " + location),
                    lambda state: state.has_group("Q2 weapons", player))

    for location in tloz_world.levels[9].locations:
        add_rule(tloz_world.get_location(location.name),
                 lambda state: state.has("Triforce Fragment", player, 8) and
                               state.has_group("swords", player))

    # Yes we are looping this range again for Triforce locations. No I can't add it to the boss event loop
    for level in range(1, 9):
        add_rule(tloz_world.get_location(f"Level {level} Triforce"),
                 lambda state, l=level: state.has(f"Boss {l} Defeated", player))

    # Sword, raft, and ladder spots
    add_rule(tloz_world.get_location("White Sword Pond"),
             lambda state: state.has("Heart Container", player, 2))
    add_rule(tloz_world.get_location("Magical Sword Grave"),
             lambda state: state.has("Heart Container", player, 9))
    if options.SecondQuestShuffle:
        add_rule(tloz_world.get_location("Q2 White Sword Pond"),
                lambda state: state.has("Q2 Heart Container", player, 2))
        add_rule(tloz_world.get_location("Q2 Magical Sword Grave"),
                lambda state: state.has("Q2 Heart Container", player, 9))

    add_rule(tloz_world.get_location("Potion Shop Item Left"),
             lambda state: state.has("Letter", player))
    add_rule(tloz_world.get_location("Potion Shop Item Middle"),
             lambda state: state.has("Letter", player))
    add_rule(tloz_world.get_location("Potion Shop Item Right"),
             lambda state: state.has("Letter", player))

    tloz_world.multiworld.completion_condition[player] = lambda state: state.has("Rescued Zelda!", player)
