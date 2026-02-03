import tkinter as tk
import random

root = tk.Tk()
root.geometry("900x900")
root.configure(bg="#115088")
frame = tk.Frame(root, bg="#115088", width=900, height=900)
frame.place(relx=0.05, rely=0.1)


p1_tilemap = [[], [], [], [], [], [], [], [], [], []]
p2_tilemap = [[], [], [], [], [], [], [], [], [], []]

placing = False


tiles = {
    "walter": tk.PhotoImage(file="./assets/water.png"),
    "miss": tk.PhotoImage(file="./assets/miss.png"),
    "ship_hit": tk.PhotoImage(file="./assets/ship_hit.png"),
    "ship_sunk": tk.PhotoImage(file="./assets/ship_sunk.png"),
}


def display_win_screen():
    for widget in frame.winfo_children():
        widget.destroy()
    title_font = ("Arial", 18, "bold")
    you_wined_title = tk.Label(
        frame, text="You Wined", fg="#FFFFFF", font=title_font, bg="#115088"
    )
    you_wined_title.place(relx=0.4, rely=0.4)

    play_again_btn = tk.Button(
        frame, bg="#000088", command=main_menu, text="again?", fg="#FFFFFF"
    )
    play_again_btn.config(height=3, width=12)
    play_again_btn.place(relx=0.4, rely=0.5)


def generate_tilemap(tilemap):
    for rowe in range(0, 10):
        for columne in range(0, 10):
            WATER = tk.Button(
                frame,
                image=tiles["walter"],
                command=lambda b=(rowe, columne): water_clicked(b),
            )
            tilemap[rowe].append(WATER)
            tilemap[rowe][columne].grid(row=rowe, column=columne, sticky="e")


def update_tilemap():
    remaining_ships = 0
    for rowe in range(0, 10):
        for columne in range(0, 10):
            try:
                p1_tilemap[rowe][columne].grid(row=rowe, column=columne, sticky="e")
            except:
                remaining_ships += 1
                place_ship([rowe, columne], p1_tilemap[rowe][columne], p1_tilemap)

    if remaining_ships < 1:
        display_win_screen()


class Ship:
    def __init__(self, name, length):
        self.name = name
        self.positions = []
        self.init_positions = []
        self.length = length
        self.sunk = False

    def add_position(self, pos):
        if pos not in self.positions:
            self.positions.append(pos)
            self.init_positions.append(pos)

    def hit(self, pos):
        self.positions.remove(pos)
        if len(self.positions) < 1:
            self.sink()

    def get_sunk(self):
        return self.sunk

    def get_name(self):
        return self.name

    def get_hit(self, pos):
        if pos not in self.positions:
            return True
        else:
            return False

    def sink(self):
        self.sunk = True
        for pos in self.init_positions:
            SUNK = tk.Button(frame, image=tiles["ship_sunk"])
            p1_tilemap[pos[0]][pos[1]] = SUNK
        update_tilemap()

    def __str__(self):
        return self.name


p1_ships = [
    Ship("Long", 4),
    Ship("Average", 3),
    Ship("Below Average", 2),
    Ship("Average", 3),
]


def water_clicked(pos):
    # print(f"{pos[0]}, {pos[1]}")
    MISS = tk.Button(frame, image=tiles["miss"])
    p1_tilemap[pos[0]][pos[1]] = MISS
    update_tilemap()


def orbital_strike_the_bit_of_the_ship(pos, ship):
    ship.hit(pos)
    if not ship.get_sunk():
        HIT = tk.Button(frame, image=tiles["ship_hit"])
        p1_tilemap[pos[0]][pos[1]] = HIT
        update_tilemap()


def place_ship(pos, ship, player_tilemap):
    if not ship.get_sunk():
        placement_pos = [pos[0], pos[1]]
        ship.add_position(placement_pos)
        player_tilemap[placement_pos[0]][placement_pos[1]] = ship
        SHIP = tk.Button(
            frame,
            image=tiles["walter"],
            command=lambda b=placement_pos: orbital_strike_the_bit_of_the_ship(b, ship),
        )
        SHIP.grid(row=placement_pos[0], column=placement_pos[1])
    else:
        SHIP = tk.Button(frame, image=tiles["ship_sunk"])
        SHIP.grid(row=pos[0], column=pos[1])


