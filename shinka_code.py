from typing import Tuple, List, Dict
from itertools import product


def all_plane_groupings(prime):
    non_flat = non_flat_plane_groupings(prime)
    flat = final_line_translates(prime, final_direction(prime))
    non_flat.extend(flat)
    return non_flat


def expand_index(index: int, prime: int) -> Tuple[int, int, int]:
    z, yx = divmod(index, prime**2)
    y, x = divmod(yx, prime)
    return (x, y, z)


def non_flat_line_translates(
    line: List[int], prime: int
) -> List[List[List[int]]]:
    translates = [[[0] for _ in range(prime)] for _ in range(prime)]
    for x in range(prime):
        for y in range(prime):
            translates[y][x] = [
                shift_point(point, x + y * prime, prime) for point in line
            ]
    return translates


def vertical_lines(prime):
    return [[[y, b] for y in range(prime)] for b in range(prime)]


def reused_directions(prime):
    through_origin = non_flat_lines_through_origin(prime)
    return [planes[0] for planes in through_origin]


def special_directions(prime):
    return non_flat_lines_through_origin(prime)[0]


def reused_plane_groupings(prime):
    through_origin = reused_directions(prime)
    place_holder = []
    for direction in through_origin:
        place_holder.extend(non_vertial_planes(prime, direction))
    return place_holder


def x_lines(prime):
    x_function_lines = [
        [
            [[x, ((m * x) + b) % prime] for x in range(prime)]
            for b in range(prime)
        ]
        for m in range(prime)
    ]
    final_list = [[] for _ in range(prime**2)]
    for a in range(prime):
        for b in range(prime):
            final_list[a + prime * b] = x_function_lines[b][a]
    return final_list


def non_vertial_planes(prime, non_flat_direction):
    translates = non_flat_line_translates(non_flat_direction, prime)
    in_place = x_lines(prime)
    for a in range(prime**2):
        for b in range(prime):
            in_place[a][b] = translates[in_place[a][b][1]][in_place[a][b][0]]
    return in_place


def non_flat_plane_groupings(prime):
    reused = reused_plane_groupings(prime)

    through_origin = special_directions(prime)
    for direction in through_origin:
        translates = non_flat_line_translates(direction, prime)
        in_place = vertical_lines(prime)
        for a in range(prime):
            for b in range(prime):
                in_place[a][b] = translates[in_place[a][b][0]][
                    in_place[a][b][1]
                ]
        reused.extend(in_place)
    return reused


def non_flat_lines_through_origin(prime: int) -> List[List[List[int]]]:
    stereo_directions = [[[0] for _ in range(prime)] for _ in range(prime)]
    for x in range(prime):
        for y in range(prime):
            stereo_directions[y][x] = [
                ((t * x) % prime + ((t * y) % prime) * prime + t * prime**2)
                for t in range(prime)
            ]
    return stereo_directions


def all_non_flat_lines(prime: int) -> List[List[List[List[List[int]]]]]:
    origin_lines = non_flat_lines_through_origin(prime)
    spot_holder = [[[0] for _ in range(prime)] for _ in range(prime)]
    full_list = [[spot_holder for _ in range(prime)] for _ in range(prime)]
    for x, y in product(range(prime), repeat=2):
        full_list[y][x] = non_flat_line_translates(origin_lines[y][x], prime)
    return full_list


def single_list_non_flat_lines(
    prime: int,
) -> Tuple[List[List[int]], Dict[Tuple[int, ...], int]]:
    final_length: int = prime**4
    place_holder: List[List[int]] = [[] for _ in range(final_length)]
    translator: Dict[Tuple[int, ...], int] = {}
    structured = all_non_flat_lines(prime)
    for x, y, z, w in product(range(prime), repeat=4):
        spot: int = prime**3 * x + prime**2 * y + prime * z + w
        line: List[int] = structured[x][y][z][w]
        place_holder[spot] = structured[x][y][z][w]
        translator[tuple(line)] = spot
    return place_holder, translator


def final_direction(prime: int) -> list[int]:
    return list(range(prime))


