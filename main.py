import tkinter as tk

class ZNSG_App:
    def __init__ (self, root):
        self.root = root
        self.root.title("ZaNSanG")
        self.root.geometry("500x600")
        tk.Label(self.root, text="[ ZNSG ]", font=("Helvetica", 20)).pack(pady=20)
        
        self.ent_name = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_name.pack(pady=5, ipady=5)
        
        self.ent_content = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_content.pack(pady=5, ipady=5)
        
        self.ent_size = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_size.pack(pady=5, ipady=5)

        self.db_list = []
        
        self.btn = tk.Button(self.root, text="데이터 등록", width=20, command=self.add_data)
        self.btn.pack(pady=10)

        self.listbox = tk.Listbox(self.root, width=50, height=10)
        self.listbox.pack(pady=20)

    def add_data(self):
        # print(self.ent_name.get())
        name = self.ent_name.get()
        content = self.ent_content.get()
        size = self.ent_size.get()

        if "계좌번호" in content or "비밀번호" in content:
            level = "개인정보"
        else:
            level = "일반정보"
        self.db_list.append({
            "name" : name,
            "level" : level,
            "size" : size
        })
        self.refresh_list() 


    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for data in self.db_list:
            display_text = f"{data['level']} {data['name']} ({data['size']}MB)"
            self.listbox.insert(tk.END, display_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = ZNSG_App(root)
    root.mainloop()