# tk-layout-quiz4

本專案示範 Python Tkinter 三種佈局管理器：**Pack / Grid / Place**，並以三個獨立程式做出相同外觀：

- 左側欄：lightgreen（寬 40px）
- 右側欄：lightblue（寬 40px）
- 中間上層：red（高 60px）
- 中間中層：yellow（填滿剩餘空間）
- 中間下層：blue（高 30px）
- 紅色區塊內：3 個 Label（left / center / Right），白底黑字，靠上對齊

## 執行方式

```bash
python tk_pack.py
python tk_grid.py
python tk_place.py
```

## 加分題（RWD）

每個檔案內都有 `RESIZABLE` 變數：

- `RESIZABLE = False`：符合基本題（不可調整大小）
- `RESIZABLE = True`：加分題測試
  - Pack / Grid：黃色區域會自動填滿變大的空間
  - Place：所有色塊都會依百分比縮放
