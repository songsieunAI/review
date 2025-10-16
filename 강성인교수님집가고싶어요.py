import tkinter as tk
from tkinter import messagebox

def show_message():
    """버튼을 클릭했을 때 메시지 박스를 보여줍니다."""
    messagebox.showinfo("메시지", "버튼이 클릭되었습니다!")

# 메인 윈도우 생성
window = tk.Tk()
window.title("Message 버튼 예제")
window.geometry("250x150")

# "message" 버튼 생성
message_button = tk.Button(window, text="message", command=show_message)
message_button.pack(pady=40)

# 윈도우 메인 루프 시작
window.mainloop()
