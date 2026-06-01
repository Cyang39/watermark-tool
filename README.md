# 图片水印工具

将 `input` 文件夹中的图片，叠加红色文件名水印后输出到 `output` 文件夹。

## 水印效果

- 红色半透明文字，显示文件名（不含扩展名）
- 文字**加粗**、**倾斜 45°**
- 居中放置，宽度占图片的 **85%**
- 字体大小根据图片尺寸自动适配
- 支持格式：jpg / jpeg / png / bmp / tiff / webp

## 目录结构

```
.
├── watermark.exe          # 打包好的可执行文件（或 watermark.py）
├── input/                 # 放入待处理的图片
│   ├── photo1.jpg
│   └── photo2.png
└── output/                # 处理后的图片输出到这里（自动创建）
    ├── photo1.png
    └── photo2.png
```

---

## 方式一：使用 EXE（无需安装任何依赖）

1. 将 `watermark.exe` 放到任意文件夹
2. 在同级目录创建 `input` 文件夹，放入图片
3. 双击运行 `watermark.exe`
4. 在 `output` 文件夹中查看结果

> EXE 已内置 Python 运行时和所需库，无需单独安装任何东西。

---

## 方式二：使用 Python 脚本

### 安装依赖

```powershell
pip install Pillow
```

### 运行

```powershell
python watermark.py
```

---

## 编译 EXE

如果想修改脚本后重新打包：

### 1. 安装 PyInstaller

```powershell
pip install pyinstaller
```

### 2. 编译

```powershell
python -m PyInstaller --onefile --name watermark --distpath . watermark.py
```

参数说明：

| 参数 | 说明 |
|------|------|
| `--onefile` | 打包成单个 exe 文件 |
| `--name watermark` | 输出文件名 |
| `--distpath .` | exe 输出到当前目录 |

### 3. 清理编译产物

```powershell
Remove-Item -Recurse -Force build, watermark.spec
```

---

## 自定义修改

修改 `watermark.py` 中的参数可调整水印样式：

```python
# 水印宽度占比（0.85 即 85%）
target_text_width = int(w * 0.85)

# 旋转角度（45 为倾斜 45°）
rotated = txt_layer.rotate(45, ...)

# 文字颜色和透明度（R, G, B, A），A=200 即 78% 不透明度
txt_draw.text(..., fill=(255, 0, 0, 200))
```
