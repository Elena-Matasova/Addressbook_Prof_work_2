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
replacement_pattern = r'+7(\2)\3-\4-\5\6\7'

def split_name_phone(contact_list:list):
  """
      1. Разбиваем ФИО и другие данные по столбцам
      2. Номера телефонов записываем в едином формате
      """
  new_contact_list = []
  for data in contact_list:
    full_name = " ".join(data[:3]).split(" ")
    full_name = (full_name + ["", "", ""])[:3]
    table = [full_name[0], full_name[1], full_name[2], data[3], data[4], re.sub(phone_pattern, replacement_pattern, data[5]), data[6]]
    new_contact_list.append(table)
  return new_contact_list


def creating_new_contacts_list(new_contact_list:list):
  """ Создание правильной адресной книги:
      объединение строк с одинаковыми фамилиями и именами
      """
  contacts_dict = {}
  for contact_data in new_contact_list:
    key = (contact_data[0], contact_data[1])
    if key not in contacts_dict:
       contacts_dict[key] = contact_data
    else:
        existing_contact = contacts_dict[key]

        merged_contact = []

        for i in range(len(contact_data)):
            if existing_contact[i] and existing_contact[i].strip():
                merged_contact.append(existing_contact[i])
            else:
                merged_contact.append(contact_data[i])

        contacts_dict[key] = merged_contact

  return list(contacts_dict.values())

split_contacts_list = split_name_phone(contacts_list)
new_contacts_list = creating_new_contacts_list(split_contacts_list)

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(new_contacts_list)