from pathlib import Path

WAYPOINTS = {w: i for i, w in enumerate(["r", "o", "y", "g", "b", "v"])}
N = len(WAYPOINTS)
movements = (Path(__file__).parent / "input.txt").read_text()


def distance(start: int, dest: int) -> int:
    return (dest - start) % N or N


def one(movements):
    cur_pos = WAYPOINTS["r"]
    traveled = 0
    for dest in movements:
        dest_pos = WAYPOINTS[dest]
        traveled += distance(cur_pos, dest_pos)
        cur_pos = dest_pos

    return traveled


print(one(movements))
