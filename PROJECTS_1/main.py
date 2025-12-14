import customtkinter as ctk
import tkinter as tk
import pandas as pd

from tkinter import messagebox
from RK_PY import RK_PY as r

Title = "Rk Mod"
class MyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(Title)
        self.geometry("800x600")
        self.configure(bg="white")

        self.text = ctk.CTkTextbox(self, width=600, height=400, fg_color="gray", text_color="white", font=("Arial", 20))
        self.text.pack(pady=20)

        self.user_text = ctk.CTkEntry(self, width=250, height=40, font=("Arial", 20), text_color="white", fg_color="black")
        self.user_text.place(x=40, y=450)

        self.but = ctk.CTkButton(self, width=150, height=40, font=("bold", 20), text="Send", command=self.on_click)
        self.but.place(x=350, y=450)


    def on_click(self):
        user_input = self.user_text.get()  # Entry থেকে লেখা নাও
        if user_input == "":
            messagebox.showerror("Error", "Please enter a valid input")
            self.text.insert(tk.END, "Please enter a valid input")
            return
        else:
            self.text.insert("end", f'You Said : {user_input} \n\n')
            self.user_text.delete(0, "end")#self.user_text.delete(0, "end"
            res = r.Ans(user_input)
            self.text.insert(tk.END, f"Bot Say:  {res} \n\n")


if __name__ == "__main__":
    app = MyApp()
    app.mainloop()