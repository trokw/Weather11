# күні, температура, ауа райы
days = [
    ("01.12", -5, "қар"),
    ("02.12", -8, "ашық"),
    ("03.12", -2, "бұлтты"),
    ("04.12", 0, "жаңбыр"),
    ("05.12", -10, "ашық"),
]

def min_max(data):
    if not data:
        return (0, 0)
    temps = [d[1] for d in data]
    return (min(temps), max(temps))

def average(data):
    return round(sum(d[1] for d in data) / len(data), 1) if data else 0

def most_common(data):
    states = [d[2] for d in data]
    return max(states, key=states.count) if states else "-"

def make_day(date, temp, state):
    date, state = date.strip(), state.strip()
    if not date or not state:
        raise ValueError("Барлық өрісті толтырыңыз")
    try:
        temp = int(temp)
    except ValueError:
        raise ValueError("Температура бүтін сан болуы керек")
    if not -60 <= temp <= 60:
        raise ValueError("Температура -60 пен 60 аралығында болуы керек")
    return (date, temp, state)

if __name__ == "__main__":
    print("Мин, макс:", min_max(days))
    print("Орташа:", average(days))
