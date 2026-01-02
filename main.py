import tkinter as tk
from tkinter import messagebox

class ZNSG_App:
    def __init__ (self, root):
        self.root = root
        self.root.title("ZaNSanG")
        self.root.geometry("500x650") 
        
        # 제목 라벨
        tk.Label(self.root, text="[ ZNSG : 데이터 소각기 ]", font=("Helvetica", 20, "bold")).pack(pady=20)
        
        # --- 입력 필드 구역 ---
        tk.Label(self.root, text="파일명", font=("맑은 고딕", 10)).pack()
        self.ent_name = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_name.pack(pady=5)
        
        tk.Label(self.root, text="내용 (키워드 자동 판별)", font=("맑은 고딕", 10)).pack()
        self.ent_content = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_content.pack(pady=5)
        
        tk.Label(self.root, text="용량 (MB)", font=("맑은 고딕", 10)).pack()
        self.ent_size = tk.Entry(self.root, width=35, font=("맑은 고딕", 15))
        self.ent_size.pack(pady=5)

        # --- 버튼 구역 1 (등록 및 수정) ---
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        # 등록 버튼 (초록색 계열)
        self.btn = tk.Button(btn_frame, text="데이터 등록", width=12, height=1,
                              bg="#4CAF50", fg="white", font=("맑은 고딕", 10, "bold"),
                              command=self.add_data)
        self.btn.grid(row=0, column=0, padx=5)

        # 수정 버튼 (파란색 계열)
        self.upd_btn = tk.Button(btn_frame, text="정보 수정", width=12, height=1,
                                  bg="#2196F3", fg="white", font=("맑은 고딕", 10, "bold"),
                                  command=self.update_data)
        self.upd_btn.grid(row=0, column=1, padx=5)

        # --- 리스트 구역 ---
        self.listbox = tk.Listbox(self.root, width=55, height=10, font=("맑은 고딕", 10))
        self.listbox.pack(pady=15)
        self.listbox.bind("<<ListboxSelect>>", self.load_selected)

        # --- 하단 정보 및 소각 구역 ---
        self.save_label = tk.Label(self.root, text="확보된 용량: 0MB", font=("맑은 고딕", 12, "bold"), fg="blue")
        self.save_label.pack(pady=5)

        # 소각 버튼 (강렬한 빨간색)
        self.del_btn = tk.Button(self.root, text="🔥 선택 데이터 소각", width=30, height=2,
                                  bg="#f44336", fg="white", font=("맑은 고딕", 11, "bold"),
                                  command=self.delete_data)
        self.del_btn.pack(pady=10)

        self.db_list = []
        self.total_saved = 0

    def add_data(self):
        # print(self.ent_name.get())
        name = self.ent_name.get()
        content = self.ent_content.get()
        size = self.ent_size.get()

        if not name or not size:
            messagebox.showwarning("경고", "파일명과 용량을 입력해주세요.")
            return

        check_text = name + content
        level = "개인정보" if any(keyword in check_text for keyword in ["계좌", "번호", "비밀"]) else "일반정보"
        
        self.db_list.append({
            "name" : name,
            "content" : content,
            "level" : level,
            "size" : size
        })
        
        self.ent_name.delete(0, tk.END)
        self.ent_content.delete(0, tk.END)
        self.ent_size.delete(0, tk.END)
        self.refresh_list() 

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for i, data in enumerate(self.db_list):
            display_text = f"{data['level']} {data['name']} ({data['size']}MB)"
            self.listbox.insert(tk.END, display_text)

            if data['level'] == "개인정보":
                self.listbox.itemconfig(i, fg="red")
            else:
                self.listbox.itemconfig(i, fg="blue")

    def delete_data(self):
        selected_index = self.listbox.curselection()

        if selected_index:
            index = selected_index[0]
            item_name = self.db_list[index]['name']

            answer = messagebox.askyesno("소각 확인", f"[{item_name}] 데이터를 정말 소각하시겠습니까?")
            if answer:
                deleted_item = self.db_list.pop(index)
                self.refresh_list()

            try:
                self.total_saved += int(deleted_item['size'])
                self.save_label.config(text=f"확보된 용량: {self.total_saved}MB")
            except:
                pass

            print(f"{deleted_item['name']} 소각 완료!")

    def load_selected(self, event):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            data = self.db_list[index]

            self.ent_name.delete(0, tk.END)
            self.ent_name.insert(0, data['name'])

            self.ent_content.delete(0, tk.END)
            self.ent_content.insert(0, data['content'] if 'content' in data else"")

            self.ent_size.delete(0, tk.END)
            self.ent_size.insert(0, data['size'])

    def update_data(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.db_list[index]['name'] = self.ent_name.get()
            self.db_list[index]['content'] = self.ent_content.get()
            self.db_list[index]['size'] = self.ent_size.get()

            check_text = self.ent_name.get() + self.ent_content.get()
            if "계좌" in check_text or "번호" in check_text or "비밀" in check_text:
                self.db_list[index]['level'] = "개인정보"
            else:
                self.db_list[index]['level'] = "일반정보"
                
            self.refresh_list()

            self.ent_name.delete(0, tk.END)
            self.ent_content.delete(0, tk.END)
            self.ent_size.delete(0, tk.END)
            messagebox.showinfo("완료", "데이터가 수정되었습니다.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ZNSG_App(root)
    root.mainloop()