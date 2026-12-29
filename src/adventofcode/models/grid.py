from __future__ import annotations
from typing import Any


class Grid:
    def __init__(self, rows: int, cols: int) -> None:
        self._rows = rows
        self._cols = cols
        self._dict: dict[tuple[int, int], Any] = {}
        self._neighbors: dict[tuple[int, int], list[tuple[int, int]]] = {}
        self.__init_neighbors__()

    def __eq__(self, other) -> bool:
        if isinstance(other, Grid):
            return self.__key__() == other.__key__()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.__key__())

    def __repr__(self) -> str:
        s = ""
        if self._dict and len(self._dict) > 0:
            last_row = 0
            for k, v in self._dict.items():
                if k[0] > last_row:
                    s += "\n"
                    last_row = k[0]
                s += self.__simple_print__(k)
                # s += self.__grid_print(k)
                # s += self.__neighbor_print(k)
        return s

    def __str__(self) -> str:
        return self.__repr__()

    def __key__(self) -> tuple[int, int, str]:
        import json

        return (
            self._rows,
            self._cols,
            json.dumps(
                self._dict, default=str, ensure_ascii=True, separators=(",", ":")
            ),
        )

    def __gen_neighbors__(self, p: tuple[int, int]) -> list[tuple[int, int]]:
        l: list[tuple[int, int]] = []
        r_s = p[0]
        r_e = p[0]
        c_s = p[1]
        c_e = p[1]
        if p[0] > 0:
            r_s = p[0] - 1
        if p[0] < self.rows - 1:
            r_e = p[0] + 1

        if p[1] > 0:
            c_s = p[1] - 1
        if p[1] < self.cols - 1:
            c_e = p[1] + 1

        for r in range(r_s, r_e + 1):
            for c in range(c_s, c_e + 1):
                if p[0] != r or p[1] != c:
                    l.append((r, c))
        return l

    def __grid_print__(self, key: tuple[int, int]) -> str:
        return f"{key}: {self._dict[key]}"

    def __init_neighbors__(self) -> None:
        for r in range(self._rows):
            for c in range(self._cols):
                p = (r, c)
                l: list[tuple[int, int]] = self.__gen_neighbors__(p)
                self._neighbors.update({p: l})

    def __neighbor_print__(self, key: tuple[int, int]) -> str:
        return f"{key}: {len(self.neighbors(key))}"

    def __simple_print__(self, key: tuple[int, int]) -> str:
        return f"{self._dict[key]}"

    @property
    def cols(self) -> int:
        return self._cols

    @property
    def rows(self) -> int:
        return self._rows

    def cell_by_value(self, value: Any) -> tuple[int, int] | None:
        l: list[tuple[int, int]] = []
        for k, v in self._dict.items():
            if v == value:
                l.append(k)
        if len(l) > 1:
            raise ValueError(f"More than one cell with value {value}: {l}")
        elif len(l) == 0:
            return None
        return l[0]

    def cells(self) -> list[tuple[tuple[int, int], Any]]:
        l: list[tuple[tuple[int, int], Any]] = []
        for r in range(self.rows):
            for c in range(self.cols):
                l.append(((r, c), self._dict.get((r, c))))
        return l

    def cells_by_value(self, value: Any) -> list[tuple[int, int]]:
        l: list[tuple[int, int]] = []
        for k, v in self._dict.items():
            if v == value:
                l.append(k)
        return l

    def cells_by_value_bounded(
        self, value: Any, max_col: int = -1, max_row: int = -1
    ) -> list[tuple[int, int]]:
        l: list[tuple[int, int]] = []
        for k, v in self._dict.items():
            if max_row > -1:
                if k[0] > max_row:
                    continue
            if max_col > -1:
                if k[1] > max_col:
                    continue
            if v == value:
                l.append(k)
        return l

    def cells_by_value_and_row(self, value: Any, row: int) -> list[tuple[int, int]]:
        return [c for c in self.cells_by_value(value) if c[0] == row]

    def neighbors(self, p: tuple[int, int]) -> list[tuple[int, int]]:
        return self._neighbors.get(p, [])

    def read_file(self, file_lines: list[str]) -> None:
        row: int = 0
        for line in file_lines:
            col = 0
            while col < len(line.strip()):
                self._dict.update({(row, col): line[col].strip()})
                col += 1
            row += 1

    def set_value(self, p: tuple[int, int], v: Any) -> None:
        self._dict[p] = v

    def value(self, p: tuple[int, int]) -> Any:
        return self._dict.get(p, "")

    @staticmethod
    def new_from_file(file_name: str) -> Grid:

        g = Grid(rows, cols)
        g.read_file(tmp)
        return g

    @staticmethod
    def new_from_grid(grid: Grid) -> Grid:
        new_grid = Grid(grid.rows, grid.cols)
        for c in grid.cells():
            new_grid.set_value(c[0], c[1])
        return new_grid


