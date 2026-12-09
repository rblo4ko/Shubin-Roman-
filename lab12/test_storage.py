import json

from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records


records = [
    {
        "id": 1,
        "title": "Закат",
        "category": "Природа",
        "amount": 4,
        "completed": False
    },
    {
        "id": 2,
        "title": "Фотосессия",
        "category": "Портрет",
        "amount": 2,
        "completed": True
    }
]


with TemporaryDirectory() as directory:

    path = Path(directory) / "data.json"

    # Проверка сохранения и загрузки

    save_records(path, records)

    restored = load_records(path)

    assert restored == records

    print("Проверка сохранения и загрузки пройдена")


    # Проверка пустого списка

    save_records(path, [])

    assert load_records(path) == []

    print("Проверка пустого файла данных пройдена")


    # Проверка отсутствующего файла

    missing_path = Path(directory) / "missing.json"

    try:
        load_records(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Отсутствие файла не обнаружено"

    print("Проверка отсутствующего файла пройдена")


    # Проверка повреждённого JSON

    path.write_text("{invalid", encoding="utf-8")

    original = path.read_bytes()

    try:
        load_records(path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Ошибка JSON не обнаружена"

    assert path.read_bytes() == original

    print("Проверка повреждённого JSON пройдена")


    # Проверка неправильной структуры

    path.write_text('{"id": 1}', encoding="utf-8")

    original = path.read_bytes()

    try:
        load_records(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка структуры не обнаружена"

    assert path.read_bytes() == original

    print("Проверка структуры пройдена")


    # Проверка повторяющихся ID

    path.write_text(
        json.dumps([records[0], records[0]]),
        encoding="utf-8"
    )

    original = path.read_bytes()

    try:
        load_records(path)
    except ValueError:
        pass
    else:
        assert False, "Повторяющийся ID не обнаружен"

    assert path.read_bytes() == original

    print("Проверка повторяющихся ID пройдена")


    # Проверка неправильной кодировки

    path.write_bytes(b"\xff\xfe\xff")

    original = path.read_bytes()

    try:
        load_records(path)
    except UnicodeError:
        pass
    else:
        assert False, "Ошибка кодировки не обнаружена"

    assert path.read_bytes() == original

    print("Проверка кодировки пройдена")


    # Проверка сохранности старого файла

    save_records(path, records)

    original = path.read_bytes()

    try:
        save_records(path, [{"id": 1}])
    except ValueError:
        pass
    else:
        assert False, "Некорректные данные сохранены"

    assert path.read_bytes() == original

    print("Проверка сохранности файла пройдена")


    # Проверка ошибки записи

    bad_path = Path(directory) / "missing_folder" / "data.json"

    try:
        save_records(bad_path, records)
    except OSError:
        pass
    else:
        assert False, "Ошибка записи не обнаружена"

    print("Проверка ошибки записи пройдена")


print("Все проверки хранения пройдены")