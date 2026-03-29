import json
import os

FILE_NAME = "todo.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("📂 Tidak ada tugas.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Masukkan tugas baru: ")
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Tugas ditambahkan.")

def delete_task(tasks):
    show_tasks(tasks)
    idx = int(input("Nomor tugas yang ingin dihapus: ")) - 1
    if 0 <= idx < len(tasks):
        removed = tasks.pop(idx)
        save_tasks(tasks)
        print(f"🗑️ Tugas '{removed}' dihapus.")
    else:
        print("Nomor tidak valid.")

def edit_task(tasks):
    show_tasks(tasks)
    idx = int(input("Nomor tugas yang ingin diedit: ")) - 1
    if 0 <= idx < len(tasks):
        new_task = input("Masukkan deskripsi baru: ")
        tasks[idx] = new_task
        save_tasks(tasks)
        print("✏️ Tugas diperbarui.")
    else:
        print("Nomor tidak valid.")

def main():
    tasks = load_tasks()
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Lihat tugas")
        print("2. Tambah tugas")
        print("3. Hapus tugas")
        print("4. Edit tugas")
        print("5. Keluar")

        choice = input("Pilih menu: ")
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            print("👋 Keluar...")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()