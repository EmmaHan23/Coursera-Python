import urllib.request
import urllib.parse
import json

def get_plus_code(location):
    # API端点
    serviceurl = 'http://py4e-data.dr-chuck.net/opengeo?'
    
    # 构建参数字典
    params = {
        'q': location
    }
    
    # 编码参数并构建完整URL
    url = serviceurl + urllib.parse.urlencode(params)
    
    print(f'正在检索 {url}')
    
    # 发送请求并获取数据
    response = urllib.request.urlopen(url)
    data = response.read().decode()
    
    print(f'检索到 {len(data)} 个字符')
    
    try:
        # 解析JSON数据
        js = json.loads(data)
    except:
        js = None
    
    if not js or 'features' not in js or len(js['features']) == 0:
        print('==== 检索失败 ====')
        return None
    
    # 提取第一个结果的plus_code
    first_feature = js['features'][0]
    properties = first_feature.get('properties', {})
    plus_code = properties.get('plus_code')
    
    return plus_code

def main():
    # 提示用户输入位置
    location = input('输入地点: ')
    
    # 获取plus_code
    plus_code = get_plus_code(location)
    
    if plus_code:
        print(f'附加代码 {plus_code}')
    else:
        print('未找到附加代码')

if __name__ == '__main__':
    main()
