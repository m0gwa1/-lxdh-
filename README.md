# 学生信息提取工具包

> 用于从黑龙江省招生考试管理信息系统提取学生信息并生成Excel文件

## 📦 文件说明

| 文件 | 说明 |
|------|------|
| `extract_students.js` | 浏览器控制台脚本，用于提取网页数据 |
| `convert_to_excel.py` | Python脚本，用于转换格式并生成Excel |
| `README.md` | 本说明文档 |

---

## 🚀 快速开始

### 第一步：浏览器提取数据

1. 登录系统，进入学生信息页面
2. 按 **F12** 打开开发者工具
3. 点击 **Console** 标签
4. 复制 `extract_students.js` 的全部内容
5. 粘贴到控制台，回车执行
6. 数据将自动复制到剪贴板，并下载JSON文件

### 第二步：转换格式

```bash
python3 convert_to_excel.py
```

或使用命令行参数：
```bash
python3 convert_to_excel.py number.txt
```

---

## 📋 详细说明

### JavaScript 脚本功能

- 自动扫描页面表格
- 提取：姓名、身份证号、班级、联系电话
- 验证身份证号格式（18位）
- 自动复制到剪贴板
- 自动下载JSON文件备份

### Python 脚本功能

- 读取JSON数据（文件或剪贴板）
- 生成CSV格式文件
- 生成Excel格式文件（带样式）
- 统计班级人数分布

---

## 📊 输出文件

执行后将生成：
- `学生信息_808人.xlsx` - Excel格式（推荐）
- `学生信息_808人.csv` - CSV格式（备用）

---

## 🔧 依赖安装

```bash
# 安装Python依赖
pip3 install openpyxl pyperclip
```

---

## 💡 常见问题

**Q: 提取的数据不完整？**
A: 确保页面已完全加载，所有数据都在当前页面中。

**Q: Python脚本找不到文件？**
A: 确保 `number.txt` 与脚本在同一目录，或提供完整路径。

**Q: 无法生成Excel？**
A: 安装openpyxl：`pip3 install openpyxl`

---

## 📝 更新记录

- 2026-02-13: 初始版本，支持808人数据提取

---

**作者**: 小鸡助手 🐤
