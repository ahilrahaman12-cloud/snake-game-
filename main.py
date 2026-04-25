import tkinter as tk
import random

# Game Constants
WIDTH, HEIGHT = 400, 400
DELAY = 100  # Speed (lower is faster)
SIZE = 10  # Size of one snake segment

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Snake")
        
        # Game State
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "Right"
        self.food = None
        self.score = 0
        self.running = True

        # Canvas & Score
        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
        self.score_label.pack()
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="green")
        self.canvas.pack()

        # Controls
        self.root.bind("<Key>", self.change_direction)
        
        self.create_food()
        self.game_loop()

    def create_food(self):
        x = random.randint(0, (WIDTH-SIZE)//SIZE) * SIZE
        y = random.randint(0, (HEIGHT-SIZE)//SIZE) * SIZE
        self.food = (x, y)
        self.canvas.delete("food")
        self.canvas.create_rectangle(x, y, x+SIZE, y+SIZE, fill="red", tag="food")

    def change_direction(self, event):
        head_dir = event.keysym
        # Prevent 180-degree turns into yourself
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if head_dir in opposites and head_dir != opposites.get(self.direction):
            self.direction = head_dir

    def move_snake(self):
        head_x, head_y = self.snake[0]
        if self.direction == "Up": head_y -= SIZE
        elif self.direction == "Down": head_y += SIZE
        elif self.direction == "Left": head_x -= SIZE
        elif self.direction == "Right": head_x += SIZE
        
        new_head = (head_x, head_y)

        # Check Collisions (Walls or Self)
        if (head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or 
            new_head in self.snake):
            self.running = False
            return

        self.snake.insert(0, new_head)

        # Check Food
        if new_head == self.food:
            self.score += 10
            self.score_label.config(text=f"Score: {self.score}")
            self.create_food()
        else:
            self.snake.pop()

    def draw_snake(self):
        self.canvas.delete("snake")
        for x, y in self.snake:
            self.canvas.create_rectangle(x, y, x+SIZE, y+SIZE, fill="blue", tag="snake")

    def game_loop(self):
        if self.running:
            self.move_snake()
            self.draw_snake()
            self.root.after(DELAY, self.game_loop)
        else:
            self.canvas.create_text(WIDTH//2, HEIGHT//2, text="GAME OVER", fill="black", font=("Arial", 30))

if __name__ == "__main__":
    window = tk.Tk()
    SnakeGame(window)
    window.mainloop()

