import tkinter as tk
import random
import time

count = 0

def click_me():
    global count
    count += 1
    click_label.config(text=f"Clicks: {count}")

def change_color():
    colors = ["red", "blue", "green", "yellow", "pink", "orange", "purple"]
    root.config(bg=random.choice(colors))

def show_joke():
    jokes = [
        "Why did the computer go to the doctor? Because it caught a virus!",
        "I told my laptop it was too hot... now it won't stop chilling!",
        "Why was the math book sad? Because it had too many problems."
    ]
    output_label.config(text=random.choice(jokes))

def update_time():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_time)

def show_emoji():
    emojis = ["😀", "😂", "😍", "😎", "🥳", "🤯", "🤖", "🐶", "🐱", "🍕", "🌈"]
    output_label.config(text=random.choice(emojis))

def tell_fortune():
    fortunes = [
        "You will have a great day! 🌟",
        "Luck is coming your way 🍀",
        "Expect something exciting soon 🎉",
        "A surprise awaits you 🎁",
        "Today is your day to shine ☀️"
    ]
    output_label.config(text=random.choice(fortunes))

root = tk.Tk()
root.title("Fun Box App")
root.geometry("400x500")

clock_label = tk.Label(root, font=("Arial", 18), fg="blue")
clock_label.pack(pady=5)
update_time()

click_label = tk.Label(root, text="Clicks: 0", font=("Arial", 16))
click_label.pack(pady=5)
tk.Button(root, text="Click Me!", command=click_me, font=("Arial", 14)).pack(pady=5)

tk.Button(root, text="Change Background", command=change_color, font=("Arial", 14)).pack(pady=5)

tk.Button(root, text="Tell me a Joke", command=show_joke, font=("Arial", 14)).pack(pady=5)

tk.Button(root, text="Show Random Emoji", command=show_emoji, font=("Arial", 14)).pack(pady=5)

tk.Button(root, text="Tell my Fortune", command=tell_fortune, font=("Arial", 14)).pack(pady=5)


output_label = tk.Label(root, text="", wraplength=350, font=("Arial", 14), fg="green")
output_label.pack(pady=15)

root.mainloop()