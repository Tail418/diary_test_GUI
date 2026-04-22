import tkinter as tk
from tkinter import messagebox
import os

# 1. 메인 윈도우(창) 설정
root = tk.Tk()
root.title("나의 간단 일기장") # 창 제목
root.geometry("400x500")      # 창 크기 (가로x세로)

# 데이터를 저장할 파일 이름
FILE_NAME = "diary_data.txt"

# --- 기능 함수 정의 ---

def save_diary():
    """입력된 일기를 파일에 저장하는 함수"""
    date = date_entry.get()    # 날짜 입력창에서 가져오기
    content = text_area.get("1.0", tk.END).strip() # 본문 입력창 전체 가져오기

    if not date or not content:
        messagebox.showwarning("경고", "날짜와 내용을 모두 입력해주세요.")
        return

    # 파일에 이어쓰기 (append mode)
    try:
        with open(FILE_NAME, "a", encoding="utf-8") as f:
            f.write(f"[{date}]\n{content}\n\n-----------------\n")
        
        # 입력창 초기화
        date_entry.delete(0, tk.END)
        text_area.delete("1.0", tk.END)
        messagebox.showinfo("성공", "일기가 저장되었습니다!")
        load_diary() # 목록 갱신

    except Exception as e:
        messagebox.showerror("오류", f"저장 중 오류가 발생했습니다: {e}")

def load_diary():
    """저장된 일기 목록을 불러와서 보여주는 함수"""
    diary_list.delete(0, tk.END) # 기존 목록 지우기

    if not os.path.exists(FILE_NAME):
        diary_list.insert(tk.END, "아직 작성된 일기가 없습니다.")
        return

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                # 날짜 부분만 추출해서 목록에 넣기
                if line.startswith("[") and line.endswith("]\n"):
                    diary_list.insert(tk.END, line.strip())

    except Exception as e:
        messagebox.showerror("오류", f"불러오기 중 오류가 발생했습니다: {e}")

def show_detail(event):
    """목록에서 날짜를 클릭하면 상세 내용을 보여주는 함수"""
    # 현재 선택된 목록의 인덱스 가져오기
    selected_index = diary_list.curselection()
    if not selected_index:
        return
    
    selected_date = diary_list.get(selected_index)
    
    # 임시 창(Toplevel)을 띄워 상세 내용 표시
    detail_window = tk.Toplevel(root)
    detail_window.title(f"{selected_date} 상세 내용")
    detail_window.geometry("350x300")

    detail_text = tk.Text(detail_window, wrap=tk.WORD, state=tk.DISABLED) # 읽기 전용
    detail_text.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    # 파일에서 해당 날짜의 본문 찾기
    content_lines = []
    found_date = False
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip() == selected_date:
                found_date = True
                continue
            
            if found_date:
                if line.strip() == "-----------------":
                    break
                content_lines.append(line)

    # 읽기 전용 상태 해제 후 텍스트 넣고 다시 읽기 전용으로
    detail_text.config(state=tk.NORMAL)
    detail_text.insert(tk.END, "".join(content_lines))
    detail_text.config(state=tk.DISABLED)


# --- GUI 요소(Widget) 배치 ---

# 1. 작성 영역 프레임
write_frame = tk.LabelFrame(root, text="일기 쓰기", padx=10, pady=10)
write_frame.pack(padx=10, pady=10, fill=tk.X)

# 날짜 입력
tk.Label(write_frame, text="날짜 (예: 2024-05-20)").pack(anchor=tk.W)
date_entry = tk.Entry(write_frame)
date_entry.pack(fill=tk.X, pady=(0, 10))

# 내용 입력
tk.Label(write_frame, text="오늘의 일기").pack(anchor=tk.W)
text_area = tk.Text(write_frame, height=10, wrap=tk.WORD)
text_area.pack(fill=tk.BOTH, expand=True)

# 저장 버튼
save_btn = tk.Button(write_frame, text="일기 저장", command=save_diary, bg="#4A90E2", fg="white")
save_btn.pack(pady=(10, 0))


# 2. 목록 영역 프레임
list_frame = tk.LabelFrame(root, text="일기 목록 (클릭 시 상세 보기)", padx=10, pady=10)
list_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# 일기 목록 리스트박스 (스크롤바 포함)
scr = tk.Scrollbar(list_frame)
scr.pack(side=tk.RIGHT, fill=tk.Y)

diary_list = tk.Listbox(list_frame, yscrollcommand=scr.set)
diary_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scr.config(command=diary_list.yview)

# 목록 클릭 이벤트 연결
diary_list.bind('<Double-1>', show_detail) # 더블 클릭 시 상세 보기


# 앱 시작 시 기존 일기 목록 불러오기
load_diary()

# 메인 루프 실행 (이게 있어야 창이 유지됨)
root.mainloop()