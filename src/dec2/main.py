import sys
from dataclasses import dataclass

@dataclass
class Range:
    min: int
    max: int



class RangeProcessor:
    def __init__(self, range: Range):
        self._range = range

    def _check_id(self, id: int) -> bool:
        id_str = str(id)
        if len(id_str)%2 == 1:
            return True
        l = int(len(id_str)/2)
        return ''.join(id_str[:l]) != ''.join(id_str[l:])

def _read_input_file(file_path: str) -> list[Range]:
    with open(file_path, "r") as f:
        input_data = f.readline()
    ranges_str=input_data.split(',')
    ranges: list[Range] = []
    for r in ranges_str:
        rng = r.split('-')
        assert len(rng) == 2
        ranges.append(
            Range(
                min=int(rng[0]),
                max=int(rng[1])
            )
        )
    return ranges

def main():
    input_file = sys.argv[1]
    ranges = _read_input_file(input_file)
    pass

if __name__ == "__main__":
    main()
