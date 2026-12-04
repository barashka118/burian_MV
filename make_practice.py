import os

num = input("Введите номер практики (например, 3): ").strip()
project_dir = f"projects_{num}"

start = int(input("С какой задачи начать (например, 1): "))
end = int(input("Какой задачей закончить (например, 8): "))

extra_input = input("В каких задачах нужен 2-й файл? (введите номера через пробел или просто нажмите Enter): ").strip()
extra_tasks = [int(x) for x in extra_input.split()] if extra_input else []

for task in range(start, end + 1):
    task_str = f"{task:02d}"
    folder_path = os.path.join(project_dir, f"t{num}_{task_str}")
    os.makedirs(folder_path, exist_ok=True)

    files_count = 2 if task in extra_tasks else 1

    for f_idx in range(1, files_count + 1):
        file_name = f"t{num}_{task_str}_{f_idx}_advanced.py"
        file_path = os.path.join(folder_path, file_name)

        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8"):
                pass

print(f"\nГотово! Структура для {project_dir} успешно создана.")

