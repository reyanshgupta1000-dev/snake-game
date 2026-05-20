import tkinter as tk
import random

# Game constants
GRID_SIZE = 20
CELL_SIZE = 25
WINDOW_SIZE = GRID_SIZE * CELL_SIZE
MOVE_INTERVAL = 150

class SnakeGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Snake Game")
        self.window.resizable(False, False)

        self.canvas = tk.Canvas(self.window, width=WINDOW_SIZE, height=WINDOW_SIZE, bg="black")
        self.canvas.pack()

        self.score_label = tk.Label(self.window, text="Score: 0", font=("Arial", 14))
        self.score_label.pack()

        self.restart()

        self.window.bind("<KeyPress>", self.change_direction)
        self.window.focus_set()
        self.window.mainloop()

    def restart(self):
        self.snake = [(GRID_SIZE // 2, GRID_SIZE // 2)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.game_over = False
        self.place_food()
        self.update()

    def place_food(self):
        while True:
            x = random.randint(0, GRID_SIZE - 1)
            y = random.randint(0, GRID_SIZE - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                return

    def change_direction(self, event):
        key_map = {
            "Up": (0, -1), "Down": (0, 1),
            "Left": (-1, 0), "Right": (1, 0),
        }
        new_dir = key_map.get(event.keysym)
        if new_dir and (new_dir[0] != -self.direction[0] or new_dir[1] != -self.direction[1]):
            self.next_direction = new_dir

    def update(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        head = self.snake[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])

        # Check wall collision
        if not (0 <= new_head[0] < GRID_SIZE and 0 <= new_head[1] < GRID_SIZE):
            self.end_game()
            return

        # Check self collision
        if new_head in self.snake:
            self.end_game()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.place_food()
        else:
            self.snake.pop()

        self.draw()
        self.window.after(MOVE_INTERVAL, self.update)

    def draw(self):
        self.canvas.delete("all")

        # Draw snake
        for i, (x, y) in enumerate(self.snake):
            color = "#00ff00" if i == 0 else "#008800"
            px, py = x * CELL_SIZE + 2, y * CELL_SIZE + 2
            self.canvas.create_rectangle(
                px, py, px + CELL_SIZE - 4, py + CELL_SIZE - 4,
                fill=color, outline=""
            )

        # Draw food
        fx, fy = self.food
        px, py = fx * CELL_SIZE + 2, fy * CELL_SIZE + 2
        self.canvas.create_oval(
            px, py, px + CELL_SIZE - 4, py + CELL_SIZE - 4,
            fill="red", outline=""
        )

    def end_game(self):
        self.game_over = True
        self.canvas.delete("all")
        self.canvas.create_text(
            WINDOW_SIZE // 2, WINDOW_SIZE // 2 - 20,
            text="GAME OVER", fill="white",
            font=("Arial", 28, "bold")
        )
        self.canvas.create_text(
            WINDOW_SIZE // 2, WINDOW_SIZE // 2 + 20,
            text=f"Final Score: {self.score}", fill="white",
            font=("Arial", 16)
        )
        self.canvas.create_text(
            WINDOW_SIZE // 2, WINDOW_SIZE // 2 + 50,
            text="Press R to restart", fill="gray",
            font=("Arial", 12)
        )
        self.window.bind("<KeyPress-r>", lambda e: self.restart())

if __name__ == "__main__":
    SnakeGame()