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
    root.title("Tkinter Pack")
    root.geometry("400x300")
    root.resizable(RESIZABLE, RESIZABLE)

    left_sidebar = tk.Frame(root, bg="lightgreen", width=40)
    right_sidebar = tk.Frame(root, bg="lightblue", width=40)

    top_bar = tk.Frame(root, bg="red", height=60)
    middle_area = tk.Frame(root, bg="yellow")
    bottom_bar = tk.Frame(root, bg="blue", height=30)

    # 固定左右欄寬度 + 固定紅/藍高度
    left_sidebar.pack_propagate(False)
    right_sidebar.pack_propagate(False)
    top_bar.pack_propagate(False)
    bottom_bar.pack_propagate(False)

    left_sidebar.pack(side="left", fill="y")
    right_sidebar.pack(side="right", fill="y")

    bottom_bar.pack(side="bottom", fill="x")
    top_bar.pack(side="top", fill="x")
    middle_area.pack(side="top", fill="both", expand=True)

    label_row = tk.Frame(top_bar, bg="red")
    label_row.pack(side="top", fill="x")

    for text in ("left", "center", "Right"):
        cell = tk.Frame(label_row, bg="red")
        cell.pack(side="left", fill="both", expand=True)

        lbl = tk.Label(cell, text=text, bg="white", fg="black")
        lbl.pack(side="top", pady=(2, 0)) 

    root.mainloop()


if __name__ == "__main__":
    main()
