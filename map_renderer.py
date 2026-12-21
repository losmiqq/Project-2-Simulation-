from mapp import Map


def show_mappa(mappa: Map) -> None:
    for row in range(mappa.num_row):
        for column in range(mappa.num_column):
            print(mappa.cell_symbol(row, column), end=" ")
        print()
