def show_tasks(tasks):
    if not tasks:
        print("📂 Tidak ada tugas.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")