"""
規格：
- 視窗初始大小：400x300
- 5 個色塊 Frame：左右側欄 + 中間上紅/中黃/下藍
- 紅色區塊內放 3 個 Label：left / center / Right，白底黑字，靠上對齊

"""

import tkinter as tk


RESIZABLE = True

def main() -> None:
    root = tk.Tk()
    root.title("Tkinter Place")
    root.geometry("400x300")
    root.resizable(RESIZABLE, RESIZABLE)

    sidebar_w = 0.1  # 40 / 400
    top_h = 0.2      # 60 / 300
    bottom_h = 0.1   # 30 / 300
    middle_h = 1.0 - top_h - bottom_h  # 0.7
    center_w = 1.0 - 2 * sidebar_w     # 0.8

    left_sidebar = tk.Frame(root, bg="lightgreen")
    right_sidebar = tk.Frame(root, bg="lightblue")

    center = tk.Frame(root)
    top_bar = tk.Frame(center, bg="red")
    middle_area = tk.Frame(center, bg="yellow")
    bottom_bar = tk.Frame(center, bg="blue")

    left_sidebar.place(relx=0.0, rely=0.0, relwidth=sidebar_w, relheight=1.0)
    right_sidebar.place(relx=1.0 - sidebar_w, rely=0.0, relwidth=sidebar_w, relheight=1.0)

    center.place(relx=sidebar_w, rely=0.0, relwidth=center_w, relheight=1.0)

    top_bar.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=top_h)
    middle_area.place(relx=0.0, rely=top_h, relwidth=1.0, relheight=middle_h)
    bottom_bar.place(relx=0.0, rely=1.0 - bottom_h, relwidth=1.0, relheight=bottom_h)

    # 讓它們分別在 1/3、2/3、3/3 的「中心」，anchor='n' 靠上
    for i, text in enumerate(("left", "center", "Right")):
        lbl = tk.Label(top_bar, text=text, bg="white", fg="black")
        lbl.place(relx=(i + 0.5) / 3.0, rely=0.0, y=2, anchor="n")

    root.mainloop()


if __name__ == "__main__":
    main()
