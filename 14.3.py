import tkinter as tk
from tkinter import messagebox


class Restaurant:
    def __init__(self, name, cuisine):
        self.restaurant_name = name
        self.cuisine_type = cuisine


class IceCreamStand(Restaurant):
    def __init__(self, name, cuisine="Кафе-мороженое"):
        super().__init__(name, cuisine)
        self.flavors = ["Ванильное", "Шоколадное", "Клубничное"]
        self.types = ["На палочке", "Мягкое"]



cafe = IceCreamStand("Мороженица")

def add_flavor():
    flavor = entry_flavor.get().strip()
    if flavor and flavor not in cafe.flavors:
        cafe.flavors.append(flavor)
        update_lists()
        entry_flavor.delete(0, tk.END)
        label_status.config(text="Вкус добавлен")


def remove_flavor():
    flavor = entry_flavor.get().strip()
    if not flavor and listbox_flavors.curselection():
        flavor = listbox_flavors.get(listbox_flavors.curselection())

    if flavor in cafe.flavors:
        cafe.flavors.remove(flavor)
        update_lists()
        entry_flavor.delete(0, tk.END)
        label_status.config(text="Вкус удален")


def check_flavor():
    flavor = entry_flavor.get().strip()
    if flavor in cafe.flavors:
        messagebox.showinfo("Проверка", f"Вкус '{flavor}' есть в наличии!")
    else:
        messagebox.showwarning("Проверка", f"Вкуса '{flavor}' нет.")



def add_type():
    ice_type = entry_type.get().strip()
    if ice_type and ice_type not in cafe.types:
        cafe.types.append(ice_type)
        update_lists()
        entry_type.delete(0, tk.END)
        label_status.config(text="Тип добавлен")


def remove_type():
    ice_type = entry_type.get().strip()
    if not ice_type and listbox_types.curselection():
        ice_type = listbox_types.get(listbox_types.curselection())

    if ice_type in cafe.types:
        cafe.types.remove(ice_type)
        update_lists()
        entry_type.delete(0, tk.END)
        label_status.config(text="Тип удален")


def show_types():
    all_types = ", ".join(cafe.types)
    messagebox.showinfo("Список типов", f"Доступные типы:\n{all_types}")


def update_lists():
    listbox_flavors.delete(0, tk.END)
    for f in cafe.flavors:
        listbox_flavors.insert(tk.END, f)

    listbox_types.delete(0, tk.END)
    for t in cafe.types:
        listbox_types.insert(tk.END, t)


def refresh_info():
    label_status.config(text="Обновлено")



window = tk.Tk()
window.title("Управление кафе-мороженым")
window.geometry("640x380")

frame_left = tk.LabelFrame(window, text="Сорта мороженого (вкусы)")
frame_left.place(x=10, y=10, width=240, height=350)

listbox_flavors = tk.Listbox(frame_left)
listbox_flavors.place(x=5, y=5, width=225, height=240)

entry_flavor = tk.Entry(frame_left)
entry_flavor.place(x=5, y=255, width=225, height=25)

btn_add_f = tk.Button(frame_left, text="Добавить", command=add_flavor)
btn_add_f.place(x=5, y=290, width=70, height=25)

btn_rem_f = tk.Button(frame_left, text="Удалить", command=remove_flavor)
btn_rem_f.place(x=80, y=290, width=70, height=25)

btn_chk_f = tk.Button(frame_left, text="Проверить", command=check_flavor)
btn_chk_f.place(x=155, y=290, width=75, height=25)

info_text = f"Название:\nМороженица\nКухня:\nКафе-мороже\nное"
label_info = tk.Label(window, text=info_text, bd=1, relief="solid", justify="left", anchor="nw")
label_info.place(x=260, y=230, width=120, height=80)

btn_refresh = tk.Button(window, text="Обновить информ.", command=refresh_info)
btn_refresh.place(x=260, y=315, width=120, height=20)

label_status = tk.Label(window, text="Готово", bd=1, relief="solid", anchor="w")
label_status.place(x=260, y=340, width=120, height=20)

frame_right = tk.LabelFrame(window, text="Типы мороженого")
frame_right.place(x=390, y=10, width=240, height=350)

listbox_types = tk.Listbox(frame_right)
listbox_types.place(x=5, y=5, width=225, height=240)

entry_type = tk.Entry(frame_right)
entry_type.place(x=5, y=255, width=225, height=25)

btn_add_t = tk.Button(frame_right, text="Добавить тип", command=add_type)
btn_add_t.place(x=5, y=290, width=73, height=25)

btn_rem_t = tk.Button(frame_right, text="Удалить тип", command=remove_type)
btn_rem_t.place(x=82, y=290, width=73, height=25)

btn_list_t = tk.Button(frame_right, text="Список типов", command=show_types)
btn_list_t.place(x=159, y=290, width=73, height=25)

update_lists()

window.mainloop()