import tkinter as tk

from tkinter import ttk, messagebox
from pathlib import Path

from logic import find_records
from storage import load_records


def main():
    root = tk.Tk()

    root.title("План обработки фотографий")
    root.geometry("850x450")

    folder = Path(__file__).resolve().parent
    path = folder / "data.json"

    try:
        records = load_records(path)

    except FileNotFoundError:
        records = []

    except (ValueError, OSError) as error:
        messagebox.showerror("Ошибка", str(error))
        root.destroy()
        return

    ttk.Label(
        root,
        text="Обработка фотографий",
        font=("Arial", 18)
    ).pack(pady=15)

    search_frame = ttk.Frame(root)
    search_frame.pack(pady=10)

    query = tk.StringVar()
    result_text = tk.StringVar()

    entry = ttk.Entry(
        search_frame,
        textvariable=query,
        width=35
    )

    entry.pack(side="left", padx=5)

    columns = (
        "id",
        "title",
        "category",
        "amount",
        "completed"
    )

    table = ttk.Treeview(
        root,
        columns=columns,
        show="headings"
    )

    table.heading("id", text="ID")
    table.heading("title", text="Название")
    table.heading("category", text="Категория")
    table.heading("amount", text="Количество")
    table.heading("completed", text="Статус")

    table.column("id", width=40)
    table.column("title", width=250)
    table.column("category", width=120)
    table.column("amount", width=100)
    table.column("completed", width=150)

    def show_records(items):

        for item in table.get_children():
            table.delete(item)

        for record in sorted(items, key=lambda r: r["id"]):

            if record["completed"]:
                status = "Обработано"
            else:
                status = "Не обработано"

            table.insert("", "end", values=(
                record["id"],
                record["title"],
                record["category"],
                record["amount"],
                status
            ))

        result_text.set(f"Найдено записей: {len(items)}")

    def search():
        try:
            result = find_records(records, query.get())
        except ValueError as error:
            result_text.set(str(error))
            return

        show_records(result)

    def show_all():
        query.set("")
        show_records(records)

    ttk.Button(
        search_frame,
        text="Найти",
        command=search
    ).pack(side="left", padx=5)

    ttk.Button(
        search_frame,
        text="Все записи",
        command=show_all
    ).pack(side="left", padx=5)

    table.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    ttk.Label(
        root,
        textvariable=result_text
    ).pack(pady=10)

    show_records(records)

    root.mainloop()


if __name__ == "__main__":
    main()