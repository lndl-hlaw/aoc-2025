from dataclasses import dataclass
from enum import Enum
import sys
from typing import Optional

DEFAULT_PATH_IN = "src/dec1/input/in.txt"
INITIAL_DIAL_POSITION = 50
ALL_POSITIONS_CNT = 100

class Direction(Enum):
    LEFT = 0
    RIGHT = 1

@dataclass
class DialRotation:
    direction: Direction
    distance: int

def _get_dial_rotation(rotation_str: str) -> Optional[DialRotation]:
    try:
        assert len(rotation_str) >= 2
        direction = rotation_str[0]
        distance = rotation_str[1:]
        assert direction == 'L' or direction == 'R'
        return DialRotation(
            direction= Direction.LEFT if direction == 'L' else Direction.RIGHT,
            distance=int(distance)
        )
    except Exception:
        return None

def _read_rotations_from_file(file_path: str) -> Optional[list[DialRotation]]:
    rotations: list[DialRotation] = []
    with open(file_path, "r") as f:
        for rot_str in f.read().splitlines():
            rotation = _get_dial_rotation(rot_str)
            if rotation is None:
                return None
            rotations.append(rotation)
    return rotations

def _calculate_passcode(
    rotations: list[DialRotation],
    init_dial_positon: int = INITIAL_DIAL_POSITION, 
    all_positions_cnt: int = ALL_POSITIONS_CNT,
    count_any_click: bool = False
) -> int:
    code = 0
    position = init_dial_positon
    for rotation in rotations:
        dist_to_zero = 0
        if rotation.direction == Direction.LEFT:
            new_pos = (position - rotation.distance)%all_positions_cnt
            dist_to_zero = position
        else:
            new_pos = (position + rotation.distance)%all_positions_cnt
            dist_to_zero = all_positions_cnt - position
        
        clicks = 0
        if count_any_click:
            dist = rotation.distance
            if dist >= dist_to_zero and dist_to_zero > 0:
                clicks = 1 
                dist = dist - dist_to_zero
            clicks = clicks + dist//all_positions_cnt
        else:
            if new_pos == 0:
                clicks = 1
        code = code + clicks
        position = new_pos
    return code

def main() -> None:
    input_file, count_any_click = _parse_args()
    rotations = _read_rotations_from_file(input_file)
    if rotations is None:
        print(f"Corrupted input file {input_file}", file=sys.stderr)
        exit(1)

    pass_code = _calculate_passcode(rotations, INITIAL_DIAL_POSITION, ALL_POSITIONS_CNT, count_any_click)

    print(f"Passcode is {pass_code}")

def _parse_args() -> tuple[str, bool]:
    path = DEFAULT_PATH_IN
    count_any_click = False
    if len(sys.argv) >= 2:
        path = sys.argv[1]
    if len(sys.argv) >= 3:
        count_any_click = sys.argv[2] == "--any-click"
    return path, count_any_click

if __name__ == "__main__":
    main()
