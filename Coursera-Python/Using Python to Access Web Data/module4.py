import urllib.request
from bs4 import BeautifulSoup
import re

# 从URL读取HTML内容
url = 'http://py4e-data.dr-chuck.net/comments_2251556.html'
html = urllib.request.urlopen(url).read()

# 使用BeautifulSoup解析HTML
soup = BeautifulSoup(html, 'html.parser')

# 找到所有的<span>标签
span_tags = soup('span')

# 提取数字并计算总和
total = 0
numbers = []

for span in span_tags:
    # 使用正则表达式提取数字
    numbers_in_span = re.findall(r'\d+', span.text)
    for num_str in numbers_in_span:
        num = int(num_str)
        numbers.append(num)
        total += num

print(f"找到的数字: {numbers}")
print(f"数字个数: {len(numbers)}")
print(f"数字总和: {total}")

# 验证总和是否以58结尾
if str(total).endswith('58'):
    print("✓ 总和以58结尾")
else:
    print("✗ 总和不以58结尾")