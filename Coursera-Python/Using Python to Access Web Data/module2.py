import re
import urllib.request

try:
    # 从URL读取文件内容
    url = 'http://py4e-data.dr-chuck.net/regex_sum_2251554.txt'
    with urllib.request.urlopen(url) as response:
        data = response.read().decode()

    # 使用正则表达式查找所有整数
    numbers = re.findall('[0-9]+', data)

    # 将提取的字符串转换为整数并求和
    total = sum(int(num) for num in numbers)

    # 输出结果
    print(f"找到 {len(numbers)} 个数字")
    print(f"数字总和: {total}")
    print(f"验证: 总和以 {total % 100} 结尾")

    # 打印前几个数字作为示例
    print("\n前10个数字:")
    for i, num in enumerate(numbers[:10], 1):
        print(f"{i}: {num}")
        
except Exception as e:
    print(f"发生错误: {e}")
    print("请检查网络连接或URL是否正确")
    