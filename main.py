from get_position import find_position
from get_cid import get_cid
from excel import save_to_excel
from exceptions import AllPlacesIteratedException


def main(cid: str, query: str):
    finding = True
    page = 1
    while finding: 
     if page>5:
       print("Уже проверили 100 записей и ничего не нашли!")
       return
     try:
        place_position = find_position(
            page=page,
            cid=cid,
            query=query
          )
        if place_position is None:
             page+=1
        else:
            finding = False
            print(f"Место в выдаче найдено! Позиция в выдаче {place_position['position']},\n название {place_position['name']},\n Рейтинг {place_position['rating']},\n Сайт {place_position['website']}")
            save_to_excel(place_position, f"{place_position['name']}.xlsx")
     except AllPlacesIteratedException:
         print("Проверили всю выдачу, но, к сожалению, ничего не нашли:(")
         return
     
place_link = input("Введите ссылку на место на Google картах")
query = input("Введите запрос")
cid = get_cid(place_link)
main(cid, query)
