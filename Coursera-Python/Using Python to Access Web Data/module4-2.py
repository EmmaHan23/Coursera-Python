import urllib.request
from bs4 import BeautifulSoup
import ssl

# 忽略SSL证书错误
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def follow_links(start_url, position, repeat_count):
    current_url = start_url
    names = []
    
    for i in range(repeat_count):
        print(f"第 {i+1} 次处理: {current_url}")
        
        # 获取并解析HTML
        html = urllib.request.urlopen(current_url, context=ctx).read()
        soup = BeautifulSoup(html, 'html.parser')
        
        # 找到所有的<a>标签
        tags = soup('a')
        
        # 检查是否有足够的链接
        if len(tags) < position:
            print(f"错误: 页面只有 {len(tags)} 个链接，但需要位置 {position}")
            return None
        
        # 获取指定位置的链接（注意：Python索引从0开始，题目中位置从1开始）
        target_tag = tags[position - 1]
        
        # 提取链接和名字
        next_url = target_tag.get('href', None)
        name = target_tag.text
        
        names.append(name)
        print(f"  找到名字: {name}")
        
        # 更新当前URL
        current_url = next_url
    
    return names

# 主程序
start_url = 'http://py4e-data.dr-chuck.net/known_by_Juan.html'
position = 18  # 第18个链接
repeat_count = 7  # 重复7次

print("开始网页导航任务...")
print(f"起始URL: {start_url}")
print(f"每次选择第 {position} 个链接")
print(f"重复次数: {repeat_count}")
print("-" * 50)

names = follow_links(start_url, position, repeat_count)

if names:
    print("\n" + "=" * 50)
    print(f"所有找到的名字: {names}")
    print(f"最后一个名字: {names[-1]}")
    print(f"最后一个名字的首字母: {names[-1][0]}")
else:
    print("任务失败")