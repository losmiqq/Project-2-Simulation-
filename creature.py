from entity import Entity
from bfs_path import bfs
from mapp import Map
from objects import Grass
from abc import ABC, abstractmethod



def find_nearest_path(
        world: Map,
        position: tuple[int, int] | None,
        targets: list[tuple[int, int]] | None
        ) -> None | list[tuple[int, int]]:

    if not targets or position is None:
        return None

    paths = [bfs(position, pos, world) for pos in targets]
    paths = [pose for pose in paths if pose is not None]
    if not paths:
        return None

    return min(paths, key=len)


Position = tuple[int, int]


class Creature(Entity, ABC):
    def __init__(self, name: str, speed: int, hp: int) -> None:
        super().__init__(name)
        self.speed = speed
        self.hp = hp

    def make_move(self, mappa: Map, list_pos: list[Position]) -> None:
        path = find_nearest_path(mappa, self.position, list_pos)
        if path is None:
            return

        if len(path) == 2:
            new_pos = path[1]
            target = mappa.get(new_pos)
            if isinstance(target, self.entity_type()):
                self.action(target, mappa)
        else:
            speed = min(self.speed, len(path) - 2)

            new_pos = path[speed]

            target = mappa.get(new_pos)

            mappa.move(self, new_pos)

    @abstractmethod
    def entity_type(self) -> type[Entity]:
        raise NotImplementedError()

    @abstractmethod
    def action(self, target: Entity, mappa: Map) -> None:
        raise NotImplementedError()


class Herbivore(Creature):
    def eat(self) -> None:
        pass

    def entity_type(self) -> type[Entity]:
        return Grass

    def action(self, target: Entity, mappa: Map) -> None:
        if not isinstance(target, Grass):
            return
        self.eat()
        mappa.rewrite_pos(self, target)


class Predator(Creature):
    def __init__(self, name: str, speed: int, hp: int, attack_power: int) -> None:
        super().__init__(name, speed, hp)
        self.attack_power = attack_power

    def attack(self, obj: Herbivore) -> None:
        obj.hp -= self.attack_power

    def entity_type(self) -> type[Entity]:
        return Herbivore

    def action(self, target: Entity, mappa: Map) -> None:
        if not isinstance(target, Herbivore):
            return
        self.attack(target)
        if target.hp <= 0:
            mappa.rewrite_pos(self, target)

