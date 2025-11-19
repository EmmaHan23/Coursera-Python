import urllib.request
import json

def process_json_data(url):
    # 从URL读取JSON数据
    print(f"正在从 {url} 获取数据...")
    response = urllib.request.urlopen(url)
    data = response.read().decode()
    
    # 解析JSON数据
    try:
        js = json.loads(data)
    except:
        js = None
    
    if not js:
        print("==== 数据获取失败 ====")
        return [], 0
    
    # 提取评论计数
    counts = []
    total = 0
    
    # 根据JSON结构提取count字段
    # 通常JSON结构是包含comments列表，每个comment有count字段
    if 'comments' in js:
        comments = js['comments']
        for comment in comments:
            if 'count' in comment:
                count = int(comment['count'])
                counts.append(count)
                total += count
    
    return counts, total

# 主程序
def main():
    # 实际数据URL
    url = 'http://py4e-data.dr-chuck.net/comments_2251559.json'
    
    # 处理JSON数据
    counts, total = process_json_data(url)
    
    # 输出结果
    print(f"\n找到的计数: {counts}")
    print(f"计数个数: {len(counts)}")
    print(f"计数总和: {total}")
    
    # 验证总和是否以54结尾
    if str(total).endswith('54'):
        print("✓ 总和以54结尾")
    else:
        print("✗ 总和不以54结尾")
    
    return total

# 运行程序
if __name__ == "__main__":
    result = main()