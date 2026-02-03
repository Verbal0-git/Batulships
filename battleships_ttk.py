import tkinter as tk


class Tile:
    def __init__(self, texture, row, column, name):
        self.texture = texture
        self.row = row
        self.column = column
        self.tile_name = name

    def set_texture(self, texture):
        self.texture = texture

    def get_texture(self):
        return self.texture

    def __str__(self):
        return self.tile_name


def tile_pressed(button):
    print(button)


WINDOW_DIMENSIONS = [500, 500]

root = tk.Tk()
root.title("Battleships")
root.geometry(f"{WINDOW_DIMENSIONS[0]}x{WINDOW_DIMENSIONS[1]}")

tiles = {
    "WATER": tk.PhotoImage(file="./assets/water.png"),
    "BOAT": tk.PhotoImage(file="./assets/may.png"),
}

WATER = tiles["WATER"]
BOATE = tiles["BOAT"]

TILEMAP = [
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
]


def create_tilemap():
    for i in range(1, 11):
        for j in range(10):
            TILEMAP[i].append(
                tk.Button(
                    image=WATER,
                ).grid(row=i, column=j)
            )


def load_tilemap():
    # player_display_title_text = font.render("Player 1 Turn", True, (0, 0, 0))
    # screen.blit(player_display_title_text, (0, 5))
    player_turn_label = tk.Label(text="Player 1 turn")
    player_turn_label.grid(row=0, column=0)
    create_tilemap()


load_tilemap()
root.mainloop()
