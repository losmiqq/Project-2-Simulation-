from mapp import Map


def show_mappa(mappa: Map) -> None:
        for row in range(mappa.num_row):
            for column in range(mappa.num_column):
                print(Map.cell_symbol(mappa, row, column), end=" ")
            print()