class GridXY:
    def __init__(self, rows: int, cols: int) -> None:
        self._rows = rows
        self._cols = cols
        self._dict: dict[Point, Any] = {}

    def __eq__(self, other) -> bool:
        if isinstance(other, GridXY):
            return self.__key__() == other.__key__()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.__key__())

    def __repr__(self) -> str:
        s = ""
        for y1 in range(0, self.rows):
            line = ""
            for x1 in range(0, self.cols):
                line += str(self._dict.get(Point(x1, y1)))
            s += line + "\n"
        return s

    def __str__(self) -> str:
        return self.__repr__()

    def __key__(self) -> tuple[int, int, str]:
        import json

        return (
            self._rows,
            self._cols,
            json.dumps(
                self._dict, default=str, ensure_ascii=True, separators=(",", ":")
            ),
        )

    @property
    def cols(self) -> int:
        return self._cols

    @property
    def rows(self) -> int:
        return self._rows

    def value(self, point: Point) -> Any:
        return self._dict.get(point)

    def cells_by_value(self, value: Any) -> list[Point]:
        return [p for p, v in self._dict.items() if v == value]

    def cells_by_value_bounded(
        self, value: Any, max_col: int = -1, max_row: int = -1
    ) -> list[Point]:
        l: list[Point] = []
        for p, v in self._dict.items():
            if max_row > -1:
                if p.x > max_row:
                    continue
            if max_col > -1:
                if p.y > max_col:
                    continue
            if v == value:
                l.append(p)
        return l

    def read_file(self, file_lines: list[str]) -> None:
        y1: int = 0
        for line in file_lines:
            x1 = 0
            while x1 < len(line.strip()):
                key = Point(x1, y1)
                self._dict[key] = line[x1].strip()
                x1 += 1
            y1 += 1


class Point:
    def __init__(self, x: int, y: int) -> None:
        self._x = x
        self._y = y

    def __eq__(self, other) -> bool:
        if isinstance(other, Point):
            return self.__key__() == other.__key__()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.__key__())

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"

    def __str__(self) -> str:
        return self.__repr__()

    def __key__(self) -> tuple[int, int]:
        return self._x, self._y

    @property
    def as_tuple(self) -> tuple[int, int]:
        return self._x, self._y

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    def add_x(self, x: int) -> Point:
        return Point(self._x + x, self._y)

    def add_y(self, y: int) -> Point:
        return Point(self._x, self._y + y)

    def add_x_and_y(self, x: int, y: int) -> Point:
        return Point(self._x + x, self._y + y)

    @staticmethod
    def valid(p: Point, x_range: tuple[int, int], y_range: tuple[int, int]):
        if p:
            if p.x in range(x_range[0], x_range[1]) and p.y in range(
                y_range[0], y_range[1]
            ):
                return True
        return False


class Point3D:
    def __init__(self, x: int, y: int, z: int) -> None:
        self._x = x
        self._y = y
        self._z = z

    def __eq__(self, other) -> bool:
        if isinstance(other, Point):
            return self.__key__() == other.__key__()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.__key__())

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y}, z={self._z})"

    def __str__(self) -> str:
        return self.__repr__()

    def __key__(self) -> tuple[int, int, int]:
        return self._x, self._y, self._z

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def z(self) -> int:
        return self._z

    @staticmethod
    def straight_line_distance(p1: Point3D, p2: Point3D) -> float:
        from math import pow, sqrt

        return sqrt(
            pow((p1.x - p2.x), 2) + pow((p1.y - p2.y), 2) + pow((p1.z - p2.z), 2)
        )

    @staticmethod
    def valid(
        p: Point3D,
        x_range: tuple[int, int],
        y_range: tuple[int, int],
        z_range: tuple[int, int],
    ) -> bool:
        if p:
            if (
                p.x in range(x_range[0], x_range[1])
                and p.y in range(y_range[0], y_range[1])
                and p.z in range(z_range[0], z_range[1])
            ):
                return True
        return False


class Square:
    def __init__(self,
                 corners: tuple[Point, Point, Point, Point]) -> None:
        self._corners = sorted(corners, key=lambda p: (p.x, p.y))

    def __eq__(self, other) -> bool:
        if isinstance(other, Square):
            return self.__key__() == other.__key__()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.__key__())

    def __repr__(self) -> str:
        return f"Square(corners={self._corners})"

    def __str__(self) -> str:
        return self.__repr__()

    def __key__(self) -> tuple[Point, Point, Point, Point]:
        return self._corners[0], self._corners[1], self._corners[2], self._corners[3]


def new_grid_from_file(file_name: str) -> Grid:
    rows, cols, file_lines = _def_from_file(file_name)
    g = Grid(rows, cols)
    g.read_file(file_lines)
    return g


def new_gridxy_from_file(file_name: str) -> GridXY:
    rows, cols, file_lines = _def_from_file(file_name)
    g = GridXY(rows, cols)
    g.read_file(file_lines)
    return g


def _def_from_file(file_name: str) -> tuple[int, int, list[str]]:
    _cols = 0
    _rows = 0
    _file_lines: list[str] = []
    with open(file_name, "r") as f:
        for l in f.readlines():
            line = l.strip()
            if line != "":
                _rows += 1
                _file_lines.append(line)

            if _cols == 0:
                _cols = len(line)
    return _cols, _rows, _file_lines