import tkinter as tk

class ZNSG_App:
    def __init__ (self, root):
        self.root = root
        self.root.title("ZaNSanG")
        self.root.geometry("500x600")
        tk.Label(self.root, text="[ ZNSG ]", font=("Helvetica", 20)).pack(pady=20)
        self.ent_name = tk.Entry(self.root, width=35, font=("맑은 고딕", 15)).pack(pady=5, ipady=5)
        self.ent_content = tk.Entry(self.root, width=35, font=("맑은 고딕", 15)).pack(pady=5, ipady=5)
        self.ent_size = tk.Entry(self.root, width=35, font=("맑은 고딕", 15)).pack(pady=5, ipady=5)

        self.db_list = []

if __name__ == "__main__":
    root = tk.Tk()
    app = ZNSG_App(root)
    root.mainloop()