def build_ship(pos, ship, player_tilemap, orientation):
    print(
        f"{ship.name}:\n    Length: {ship.length} \n    Direction: {orientation} \n    Positions:"
    )
    if orientation == "vertical":
        for i in range(ship.length):
            row = pos[0] + i
            column = pos[1]
            placement_pos = [row, column]
            print(f"    {placement_pos}")
            place_ship(placement_pos, ship, player_tilemap)
    else:
        for i in range(ship.length):
            row = pos[0]
            column = pos[1] + i
            placement_pos = [row, column]
            print(f"    {placement_pos}")
            place_ship(placement_pos, ship, player_tilemap)


def random_place_ships(player_tilemap, ships):
    orientations = ["vertical", "horizontal"]
    valid_placement = False
    while len(ships) > 0:
        orientation = orientations[random.randrange(0, len(orientations))]
        if orientation == "vertical":
            row = random.randrange(0, 9 - p1_ships[0].length)
            column = random.randrange(0, 9)
        else:
            row = random.randrange(0, 9)
            column = random.randrange(0, 9 - p1_ships[0].length)

        if orientation == "vertical":
            try:
                for i in range(ships[0].length + 1):
                    player_tilemap[row + i][column].get_sunk()
                    valid_placement = False
                    print("invalid placement")
                    break

            except:
                # print(row)
                # build_ship([row, column], ships[0], player_tilemap, orientation)
                # del ships[0]
                if row + ships[0].length < 10:
                    valid_placement = True
        else:
            try:
                for i in range(ships[0].length + 1):
                    player_tilemap[row][column + i].get_sunk()
                    valid_placement = False
                    break
            except:
                # print(row)
                # build_ship([row, column], ships[0], player_tilemap, orientation)
                # del ships[0]
                if column + ships[0].length < 10:
                    valid_placement = True

        if valid_placement:
            build_ship([row, column], ships[0], player_tilemap, orientation)
            del ships[0]
            print("")


def start_game():
    global p1_tilemap
    global p1_ships

    p1_tilemap = [[], [], [], [], [], [], [], [], [], []]
    p1_ships = [
        Ship("Long", 4),
        Ship("Average", 3),
        Ship("Below Average", 2),
        Ship("Average", 3),
    ]

    for widget in frame.winfo_children():
        widget.destroy()
    print("-=-=-=-=-=-=-=-=-=-=-=<New game>=-=-=-=-=-=-=-=-=-=-=-=-")
    generate_tilemap(p1_tilemap)
    random_place_ships(p1_tilemap, p1_ships)


def main_menu():
    title_font = ("Arial", 27, "bold")
    btn_font = ("Arial", 18, "bold")
    big_massive_title = tk.Label(
        frame, text="BATULSHIPS", fg="#FFFFFF", font=title_font, bg="#115088"
    )
    big_massive_title.place(relx=0.4, rely=0.4)

    play_btn = tk.Button(
        frame, bg="#000088", command=start_game, text="yes", fg="#FFFFFF", font=btn_font
    )
    play_btn.place(relx=0.4, rely=0.5)
    play_btn.config(height=2, width=24)

    exit_btn = tk.Button(
        frame, bg="#000088", command=exit, text="no", fg="#FFFFFF", font=btn_font
    )
    exit_btn.place(relx=0.4, rely=0.6)
    exit_btn.config(height=2, width=24)


def loss():
    build_ship([1, 1], Ship("1", 3), p1_tilemap, "vertical")
    build_ship([1, 6], Ship("2", 3), p1_tilemap, "vertical")
    build_ship([0, 8], Ship("3", 4), p1_tilemap, "vertical")


main_menu()
# build_ship([1, 2 * i], p1_ships[i], p1_tilemap)
# generate_tilemap()
# random_place_ships(p1_tilemap, p1_ships)

root.mainloop()
