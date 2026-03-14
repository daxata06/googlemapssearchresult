import requests
import re

def get_cid(short_url):
    # Открываем коротку ссылку, далее происходит редирект на полную
    response = requests.get(short_url, allow_redirects=True)
    # Получаем полную ссылку
    full_url = response.url
    # Ищем CID в 16-ричной системе в ссылке
    match = re.search(r'0x[0-9a-f]+:0x([0-9a-f]+)', full_url)
    
    if match:
        hex_cid = match.group(1)
        #Конвертируем из 16-ричной системы (Hex) в 10-тичную (Decimal)
        cid_decimal = int(hex_cid, 16)
        return str(cid_decimal)
    
    return "CID не найден"