def shift_point(point: int, shift: int, prime: int) -> int:
    point_coords = expand_index(point, prime)
    shift_coords = expand_index(shift, prime)
    shifted_point = 0
    for i, (point_coord, shift_coord) in enumerate(
        zip(point_coords, shift_coords)
    ):
        shifted_point += ((point_coord + shift_coord) % prime) * (prime**i)
    return shifted_point


def final_line_translates(
    prime: int, line: List[int]
) -> List[List[List[int]]]:
    translates = [[[0] for _ in range(prime)] for _ in range(prime)]
    for y in range(prime):
        for z in range(prime):
            translates[z][y] = [
                shift_point(point, y * prime + z * prime**2, prime)
                for point in line
            ]
    return translates


def intermediate_lines_through_origin(prime: int) -> List[List[int]]:
    stereo_directions = [[0] for _ in range(prime)]
    for x in range(prime):
        stereo_directions[x] = [
            (t * x) % prime + t * prime for t in range(prime)
        ]
    return stereo_directions


def intermediate_line_translates(
    prime: int, line: List[int]
) -> List[List[List[int]]]:
    translates = [[[0] for _ in range(prime)] for _ in range(prime)]
    for x in range(prime):
        for z in range(prime):
            translates[z][x] = [
                shift_point(point, x + z * prime**2, prime) for point in line
            ]
    return translates


def all_intermediate_lines(prime: int) -> List[List[List[List[int]]]]:
    intermediate_lines = intermediate_lines_through_origin(prime)
    full_list: List[List[List[List[int]]]] = [[] for _ in range(prime)]
    for x in range(prime):
        full_list[x] = intermediate_line_translates(
            prime, intermediate_lines[x]
        )
    return full_list


def full_line_list(prime: int):
    line_list, translator = single_list_non_flat_lines(prime)
    intermediate = all_intermediate_lines(prime)
    for x, y, z in product(range(prime), repeat=3):
        spot = prime**4 + prime**2 * x + prime * y + z
        line = intermediate[x][y][z]
        assert len(line_list) == spot
        line_list.append(line)
        translator[tuple(line)] = spot
    final = final_line_translates(prime, final_direction(prime))
    for x, y in product(range(prime), repeat=2):
        spot = prime**4 + prime**3 + prime * x + y
        line = final[x][y]
        assert len(line_list) == spot
        line_list.append(line)
        translator[tuple(line)] = spot
    return line_list, translator


def flattened_non_indexed(non_index_list):
    return [
        [point for line in plane for point in line] for plane in non_index_list
    ]


def build_geometry(prime):
    line_list, translator = full_line_list(prime)
    non_indexed = all_plane_groupings(prime)
    # planes_with_line_indices = indexed_from_non_indexed(
    #    non_indexed, translator
    # )
    flattened = flattened_non_indexed(non_indexed)
    return line_list, flattened


def normal_directions(prime):
    final_list = []
    for z, x in product(range(prime), repeat=2):
        final_list.append((x, -1, z))
    for z in range(prime):
        final_list.append((1, 0, -z))
    final_list.append((0, 0, 1))
    return final_list


def validate(S, prime):
    lines, _ = build_geometry(prime)
    normals = normal_directions(prime)
    expanded = [expand_index(point, prime) for point in S]

    size = len(S)
    if size % prime != 0:
        return False
    m = size // prime
    if not 2 <= m < prime:
        return False
    for line in lines:
        intersection = 0
        for point in line:
            if point in S:
                intersection += point in S
        if intersection > min(m, prime - m):
            return False

    for normal in normals:
        bins = [0 for _ in range(prime)]
        for ep in expanded:
            dot = sum(np * p for np, p in zip(normal, ep))
            dot = dot % prime
            bins[dot] += 1
        if max(bin) > prime:
            return False
        unique_intersections = sorted(set(bins))
        if (unique_intersections[0] == 0) and (
            unique_intersections[1] == prime
        ):
            return False

    return True


def evaluate(S, prime):
    expanded = [expand_index(point, prime) for point in S]
    score = 0
    normals = normal_directions(prime)

    for normal in normals:
        bins = [0 for _ in range(prime)]
        for ep in expanded:
            dot = sum(np * p for np, p in zip(normal, ep))
            dot = dot % prime
            bins[dot] += 1
        score += min(bins) == max(bins)

    return score
