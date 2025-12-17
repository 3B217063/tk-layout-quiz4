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
    root.title("Tkinter Grid")
    root.geometry("400x300")
    root.resizable(RESIZABLE, RESIZABLE)

    # --- 使用 Grid 在 root 上切出 3 欄 x 3 列 ---
    # 欄：左 40px、右 40px，中間吃剩餘空間
    root.columnconfigure(0, minsize=40, weight=0)
    root.columnconfigure(1, weight=1)
    root.columnconfigure(2, minsize=40, weight=0)

    # 列：上 60px、下 30px，中間吃剩餘空間
    root.rowconfigure(0, minsize=60, weight=0)
    root.rowconfigure(1, weight=1)
    root.rowconfigure(2, minsize=30, weight=0)

    left_sidebar = tk.Frame(root, bg="lightgreen")
    right_sidebar = tk.Frame(root, bg="lightblue")

    top_bar = tk.Frame(root, bg="red", height=60)
    middle_area = tk.Frame(root, bg="yellow")
    bottom_bar = tk.Frame(root, bg="blue", height=30)

    # 避免 Frame 因內容而改變尺寸（尤其是紅條內有 Label）
    top_bar.grid_propagate(False)
    bottom_bar.grid_propagate(False)

    # 左右欄跨 3 列（rowspan=3）
    left_sidebar.grid(row=0, column=0, rowspan=3, sticky="nsew")
    right_sidebar.grid(row=0, column=2, rowspan=3, sticky="nsew")

    # 中間三塊
    top_bar.grid(row=0, column=1, sticky="nsew")
    middle_area.grid(row=1, column=1, sticky="nsew")
    bottom_bar.grid(row=2, column=1, sticky="nsew")

    top_bar.columnconfigure(0, weight=1)
    top_bar.columnconfigure(1, weight=1)
    top_bar.columnconfigure(2, weight=1)

    for col, text in enumerate(("left", "center", "Right")):
        lbl = tk.Label(top_bar, text=text, bg="white", fg="black")
        # 靠上對齊：sticky='n'
        lbl.grid(row=0, column=col, sticky="n", pady=(2, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
