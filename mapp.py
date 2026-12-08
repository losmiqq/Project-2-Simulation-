import random as r

from entity import Entity


class Map:
    def __init__(self) -> None:
        self.num_row = 10
        self.num_column = 10
        self.mappa: dict[tuple[int, int], Entity] = {}

    def add_pos(self, obj: Entity, new_pos: tuple[int, int]) -> None:
        if obj.position is not None or new_pos in self.mappa:
            return
        if new_pos[0] not in range(self.num_row) or new_pos[1] not in range(self.num_column):
            return
        self.mappa[new_pos] = obj
        obj.position = new_pos

    def add_pos_random(self, obj: Entity) -> None:
        if obj.position is not None:
            return

        free_positions = [
            (i, j)
            for i in range(self.num_row)
            for j in range(self.num_column)
            if self.mappa.get((i, j)) == None
        ]
        if not free_positions:
            return

        i, j = r.choice(free_positions)
        self.mappa[(i, j)] = obj
        obj.position = i, j

    def get_list_of_objects(self, obj_class: type[Entity]) -> list[Entity]:
        objects = []
        for row in range(self.num_row):
            for column in range(self.num_column):
                cell = self.mappa.get((row, column))
                if isinstance(cell, obj_class):
                    objects.append(cell)
        return objects

    def delete_pos(self, obj: Entity) -> None:
        if obj.position is None:
            return
        self.mappa.pop(obj.position)
        obj.position = None

    def rewrite_pos(self, creature: Entity, target: Entity) -> None:
        if creature.position is None or target.position is None:
            return

        new_pos = target.position

        if new_pos[0] not in range(self.num_row) or new_pos[1] not in range(self.num_column):
            return

        self.delete_pos(target)
        self.delete_pos(creature)
        self.add_pos(creature, new_pos)

    def move(self, obj: Entity, new_pos: tuple[int, int]) -> None:
        if obj.position is None:
            return

        if new_pos[0] not in range(self.num_row) or new_pos[1] not in range(self.num_column):
            return

        if self.mappa.get(new_pos) is not None:
            return

        self.delete_pos(obj)
        self.add_pos(obj, new_pos)

    def what_is_this(self, pos: tuple[int, int]) -> str | Entity:
        entity = self.mappa.get(pos)
        return entity if entity is not None else "."

    def get_neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        row, column = pos
        up = row - 1, column
        upright = row - 1, column + 1
        right = row, column + 1
        downright = row + 1, column + 1
        down = row + 1, column
        downleft = row + 1, column - 1
        left = row, column - 1
        upleft = row - 1, column - 1
        neighbors = [up, upright, right, downright, down, downleft, left, upleft]
        correct_neighbors = []
        for i in neighbors:
            if i[0] in range(self.num_row) and i[1] in range(self.num_column):
                correct_neighbors.append(i)
        return correct_neighbors

    def cell_symbol(self, row: int, column: int) -> str:
        entity = self.mappa.get((row, column))
        return entity.name if entity else ". "
