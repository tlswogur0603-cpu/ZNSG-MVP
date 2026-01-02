import tkinter as tk

class ZNSG_App:
    def __init__ (self, root):
        self.root = root
        self.root.title("ZaNSanG")
        self.root.geometry("500x600")

        self.db_list = []

if __name__ == "__main__":
    root = tk.Tk()
    app = ZNSG_App(root)
    root.mainloop()