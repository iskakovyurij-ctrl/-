from pprint import pprint
import csv
import re

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8", newline="") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

pprint(contacts_list)

# ---------------------------------------------------------------
# TODO 1: выполните пункты 1-3 ДЗ
# ---------------------------------------------------------------

# --- Защита от строк с недостаточным/избыточным количеством полей ---
header = contacts_list[0]
contacts_list = [header] + [
    (row + [""] * 7)[:7] for row in contacts_list[1:]
]

# ---------- Шаг 1. Приводим ФИО к полям lastname, firstname, surname ----------
for contact in contacts_list[1:]:
    fio = " ".join(contact[:3]).split()
    while len(fio) < 3:
        fio.append("")
    contact[0] = fio[0]  # lastname
    contact[1] = fio[1]  # firstname
    contact[2] = fio[2]  # surname

# ---------- Шаг 2. Приводим телефоны к формату +7(999)999-99-99 ----------
phone_pattern = re.compile(
    r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})"
    r"(\s*(?:доб\.?|доб|ext\.?)\s*(\d+))?"
)

def normalize_phone(phone: str) -> str:
    if not phone:
        return ""
    match = phone_pattern.search(phone)
    if not match:
        return phone  # если не распознали — оставляем как есть
    code, p1, p2, p3 = match.group(2), match.group(3), match.group(4), match.group(5)
    ext = match.group(7)
    result = f"+7({code}){p1}-{p2}-{p3}"
    if ext:
        result += f" доб.{ext}"
    return result

for contact in contacts_list[1:]:
    contact[5] = normalize_phone(contact[5])

# ---------- Шаг 3. Объединяем дубли ----------
header, *data = contacts_list

merged = {}
for contact in data:
    key = (contact[0].strip().lower(), contact[1].strip().lower())
    if key not in merged:
        merged[key] = contact[:]
    else:
        existing = merged[key]
        for i in range(len(existing)):
            if not existing[i] and contact[i]:
                existing[i] = contact[i]

contacts_list = [header] + list(merged.values())

pprint(contacts_list)

# ---------------------------------------------------------------
# TODO 2: сохраняем получившиеся данные в другой файл
# ---------------------------------------------------------------
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=",")
    datawriter.writerows(contacts_list)
