# күні, температура, ауа райы
days = [
    ("01.12", -5, "қар"),
    ("02.12", -8, "ашық"),
    ("03.12", -2, "бұлтты"),
    ("04.12", 0, "жаңбыр"),
    ("05.12", -10, "ашық"),
]

def min_max(data):
    return (min(d[1] for d in data), max(d[1] for d in data)) if data else (0, 0)

print("Мин, макс:", min_max(days))

def average(data):
    return round(sum(d[1] for d in data) / len(data), 1) if data else 0
print("Орташа:", average(days))
