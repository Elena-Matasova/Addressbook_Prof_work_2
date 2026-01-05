from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
#pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
phone_pattern = r'(\+7|8)?[\s\(]*(\d{3})[\)\s-]*(\d{3})[-]*(\d{2})[-]*(\d{2})[\s\(]*(доб\.)*[\s]*(\d+)*[\)]*'
replacement_pattern = r'+7(\2)\3-\4-\5 \6\7'

def split_name_phone(contact_list:list):
  """
      1. Разбиваем ФИО и другие данные по столбцам
      2. Номера телефонов записываем в едином формате
      """
  new_contact_list = []
  for data in contact_list:
    full_name = " ".join(data[:3]).split(" ")
    table = [full_name[0], full_name[1], full_name[2], data[3], data[4], re.sub(phone_pattern, replacement_pattern, data[5]), data[6]]
    new_contact_list.append(table)
  return new_contact_list


def creating_new_contacts_list(new_contact_list:list):
  """ Создание правильной адресной книги:
      1. без лишних пробелов в конце номеров телефонов
      2. объединение строк с одинаковыми фамилиями и именами
      """
  for contact_data in new_contact_list:
    contact_data[5] = str(contact_data[5]).strip()
    last_name = contact_data[0]
    first_name = contact_data[1]
    for dop_contact in new_contact_list:
      dop_last_name = dop_contact[0]
      dop_first_name = dop_contact[1]
      if dop_last_name == last_name and dop_first_name == first_name:
        if contact_data[2] == "": contact_data[2] = dop_contact[2]
        if contact_data[3] == "": contact_data[3] = dop_contact[3]
        if contact_data[4] == "": contact_data[4] = dop_contact[4]
        if contact_data[5] == "": contact_data[5] = dop_contact[5]
        if contact_data[6] == "": contact_data[6] = dop_contact[6]

  result_contact_list = list()
  for contact in new_contact_list:
    if contact not in result_contact_list:
      result_contact_list.append(contact)
  return result_contact_list

split_contacts_list = split_name_phone(contacts_list)
new_contacts_list = creating_new_contacts_list(split_contacts_list)

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(new_contacts_list)