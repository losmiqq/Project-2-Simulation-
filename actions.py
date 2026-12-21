from adding_objects import add_objects_to_map
from creature import Predator, Herbivore
from mapp import Map
from objects import Grass, Tree, Stone



class PopulateWorld():
    def execute(self, mappa: Map) -> None:
        add_objects_to_map(mappa, Predator, 2, "🐉", 1, 100, 50)
        add_objects_to_map(mappa, Herbivore, 3, "🦓", 2, 120)
        add_objects_to_map(mappa, Grass, 3, "🌹")
        add_objects_to_map(mappa, Tree, 2, "🌲")
        add_objects_to_map(mappa, Stone, 1, "🗿")


class SpawnGrass():
    def execute(self, mappa: Map) -> None:
        if len(mappa.get_list_of_objects(Grass)) == 0:
            add_objects_to_map(mappa, Grass, 3, "🌹")


class SpawnHerbivores():
    def execute(self, mappa: Map) -> None:
        if len(mappa.get_list_of_objects(Herbivore)) == 0:
            add_objects_to_map(mappa, Herbivore, 3, "🦓", 2, 120)

class MoveCreatures():
    def execute(self, mappa: Map) -> None:
        for herbivore in mappa.get_list_of_objects(Herbivore):
            grass_list = [
                grass.position for grass in mappa.get_list_of_objects(Grass)
            ]
            if grass_list:
                herbivore.make_move(mappa, grass_list)

        for predator in mappa.get_list_of_objects(Predator):
            herbivore_list = [
                herbivore.position
                for herbivore in mappa.get_list_of_objects(Herbivore)
            ]
            if herbivore_list:
                predator.make_move(mappa, herbivore_list)
