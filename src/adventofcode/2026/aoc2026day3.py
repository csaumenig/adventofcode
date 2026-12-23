import os
from adventofcode.models.grid import GridXY

YEAR = 2026
DAY = 3


def read_grid(input_file_name: str) -> GridXY:
    return GridXY.new_from_file(input_file_name)


def grid_it(input_file_name: str) -> None:
    total_part1 = 0
    total_part2 = 0
    my_grid = read_grid(input_file_name)
    starter_cells_bounded = my_grid.cells_by_value_bounded(
        "#", max_row=my_grid.rows - 2, max_col=my_grid.cols - 2
    )
    for cell in starter_cells_bounded:
        for size in range(1, min(my_grid.rows, my_grid.cols)):
            if cell.x + size >= my_grid.cols or cell.y + size >= my_grid.rows:
                break
            corners = (
                cell,
                cell.add_x(size),
                cell.add_y(size),
                cell.add_x_and_y(size, size),
            )
            if (
                my_grid.value(corners[0])
                == my_grid.value(corners[1])
                == my_grid.value(corners[2])
                == my_grid.value(corners[3])
            ):
                total_part1 += 1
                total_part2 += 1
            rotated_corners = (
                cell,
                cell.add_x_and_y(size, -size),
                cell.add_x_and_y(size, size),
                cell.add_x(2 * size),
            )
            if (
                my_grid.value(rotated_corners[0])
                == my_grid.value(rotated_corners[1])
                == my_grid.value(rotated_corners[2])
                == my_grid.value(rotated_corners[3])
            ):
                total_part2 += 1
    print(f"Day {DAY} Part 1 ({os.path.basename(input_file_name)}): {total_part1}")
    print(f"Day {DAY} Part 2 ({os.path.basename(input_file_name)}): {total_part2}")


if __name__ == "__main__":
    file_name = f"../../../resources/{YEAR}/inputd{DAY}-b.txt"
    grid_it(file_name)

    # file_name = f'../../../resources/{YEAR}/inputd{DAY}.txt'
    # grid_it(file_name)

    #     part1(test_string)
    #     part2(test_string)

    # with open(f'../../resources/{YEAR}/inputd{DAY}a.txt', 'r') as f:
    #     test_string = f.read()
    #     part1(test_string)
    #     part2(test_string)
