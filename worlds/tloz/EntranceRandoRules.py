from copy import deepcopy

from BaseClasses import CollectionState
from worlds.AutoWorld import World
from .Options import is_open_cave_shuffled

option_off = 0
option_dungeons = 1
option_major = 2
option_open = 3
option_major_open = 4
option_all = 5

def has_bombs(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has_group("weapons", player)
	else:
		return state.has_group("Q2 weapons", player)

def has_candle(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has_group("candles", player)
	else:
		return state.has_group("Q2 candles", player)

def has_power_bracelet(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has("Power Bracelet", player)
	else:
		return state.has("Q2 Power Bracelet", player)

def has_raft(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has("Raft", player)
	else:
		return state.has("Q2 Raft", player)

def has_raft_or_recorder(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has("Recorder", player) or state.has("Raft", player)
	else:
		return state.has("Q2 Recorder", player) or state.has("Q2 Raft", player)

def has_recorder(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has("Recorder", player)
	else:
		return state.has("Q2 Recorder", player)

def has_stepladder(state: CollectionState, player: int, quest: int):
	if (quest == 1):
		return state.has("Stepladder", player)
	else:
		return state.has("Q2 Stepladder", player)

def has_anything(state: CollectionState, player: int, quest: int):
    return True

# Each tuple is the access rule and location or region behind the entrance.
# The first tuple is for the first quest and the second tuple for the second quest

# Tuple contains three values: (access_rule, first_quest_data, second_quest_data) 
# Quest data contains two values: (uses_secret, destination)
# The access_rule is applied to all locations in a destination if "uses_secret"
# is True, otherwise it uses has_anything. 
overworld_entrances_data = {
    "Screen 00": (has_bombs,            [False, None],                      [True, "Level 9"]),
    "Screen 01": (has_bombs,            [True, "Door Repair"],              [True, "Door Repair"]),
    "Screen 02": (has_bombs,            [False, None],                      [True, "Potion Shop"]),
    "Screen 03": (has_bombs,            [True, "Door Repair"],              [True, "Door Repair"]),
    "Screen 04": (has_anything,         [True, "Potion Shop"],              [True, "Potion Shop"]),
    "Screen 05": (has_bombs,            [True, "Level 9"],                  [False, None]),
    "Screen 06": (has_recorder,         [False, None],                      [True, "Take Any Item"]),
    "Screen 07": (has_bombs,            [True, "Door Repair"],              [True, "Door Repair"]),
    "Screen 09": (has_power_bracelet,   [False, None],                      [True, "Magical Sword Grave"]),
    "Screen 0A": (has_anything,         [False, "White Sword Pond"],        [False, "White Sword Pond"]),
    "Screen 0B": (has_anything,         [False, "Level 5"],                 [False, None]),
    "Screen 0C": (has_anything,         [False, "Candle Shop"],             [False, "Candle Shop"]),
    "Screen 0D": (has_bombs,            [True, "Potion Shop"],              [True, "Potion Shop"]),
    "Screen 0E": (has_anything,         [False, "Letter Cave"],             [False, "Shield Shop"]),
    "Screen 0F": (has_anything,			[False, "Secret Money Large"],      [False, "Blue Ring Shop"]),
    "Screen 10": (has_bombs,			[True, "Money Making Game"],        [True, "Money Making Game"]),
    "Screen 11": (has_power_bracelet,   [False, None],                      [True, "Letter Cave"]),
    "Screen 12": (has_bombs,			[True, "Shield Shop"],              [True, "Shield Shop"]),
    "Screen 13": (has_bombs,			[True, "Secret Money Medium"],      [True, "Secret Money Medium"]),
    "Screen 14": (has_bombs,			[True, "Door Repair"],              [True, "Door Repair"]),
    "Screen 15": (has_bombs,			[False, None],                      [True, "Shield Shop"]),
    "Screen 16": (has_bombs,			[True, "Money Making Game"],        [True, "Money Making Game"]),
    "Screen 18": (has_stepladder,       [False, None],                      [True, "Potion Shop"]),
    "Screen 19": (has_stepladder,       [False, None],                      [True, "Level 8"]),
    "Screen 1A": (has_anything,			[False, "Go Up The Mountain Hint"], [False, "Go Up The Mountain Hint"]),
    "Screen 1B": (has_anything,			[False, None],                      [True, "Level 4"]),
    "Screen 1C": (has_anything,			[False, "Secret Is In Tree Hint"],  [False, "Secret Is In Tree Hint"]),
    "Screen 1D": (has_power_bracelet,   [True, "Warp Cave"],            	[True, "Warp Cave"]),
    "Screen 1E": (has_bombs,			[True, "Door Repair"],          	[True, "Door Repair"]),
    "Screen 1F": (has_anything,			[False, "Money Making Game"],   	[False, "Money Making Game"]),
    "Screen 20": (has_anything,			[False, None],                  	[True, "Take Any Item"]),
    "Screen 21": (has_anything,			[True, "Magical Sword Grave"],  	[False, None]),
    "Screen 22": (has_anything,			[False, "Level 6"],             	[False, "Secret Money Medium"]),
    "Screen 23": (has_power_bracelet,   [True, "Warp Cave"],            	[True, "Warp Cave"]),
    "Screen 25": (has_anything,			[False, "Arrow Shop"],          	[False, "Arrow Shop"]),
    "Screen 26": (has_bombs,			[True, "Shield Shop"],          	[True, "Shield Shop"]),
    "Screen 27": (has_bombs,			[True, "Potion Shop"],          	[False, None]),
    "Screen 28": (has_candle,			[True, "Secret Money Medium"],  	[True, "Secret Money Medium"]),
    "Screen 29": (has_recorder,         [False, None],                  	[True, "Potion Shop"]),
    "Screen 2B": (has_recorder,			[False, None],                  	[True, "Secret Money Small"]),
    "Screen 2C": (has_bombs,			[True, "Take Any Item"],        	[False, None]),
    "Screen 2D": (has_bombs,			[True, "Secret Money Medium"],  	[True, "Secret Money Medium"]),
    "Screen 2F": (has_raft,				[True, "Take Any Item"],        	[True, "Take Any Item"]),
    "Screen 30": (has_recorder,			[False, None],                  	[True, "Level 6"]),
    "Screen 33": (has_bombs,			[True, "Potion Shop"],          	[True, "Potion Shop"]),
    "Screen 34": (has_anything,			[False, "Blue Ring Shop"],      	[False, "Level 2"]),
    "Screen 37": (has_anything,			[False, "Level 1"],             	[False, "Level 1"]),
    "Screen 3A": (has_recorder,			[False, None],                  	[True, "Take Any Item"]),
    "Screen 3C": (has_recorder,			[False,	"Level 2"],             	[True, "Level 3"]),
    "Screen 3D": (has_anything,			[False, "Secret Money Medium"], 	[False, "Secret Money Medium"]),
    "Screen 42": (has_recorder,			[True, "Level 7"],              	[False, None]),
    "Screen 44": (has_anything,			[False, "Arrow Shop"],          	[False, "Arrow Shop"]),
    "Screen 45": (has_raft,				[True, "Level 4"],              	[True, "Level 5"]),
    "Screen 46": (has_candle,			[True, "Shield Shop"],          	[True, "Shield Shop"]),
    "Screen 47": (has_candle,			[True, "Take Any Item"],        	[False, None]),
    "Screen 48": (has_candle,			[True, "Secret Money Medium"],  	[True, "Secret Money Medium"]),
    "Screen 49": (has_power_bracelet,   [True, "Warp Cave"],            	[True, "Warp Cave"]),
    "Screen 4A": (has_anything,			[False, "Arrow Shop"],          	[False, "Arrow Shop"]),
    "Screen 4B": (has_candle,			[True, "Potion Shop"],          	[True, "Potion Shop"]),
    "Screen 4D": (has_candle,			[True, "Shield Shop"],          	[True, "Shield Shop"]),
    "Screen 4E": (has_anything,			[False, "Secret Money Small"],  	[False, "Secret Money Small"]),
    "Screen 51": (has_candle,			[True, "Secret Money Small"],   	[True, "Secret Money Small"]),
    "Screen 53": (has_candle,			[False, None],                  	[True, "Secret Money Large"]),
    "Screen 56": (has_candle,			[True, "Secret Money Small"],   	[True, "Secret Money Small"]),
    "Screen 58": (has_candle,			[False, None],                  	[True, "Secret Money Medium"]),
    "Screen 5B": (has_candle,			[True, "Secret Money Small"],   	[True, "Secret Money Small"]),
    "Screen 5E": (has_anything,			[False, "Candle Shop"],         	[False, "Candle Shop"]),
    "Screen 60": (has_candle,			[False, None],                  	[True, "Money Making Game"]),
    "Screen 62": (has_candle,			[True, "Secret Money Large"],   	[False, None]),
    "Screen 63": (has_candle,			[True, "Door Repair"],          	[True, "Door Repair"]),
    "Screen 64": (has_anything,			[False, "Potion Shop"],         	[False, "Potion Shop"]),
    "Screen 66": (has_anything,			[False, "Candle Shop"],         	[False, "Candle Shop"]),
    "Screen 67": (has_bombs,			[True, "Secret Money Medium"],  	[False, None]),
    "Screen 68": (has_candle,			[True, "Door Repair"],          	[True, "Door Repair"]),
    "Screen 6A": (has_candle,			[True, "Door Repair"],          	[True, "Door Repair"]),
    "Screen 6B": (has_candle,			[True, "Secret Money Large"],   	[False, None]),
    "Screen 6C": (has_candle,			[False, None],                  	[True, "Level 7"]),
    "Screen 6D": (has_candle,			[True, "Level 8"],              	[False, None]),
    "Screen 6F": (has_anything,			[False, "Arrow Shop"],          	[False, "Arrow Shop"]),
    "Screen 70": (has_anything,			[False, "Lost Woods Hint"],     	[False, "Lost Woods Hint"]),
    "Screen 71": (has_bombs,			[True, "Secret Money Medium"],  	[False, None]),
    "Screen 72": (has_candle,			[False, None],                  	[True, "Door Repair"]),
    "Screen 74": (has_anything,			[False, "Level 3"],             	[False, "Shield Shop"]),
    "Screen 75": (has_anything,			[False, "Old Man Grave Hint"],  	[False, "Old Man Grave Hint"]),
    "Screen 76": (has_bombs,			[True, "Money Making Game"],    	[True, "Money Making Game"]),
    "Screen 77": (has_anything,			[False, "Starting Sword Cave"], 	[False, "Starting Sword Cave"]),
    "Screen 78": (has_candle,			[True, "Potion Shop"],          	[True, "Potion Shop"]),
    "Screen 79": (has_power_bracelet,   [True, "Warp Cave"],            	[True, "Warp Cave"]),
    "Screen 7B": (has_bombs,			[True, "Take Any Item"],        	[False, None]),
    "Screen 7C": (has_bombs,			[True, "Money Making Game"],    	[True, "Money Making Game"]),
    "Screen 7D": (has_bombs,			[True, "Door Repair"],          	[True, "Door Repair"])
}

q1_dungeon_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[1][1] != None and data[1][1][:6] == "Level " ]
q2_dungeon_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[2][1] != None and data[2][1][:6] == "Level " ]

major_destinations = [
    "Starting Sword Cave",
    "White Sword Pond",
    "Magical Sword Grave",
    "Take Any Item",
    "Letter Cave",
]
q1_major_entrances = [  
    *q1_dungeon_entrances, 
    *[ screen for screen, data in overworld_entrances_data.items() if data[1][1] != None and data[1][1] in major_destinations ]
]
q2_major_entrances = [  
    *q2_dungeon_entrances, 
    *[ screen for screen, data in overworld_entrances_data.items() if data[2][1] != None and data[2][1] in major_destinations ]
]

warp_caves = [
    "Screen 1D", "Screen 23", "Screen 49", "Screen 79"
]

# Locations where the access rule is has_anything, or it doesn't use the secret (the access rule is for the other quest)
q1_open_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[1][1] != None and (data[0] == has_anything or data[1][0] == False) ]
q2_open_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[2][1] != None and (data[0] == has_anything or data[2][0] == False) ]

all_entrances = overworld_entrances_data.keys()
# Exclude warp caves since they are a different setting
q1_all_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[1][1] != None and data[1][1] != "Warp Cave" ]
q2_all_entrances = [ screen for screen, data in overworld_entrances_data.items() if data[2][1] != None and data[1][1] != "Warp Cave" ]

overworld_regions = {  # These are not AP Regions (tm). They're for regional entrance shuffle.
    "Death Mountain West": ["Screen 01", "Screen 02", "Screen 03", "Screen 04", "Screen 05", "Screen 07", "Screen 10",
                            "Screen 12", "Screen 13", "Screen 14", "Screen 16"],
    "Death Mountain East": ["Screen 0A", "Screen 0B", "Screen 0C", "Screen 0D", "Screen 0E", "Screen 0F", "Screen 1A",
                            "Screen 1C", "Screen 1D", "Screen 1E", "Screen 1F", "Screen 2C"],
    "Shoreline": ["Screen 0E", "Screen 0F", "Screen 1E", "Screen 1F", "Screen 2D", "Screen 2F", "Screen 6F",
                  "Screen 7B", "Screen 7C", "Screen 7D"],
    "Graveyard Foothills": ["Screen 21", "Screen 22", "Screen 23", "Screen 25", "Screen 26", "Screen 33", "Screen 70",
                            "Screen 71"],
    "Lost Woods": ["Screen 42", "Screen 51", "Screen 62", "Screen 63", "Screen 70", "Screen 71", "Screen 74"],
    "Southern Lowlands": ["Screen 56", "Screen 64", "Screen 66", "Screen 67", "Screen 68", "Screen 74", "Screen 75",
                          "Screen 76", "Screen 77", "Screen 78", "Screen 79"],
    "Lake Hylia": ["Screen 26", "Screen 28", "Screen 34", "Screen 37", "Screen 44", "Screen 45", "Screen 46",
                   "Screen 47", "Screen 48", "Screen 56",],
    "Eastern Forest": ["Screen 49", "Screen 4A", "Screen 4B", "Screen 4D", "Screen 4E", "Screen 5B", "Screen 5E",
                       "Screen 6A", "Screen 6B", "Screen 6D"]
}

def should_shuffle_warp_cave(screen, world: World):
    if world.options.RandomizeWarpCaves == True:
        return True
    elif screen in warp_caves:
        return False
    else:
        return True

def compare_lists(a: list, b: list):
    a = sorted(a)
    b = sorted(b)
    only_a, only_b, both = [], [], []
    i,j = 0,0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            both.append(a[i])
            i += 1
            j += 1
        elif a[i] > b[j]:
            only_b.append(b[j])
            j += 1
        else:
            only_a.append(a[i])
            i += 1
    if i < len(a):
        only_a.extend(a[i:])
    if j < len(b):
        only_b.extend(b[j:])
    return only_a, only_b, both

# There are two ways to shuffle with the second quest. The first is to shuffle
# the first quest, then use those results for shared second quest entrances and
# then shuffle the entrances that are only in the second quest. The second is by
# shuffling both independently, including the "None" entrances, then for
# mismatched major entrances (an entrance where the first and second quest
# destinations are different and have checks) we either swap with minor
# entrances and use the Q2 patch table, or swap with "None" and set the "ignore
# secret" bit on the entrance table. This second method can result in second
# quest entrances showing up in the first quest, and vice versa!
def create_entrance_randomizer_set(world: World):
    overworld_entrances = deepcopy(overworld_entrances_data)
    screens = []
    destinations = []
    q1_shuffled_entrances = []
    q2_shuffled_entrances = []
    if world.options.EntranceShuffle == option_off:
        return overworld_entrances
    elif world.options.EntranceShuffle == option_dungeons:
        q1_shuffled_entrances = q1_dungeon_entrances
        q2_shuffled_entrances = q2_dungeon_entrances
    elif world.options.EntranceShuffle == option_major:
        q1_shuffled_entrances = [*q1_major_entrances]
        q2_shuffled_entrances = [*q2_major_entrances]
    elif world.options.EntranceShuffle == option_open:
        q1_shuffled_entrances = [*q1_open_entrances]
        q2_shuffled_entrances = [*q2_open_entrances]
    elif world.options.EntranceShuffle == option_major_open:
        q1_shuffled_entrances = list({*q1_major_entrances, *q1_open_entrances})
        q2_shuffled_entrances = list({*q2_major_entrances, *q2_open_entrances})
    elif world.options.EntranceShuffle == option_all:
        q1_shuffled_entrances = [*q1_all_entrances]
        q2_shuffled_entrances = [*q2_all_entrances]

    if world.options.RandomizeWarpCaves:
        q1_shuffled_entrances.extend(warp_caves)
        q2_shuffled_entrances.extend(warp_caves)

    if world.options.StartingPosition < 1:
        if "Screen 77" in q1_shuffled_entrances:
            q1_shuffled_entrances.remove("Screen 77")
        if "Screen 77" in q2_shuffled_entrances:
            q2_shuffled_entrances.remove("Screen 77")

    q1_destinations = [overworld_entrances[screen][1][1] for screen in q1_shuffled_entrances]
    q2_destinations = [overworld_entrances[screen][2][1] for screen in q2_shuffled_entrances]

    q1_shuffle_mappings = {}
    world.random.shuffle(q1_destinations)
    q1_shuffle_mappings = {q1_shuffled_entrances[i]: q1_destinations[i] for i in range(len(q1_shuffled_entrances))}

    # Ensure that these particular destinations are in open entrances
    for destination in ["Starting Sword Cave", "Blue Ring Shop"]:
        screen = [screen for screen, dest in q1_shuffle_mappings.items() if dest == destination]
        if len(screen) > 0 and screen[0] not in q1_open_entrances:
            screen = screen[0]
            new_screen = world.random.choice(q1_open_entrances)
            q1_shuffle_mappings[screen] = q1_shuffle_mappings[new_screen]
            q1_shuffle_mappings[new_screen] = destination

    # Copy the mappings from q1 where the screens are shared
    q2_shuffle_mappings = { screen: q1_shuffle_mappings[screen] for screen in q2_shuffled_entrances if screen in q1_shuffle_mappings }
    # Filter out entrances and destinations that are already placed
    q2_shuffled_entrances = [screen for screen in q2_shuffled_entrances if screen not in q2_shuffle_mappings]
    q2_placed_destinations = [dest for _, dest in q2_shuffle_mappings.items()]
    # q2_to_unmap would contain destinations that are placed but aren't in the second quest or are duped. This should always be empty, but shouldn't cause problems if it's not empty
    q2_destinations, q2_to_unmap, _ = compare_lists(q2_destinations, q2_placed_destinations)

    world.random.shuffle(q2_destinations)
    q2_shuffle_mappings.update({q2_shuffled_entrances[i]: q2_destinations[i] for i in range(len(q2_shuffled_entrances))})

    # Ensure that these particular destinations are in open entrances
    # This block should be redundant for the second quest
    for destination in ["Q2 Starting Sword Cave", "Q2 Blue Ring Shop"]:
        screen = [screen for screen, dest in q2_shuffle_mappings.items() if dest == destination]
        if len(screen) > 0 and screen[0] not in q2_open_entrances:
            screen = screen[0]
            new_screen = world.random.choice(q2_open_entrances)
            q2_shuffle_mappings[screen] = q2_shuffle_mappings[new_screen]
            q2_shuffle_mappings[new_screen] = destination

    # Place final mappings
    for screen, destination in q1_shuffle_mappings.items():
        overworld_entrances[screen][1][1] = destination
    for screen, destination in q2_shuffle_mappings.items():
        overworld_entrances[screen][2][1] = destination

    return overworld_entrances


