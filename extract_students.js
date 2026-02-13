// ===== 学生信息提取脚本 =====
// 使用方法：
// 1. 打开网页，按F12打开开发者工具
// 2. 切换到Console标签
// 3. 复制本脚本全部内容，粘贴到控制台
// 4. 回车执行，数据将自动复制并下载

(function() {
    const rows = document.querySelectorAll('table tr');
    const students = [];
    
    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length >= 10) {
            const idCard = cells[1]?.textContent?.trim();
            const name = cells[2]?.textContent?.trim();
            const className = cells[4]?.textContent?.trim();
            const phone = cells[8]?.textContent?.trim();
            
            if (idCard && idCard.length === 18 && name) {
                students.push({
                    身份证号: idCard,
                    姓名: name,
                    班级: className || '',
                    联系电话: phone || ''
                });
            }
        }
    });
    
    console.log(`✅ 共提取 ${students.length} 人`);
    
    // 自动复制到剪贴板
    const textarea = document.createElement('textarea');
    textarea.value = JSON.stringify(students, null, 2);
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand('copy');
    document.body.removeChild(textarea);
    
    // 同时下载为JSON文件
    const blob = new Blob([JSON.stringify(students, null, 2)], {type: 'application/json'});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `学生信息_${students.length}人.json`;
    a.click();
    URL.revokeObjectURL(url);
    
    alert(`✅ 成功提取 ${students.length} 人！\n📋 数据已复制到剪贴板\n📁 JSON文件已下载`);
})();