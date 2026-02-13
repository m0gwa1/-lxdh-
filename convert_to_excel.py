#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学生信息转换工具
使用方法：
1. 将浏览器复制的JSON数据粘贴到 number.txt 文件
2. 运行: python3 convert_to_excel.py
3. 自动生成 Excel 和 CSV 文件

可选参数：
   python3 convert_to_excel.py [输入文件名]
"""

import json
import csv
import os
import sys
from collections import Counter

def convert_to_excel(input_file='number.txt', output_dir='.'):
    """将JSON数据转换为Excel和CSV格式"""
    
    # 读取输入文件
    input_path = os.path.join(output_dir, input_file)
    if not os.path.exists(input_path):
        # 尝试从剪贴板读取
        try:
            import pyperclip
            clipboard_data = pyperclip.paste()
            data = json.loads(clipboard_data)
            print("📋 已从剪贴板读取数据")
        except:
            print(f"❌ 错误：找不到文件 {input_file}")
            print("💡 请确保文件存在，或安装pyperclip从剪贴板读取：")
            print("   pip3 install pyperclip")
            sys.exit(1)
    else:
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✅ 成功读取文件: {input_file}")
    
    print(f"📊 共 {len(data)} 条记录")
    
    # 统计班级分布
    class_counts = Counter([s['班级'] for s in data])
    print(f"\n班级分布:")
    for class_name in sorted(class_counts.keys(), key=lambda x: (len(x), x)):
        print(f"   {class_name}: {class_counts[class_name]}人")
    
    # 保存为CSV
    csv_file = os.path.join(output_dir, f'学生信息_{len(data)}人.csv')
    with open(csv_file, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['姓名', '身份证号', '班级', '联系电话'])
        writer.writeheader()
        writer.writerows(data)
    print(f"\n✅ CSV已保存: {csv_file}")
    
    # 保存为Excel（如果安装了openpyxl）
    try:
        import openpyxl
        from openpyxl.styles import Font, Alignment, PatternFill
        
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "学生信息"
        
        # 设置表头样式
        headers = ['姓名', '身份证号', '班级', '联系电话']
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True, size=12, color='FFFFFF')
            cell.alignment = Alignment(horizontal='center')
            cell.fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        
        # 填充数据
        for row_idx, student in enumerate(data, 2):
            ws.cell(row=row_idx, column=1, value=student['姓名'])
            ws.cell(row=row_idx, column=2, value=student['身份证号'])
            ws.cell(row=row_idx, column=3, value=student['班级'])
            ws.cell(row=row_idx, column=4, value=student['联系电话'])
        
        # 调整列宽
        ws.column_dimensions['A'].width = 12
        ws.column_dimensions['B'].width = 20
        ws.column_dimensions['C'].width = 10
        ws.column_dimensions['D'].width = 25
        
        # 冻结首行
        ws.freeze_panes = 'A2'
        
        excel_file = os.path.join(output_dir, f'学生信息_{len(data)}人.xlsx')
        wb.save(excel_file)
        print(f"✅ Excel已保存: {excel_file}")
        
    except ImportError:
        print("⚠️ 未安装openpyxl，跳过Excel生成")
        print("💡 安装命令: pip3 install openpyxl")
    
    print(f"\n🎉 完成！共处理 {len(data)} 名学生")

if __name__ == '__main__':
    # 支持命令行参数
    if len(sys.argv) > 1:
        convert_to_excel(sys.argv[1])
    else:
        convert_to_excel()