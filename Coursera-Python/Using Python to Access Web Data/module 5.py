import urllib.request
import xml.etree.ElementTree as ET

def process_xml_data(url):
    # 从URL读取XML数据
    print(f"正在从 {url} 获取数据...")
    response = urllib.request.urlopen(url)
    data = response.read()
    
    # 解析XML数据
    tree = ET.fromstring(data)
    
    # 查找所有的count元素
    counts = tree.findall('.//count')
    
    # 提取数字并计算总和
    total = 0
    numbers = []
    
    for count in counts:
        try:
            num = int(count.text)
            numbers.append(num)
            total += num
        except (ValueError, TypeError):
            continue
    
    return numbers, total

# 主程序
def main():
    # 实际数据URL
    url = 'http://py4e-data.dr-chuck.net/comments_2251558.xml'
    
    # 处理XML数据
    numbers, total = process_xml_data(url)
    
    # 输出结果
    print(f"\n找到的数字: {numbers}")
    print(f"数字个数: {len(numbers)}")
    print(f"数字总和: {total}")
    
    # 验证总和是否以65结尾
    if str(total).endswith('65'):
        print("✓ 总和以65结尾")
    else:
        print("✗ 总和不以65结尾")

# 运行程序
if __name__ == "__main__":
    main()