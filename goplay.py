import tkinter as tk
from tkinter import messagebox
import random
import hashlib
import os

class GoPlayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GoPlay")
        self.root.geometry("450x700")
        
        self.salt = "7x3'1Y!f"
        self.trys = 3
        self.coins = 50
        self.current_user = ""
        self.high_score = "None"
        
        self.rarity_data = [
            ["Common", 1.0, 5],
            ["Uncommon", 1/5, 25], ["Rare", 1/10, 60], ["Super Rare", 1/25, 150],
            ["Epic", 1/50, 400], ["Mythic", 1/150, 1500], ["Legendary", 1/500, 6000],
            ["Mythical Chroma", 1/1200, 15000], ["Ultra Legendary", 1/5000, 80000],
            ["Celestial", 1/20000, 500000], ["Divine", 1/100000, 2500000],
            ["Hypercharge", 1/500000, 20000000], ["Galactic", 1/2000000, 100000000],
            ["Immortal", 1/10000000, 1000000000], ["Eternal", 1/100000000, 10000000000],
            ["Glitched", 1/1000000000, 777777777777], ["Infinity", 1/999999999999, 999999999999999],
            ["Multiversal", 1/5000000000000, 5000000000000000], ["Reality Breaker", 1/100000000000000, 100000000000000000],
            ["Time Lord", 1/1000000000000000, 999999999999999999], ["Omnipotent", 1/9999999999999999, 888888888888888888888],
            ["Absolute Zero", 1/1000000000000000000, 1000000000000000000000],
            ["Beyond Existence", 1/100000000000000000000, 999999999999999999999999]
        ]
        
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        self.show_auth_screen()

    def clear(self):
        for widget in self.main_frame.winfo_children(): widget.destroy()

    def show_auth_screen(self):
        self.clear()
        tk.Label(self.main_frame, text="GOPLAY", font=("Impact", 40, "bold"), fg="#FF4500").pack(pady=30)
        
        tk.Label(self.main_frame, text="Enter Username:", font=("Arial", 10)).pack()
        self.ent_name = tk.Entry(self.main_frame, font=("Arial", 12)); self.ent_name.pack(pady=5)
        
        tk.Label(self.main_frame, text="Enter Password:", font=("Arial", 10)).pack()
        self.ent_pass = tk.Entry(self.main_frame, show="*", font=("Arial", 12)); self.ent_pass.pack(pady=5)
        
        btn_frame = tk.Frame(self.main_frame)
        btn_frame.pack(pady=30)
        
        tk.Button(btn_frame, text="Login", width=12, height=2, bg="#4CAF50", fg="white", 
                  command=lambda: self.mini_robot("login")).pack(side="left", padx=10)
        tk.Button(btn_frame, text="Signin", width=12, height=2, bg="#2196F3", fg="white", 
                  command=lambda: self.mini_robot("signin")).pack(side="left", padx=10)

    def mini_robot(self, mode):
        self.robot_win = tk.Toplevel(self.root)
        self.robot_win.title("Security")
        self.robot_win.geometry("280x130")
        tk.Label(self.robot_win, text="Confirm you are NOT a robot?", font=("Arial", 10, "bold")).pack(pady=10)
        
        f = tk.Frame(self.robot_win)
        f.pack()
        tk.Button(f, text="Yes", width=8, command=lambda: self.robot_res(mode, "y")).pack(side="left", padx=10)
        tk.Button(f, text="No", width=8, command=lambda: self.robot_res(mode, "n")).pack(side="left", padx=10)

    def robot_res(self, mode, res):
        self.robot_win.destroy()
        if res == "n":
            messagebox.showerror("System", "Robots are not allowed!"); self.root.quit()
        else:
            if mode == "signin": self.signin_logic()
            else: self.login_logic()

    def signin_logic(self):
        name, pas = self.ent_name.get(), self.ent_pass.get()
        if not name or not pas: return
        if os.path.exists("password.txt"):
            with open("password.txt", "r") as f:
                for line in f:
                    if f"name and hashed password: {name}," in line:
                        messagebox.showwarning("Error", "This name is already taken!")
                        return
        h = hashlib.sha256((pas + self.salt).encode()).hexdigest()
        with open("password.txt", "a") as f: 
            f.write(f"name and hashed password: {name},{h},Best:None\n")
        self.current_user = name
        self.high_score = "None"
        messagebox.showinfo("Signin", f"Welcome {name}")
        self.show_game(name)

    def login_logic(self):
        n, p = self.ent_name.get(), self.ent_pass.get()
        h = hashlib.sha256((p + self.salt).encode()).hexdigest()
        found = False
        if os.path.exists("password.txt"):
            with open("password.txt", "r") as f:
                for line in f:
                    if f"name and hashed password: {n},{h}" in line:
                        found = True
                        if "Best:" in line:
                            self.high_score = line.split("Best:")[1].strip()
                        break
        if found:
            self.current_user = n
            messagebox.showinfo("Success", f"Welcome back {n}")
            self.show_game(n)
        else:
            self.trys -= 1
            if self.trys <= 0: self.root.quit()
            else: messagebox.showwarning("Error", f"Invalid login! {self.trys} attempts left")

    def show_game(self, user):
        self.clear()
        tk.Label(self.main_frame, text=f"PLAYER: {user}", font=("Arial", 12, "bold")).pack()
        self.best_lbl = tk.Label(self.main_frame, text=f"Best Rarity: {self.high_score}", font=("Arial", 11, "bold"), fg="blue")
        self.best_lbl.pack(pady=5)
        self.coin_lbl = tk.Label(self.main_frame, text=f"COINS: {self.coins}", font=("Arial", 22, "bold"), fg="gold")
        self.coin_lbl.pack(pady=10)
        self.log = tk.Text(self.main_frame, height=12, width=45, bg="#f0f0f0"); self.log.pack()
        tk.Button(self.main_frame, text="ROLL", font=("Arial", 14, "bold"), bg="orange", command=self.roll_logic).pack(pady=10)
        tk.Button(self.main_frame, text="Settings", command=lambda: messagebox.showinfo("System", "Under construction")).pack()
        tk.Button(self.main_frame, text="Delete Account", bg="#555555", fg="white", command=self.delete_account).pack(pady=5)
        tk.Button(self.main_frame, text="EXIT", bg="red", fg="white", font=("Arial", 10, "bold"), command=self.confirm_exit).pack(pady=10)

    def roll_logic(self):
        if self.coins < 5:
            messagebox.showinfo("Balance", "No coins left!"); return
        self.coins -= 5
        lucky = random.random()
        win_name, win_reward = "Common", 5
        win_index = 0
        for i, item in enumerate(self.rarity_data):
            if lucky < item[1]:
                win_name, win_reward = item[0], item[2]
                win_index = i
        self.coins += win_reward
        self.coin_lbl.config(text=f"COINS: {self.coins}")
        self.log.insert("1.0", f"-> You got {win_name}! (+{win_reward})\n")
        self.update_best_score(win_name, win_index)

    def update_best_score(self, new_name, new_index):
        current_best_index = -1
        for i, item in enumerate(self.rarity_data):
            if item[0] == self.high_score:
                current_best_index = i
                break
        if new_index > current_best_index:
            self.high_score = new_name
            self.best_lbl.config(text=f"Best Rarity: {self.high_score}")
            if os.path.exists("password.txt"):
                lines = []
                with open("password.txt", "r") as f:
                    lines = f.readlines()
                with open("password.txt", "w") as f:
                    for line in lines:
                        if f"name and hashed password: {self.current_user}," in line:
                            parts = line.split(",")
                            # Dosyayı temiz tutmak için formatı düzelttik:
                            f.write(f"{parts[0]},{parts[1]},Best:{self.high_score}\n")
                        else:
                            f.write(line)

    def delete_account(self):
        if messagebox.askyesno("Delete", "Are you sure?"):
            if os.path.exists("password.txt"):
                lines = []
                with open("password.txt", "r") as f:
                    lines = f.readlines()
                with open("password.txt", "w") as f:
                    for line in lines:
                        if f"name and hashed password: {self.current_user}," not in line:
                            f.write(line)
                self.show_auth_screen()

    def confirm_exit(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = GoPlayApp(root)
    root.mainloop()