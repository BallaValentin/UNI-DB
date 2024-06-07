# from tkinter import *
# Explicit imports to satisfy Flake8
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, Label, ttk, messagebox, filedialog
import tkinter as tk
from tkinter import font as tkfont
from pathlib import Path
import client as cl
import gui_controller as gc
import os
from icecream import ic

# A modul elérési útvonala
OUTPUT_PATH = os.path.dirname(os.path.abspath(__file__))
# A 'assets/frame0' mappa elérési útvonala
ASSETS_PATH = os.path.join(OUTPUT_PATH, 'assets', 'frame0')
LOGO_PATH = os.path.join(OUTPUT_PATH, 'assets', 'logo')
def relative_to_assets(path: str) -> str:
    return os.path.join(ASSETS_PATH, path)

def relative_to_logo(path: str) -> str:
    return os.path.join(LOGO_PATH, path)


window = Tk()

window.geometry('1280x720')
window.configure(bg = '#808DB8')

# logo = PhotoImage(file = r'C:\Zoltani_Szabolcs\Egyetem\IV\Adatbázis kezelés\UNI_DB\kliens\assets\logo.png')
logo = PhotoImage(file = relative_to_logo('logo.png'))
window.iconphoto(False, logo)
window.title('UNI-DB')

icons = {
    'database' : PhotoImage(file='database_icon_20x20.png'),
    'table': PhotoImage(file='table_icon_20x20.png'),
}

canvas = Canvas(
    window,
    bg = '#FFFFFF',
    height = 720,
    width = 1280,
    bd = 0,
    highlightthickness = 0,
    relief = 'ridge'
)

canvas.place(x = 0, y = 0)
image_image_1 = PhotoImage(
    file=relative_to_assets('image_1.png'))
image_1 = canvas.create_image(
    640.0,
    360.0,
    image=image_image_1
)

image_image_2 = PhotoImage(
    file=relative_to_assets('image_2.png'))
image_2 = canvas.create_image(
    640.0,
    32.0,
    image=image_image_2
)

canvas.create_text(
    981.0,
    0.0,
    anchor='nw',
    text='UNI-DB',
    fill='#A995FF',
    font = tkfont.Font(family='Inter Black', size=64*-1, weight='bold')
    # font=('Inter Black', 64 * -1)
)

image_image_3 = PhotoImage(
    file=relative_to_assets('image_3.png'))
image_3 = canvas.create_image(
    1244.0,
    35.0,
    image=image_image_3
)

image_image_4 = PhotoImage(
    file=relative_to_assets('image_4.png'))
image_4 = canvas.create_image(
    117.0,
    428.0,
    image=image_image_4
)

image_image_5 = PhotoImage(
    file=relative_to_assets('image_5.png'))
image_5 = canvas.create_image(
    117.0,
    176.0,
    image=image_image_5
)

image_image_6 = PhotoImage(
    file=relative_to_assets('image_6.png'))
image_6 = canvas.create_image(
    117.0,
    176.0,
    image=image_image_6
)

# entry_image_1 = PhotoImage(
#     file=relative_to_assets('entry_1.png'))
# entry_bg_1 = canvas.create_image(
#     116.5,
#     445.0,
#     image=entry_image_1
# )
# entry_1 = Text(
#     bd=0,
#     bg='#D9D9D9',
#     fg='#000716',
#     highlightthickness=0
# )
# entry_1.place(
#     x=23.0,
#     y=203.0,
#     width=187.0,
#     height=482.0
# )

button_image_1 = PhotoImage(
    file=relative_to_assets('button_1.png'))
button_1 = Button(
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print('button_1 clicked'),
    relief='flat'
)
button_1.place(
    x=86.0,
    y=163.0,
    width=128.0,
    height=28.0
)

button_image_2 = PhotoImage(
    file=relative_to_assets('button_2.png'))
button_2 = Button(
    image=button_image_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print('button_2 clicked'),
    relief='flat'
)
button_2.place(
    x=22.0,
    y=163.0,
    width=64.0,
    height=28.066226959228516
)

image_image_7 = PhotoImage(
    file=relative_to_assets('image_7.png'))
image_7 = canvas.create_image(
    115.0,
    108.0,
    image=image_image_7
)

image_image_8 = PhotoImage(
    file=relative_to_assets('image_8.png'))
image_8 = canvas.create_image(
    113.0,
    108.0,
    image=image_image_8
)

canvas.create_text(
    32.0,
    114.0,
    anchor='nw',
    text='_______________',
    fill='#000000',
    font=('Inter', 20 * -1)
)

canvas.create_text(
    37.0,
    65.0,
    anchor='nw',
    text='Current database',
    fill='#000000',
    font=('Inter', 20 * -1)
)

label_current_database = Label(
    canvas, 
    text='',
    font=('Inter', 20 * -1), 
    bg='#d9d9d9',
    anchor='center',
)
canvas.create_window(115, 120, window=label_current_database)

def send_command():
    message = input_code.get('1.0', 'end')
    responses =  cl.send_message(message)
    cl.process_response(responses, output_info, label_current_database, show_select_from_tree, show_select_from)
    cl.update_current_database(label_current_database)
    cl.update_tree_view(tree_view, icons)

def send_query(query):
    responses =  cl.send_message(query)
    cl.process_response(responses, output_info, label_current_database, show_select_from_tree, show_select_from)
    cl.update_current_database(label_current_database)
    cl.update_tree_view(tree_view, icons)
    

# # # # # # # # # # # # # # # # # # # # # # RUN COMMAND BUTTON # # # # # # # # # # # # # # # # # # # # # #

button_image_run_command = PhotoImage(
    file=relative_to_assets('button_3.png'))
button_run_command = Button(
    image=button_image_run_command,
    borderwidth=0,
    highlightthickness=0,
    command=send_command,
    relief='flat'
)
button_run_command.place(
    x=736.0,
    y=25.0,
    width=237.0,
    height=35.0
)

image_image_9 = PhotoImage(
    file=relative_to_assets('image_9.png'))
image_9 = canvas.create_image(
    331.0,
    32.0,
    image=image_image_9
)

image_image_10 = PhotoImage(
    file=relative_to_assets('image_10.png'))
image_10 = canvas.create_image(
    331.0,
    32.0,
    image=image_image_10
)

image_image_11 = PhotoImage(
    file=relative_to_assets('image_11.png'))
image_11 = canvas.create_image(
    346.0,
    83.0,
    image=image_image_11
)

image_image_12 = PhotoImage(
    file=relative_to_assets('image_12.png'))
image_12 = canvas.create_image(
    538.0,
    83.0,
    image=image_image_12
)

def show_input():
    canvas.itemconfig(input_window, state='normal')
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='hidden')
    canvas.itemconfig(visual_editor_window, state='hidden')

def show_output():
    canvas.itemconfig(output_window, state='normal')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='hidden')
    canvas.itemconfig(visual_editor_window, state='hidden')

def show_table_detail():
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='normal')
    canvas.itemconfig(show_select_from_window, state='hidden')
    canvas.itemconfig(visual_editor_window, state='hidden')

def show_select_from():
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='normal')
    canvas.itemconfig(visual_editor_window, state='hidden')
    
def show_visual_query_editor():
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='hidden')
    canvas.itemconfig(visual_editor_window, state='normal')


button_image_7 = PhotoImage(
    file=relative_to_assets('button_7.png'))
button_show_commands = Button(
    image=button_image_7,
    borderwidth=0,
    highlightthickness=0,
    command=show_input,
    relief='flat'
)
button_show_commands.place(
    x=229.0,
    y=67.0,
    width=138.0,
    height=32.0
)

button_image_8 = PhotoImage(
    file=relative_to_assets('button_8.png'))
button_show_output = Button(
    image=button_image_8,
    borderwidth=0,
    highlightthickness=0,
    command=show_output,
    relief='flat'
)
button_show_output.place(
    x=371.0,
    y=68.0,
    width=88.0,
    height=30.0
)

button_image_9 = PhotoImage(
    file=relative_to_assets("button_9.png"))
button_show_select_result = Button(
    image=button_image_9,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_select_from(),
    relief="flat"
)
button_show_select_result.place(
    x=463.0,
    y=68.0,
    width=153.0,
    height=30.0
)

button_image_10 = PhotoImage(
    file=relative_to_assets("button_10.png"))
button_visual_query_editor = Button(
    image=button_image_10,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_visual_query_editor(),
    relief="flat"
)
button_visual_query_editor.place(
    x=620.0,
    y=68.0,
    width=222.0,
    height=30.0
)

image_image_13 = PhotoImage(
    file=relative_to_assets('image_13.png'))
image_13 = canvas.create_image(
    747.0,
    400.0,
    image=image_image_13
)

image_image_14 = PhotoImage(
    file=relative_to_assets('image_14.png'))
image_14 = canvas.create_image(
    745.0,
    400.0,
    image=image_image_14
)

entry_image_2 = PhotoImage(
    file=relative_to_assets('entry_2.png'))
entry_bg_2 = canvas.create_image(
    749.0,
    403.0,
    image=entry_image_2
)

input_code = Text(
    window,
    bd=0,
    bg='#D9D9F9',
    fg='#000716',
    highlightthickness=0,
    font='CourierNew',
    padx=15,
    pady=5,
    # width=1000,
    # height=566
)


output_info = Text(
    window,
    bd=0,
    bg='#D9D9F9',
    fg='#000716',
    highlightthickness=0,
    font='CourierNew',
    padx=15,
    pady=5,
    # width=1000,
    # height=566
)

show_table_detail_tree = ttk.Treeview()
show_select_from_tree = ttk.Treeview()

input_window = canvas.create_window(745.0, 400.0, window=input_code, width=1000, height=566)
output_window= canvas.create_window(745.0, 400.0, window=output_info, width=1000, height=566)
show_table_detail_window = canvas.create_window(745.0, 400.0, window=show_table_detail_tree, width=1000, height=566)
show_select_from_window = canvas.create_window(745.0, 400.0, window=show_select_from_tree, width=1000, height=566)
# visual_editor_window = canvas.create_window(745.0, 400.0, window=show_select_from_tree, width=1000, height=566)

tree_view = ttk.Treeview()

tree_view_window = canvas.create_window(
    117.0, 428.0,
    window=tree_view,
    width=205,
    height=538
)

def show_select_result(select_result):
    result = gc.show_select_result_from_select_from_sent_query(show_select_from_tree, select_result, output_info)
    if result:
        show_select_from()

def show_content_table(event):
    result = gc.show_select_result_from_tree_view_click(show_select_from_tree, tree_view, icons, output_info)
    if result:
        show_select_from()

def show_details_table(event):
    result = gc.show_details_table(show_table_detail_tree, tree_view, icons, output_info)
    if result:
        show_table_detail()

# tree_view.bind('<ButtonRelease-1>', show_details_table)
tree_view.bind('<Double-1>', show_content_table)
tree_view.bind('<Double-3>', show_details_table)


button_image_6 = PhotoImage(
    file=relative_to_assets('button_6.png'))
button_new_query = Button(
    image=button_image_6,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: gc.new_query(input_code),
    relief='flat'
)
button_new_query.place(
    x=22.0,
    y=11.0,
    width=192.0,
    height=40.0
)

button_image_5 = PhotoImage(
    file=relative_to_assets('button_5.png'))
button_save_query = Button(
    image=button_image_5,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: gc.save_query(input_code, output_info),
    relief='flat'
)
button_save_query.place(
    x=235.0,
    y=11.0,
    width=197.0,
    height=42.0
)

button_image_4 = PhotoImage(
    file=relative_to_assets('button_4.png'))
button_load_query = Button(
    image=button_image_4,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: gc.load_query(input_code, output_info),
    relief='flat'
)
button_load_query.place(
    x=450.0,
    y=14.0,
    width=192.0,
    height=35.0
)

input_code.insert(1.0, """CREATE DATABASE Jatekforgalmazas;
USE Jatekforgalmazas;

--Letrehozzuk a markak tablat
CREATE TABLE Markak (
    MarkaID INT PRIMARY KEY NOT NULL,
    Nev VARCHAR(100),
    AlapitasiDatum DATE,
);

/*
Letrehozzuk a termek tablat
*/
CREATE TABLE Termek (
    TermekID INT PRIMARY KEY,
    Nev VARCHAR(100),
    MarkaID INT FOREIGN KEY REFERENCES Markak (MarkaID),
    Tomeg FLOAT,
    GyartasiIdo DATETIME,
);

CREATE TABLE Uzletek (
    UzletID INT PRIMARY KEY,
    Nev VARCHAR(20),
);

CREATE TABLE TermekUzletben (
    TermekID INT FOREIGN KEY REFERENCES Termek (TermekID),
    UzletID INT FOREIGN KEY REFERENCES Uzletek (UzletID),
    TUID INT PRIMARY KEY,
);

CREATE INDEX myIndex ON Uzletek(Nev, UzletID);

INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (1, 'Lego', '1932-08-10');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (2, 'Playdoh', '1956-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (3, 'Hasbro', '1923-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (4, 'Mattel', '1945-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (5, 'Hot Wheels', '1968-01-01');
                  
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (1, 'Lego Set 1', 1, 1.2, '2023-01-01 10:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (2, 'Playdoh Set 1', 2, 0.5, '2023-01-02 11:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (3, 'Hasbro Game 1', 3, 2.3, '2023-01-03 12:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (4, 'Mattel Doll 1', 4, 0.7, '2023-01-04 13:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (5, 'Hot Wheels Car 1', 5, 0.1, '2023-01-05 14:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (6, 'Lego Set 2', 1, 1.3, '2023-01-06 15:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (7, 'Playdoh Set 2', 2, 0.6, '2023-01-07 16:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (8, 'Hasbro Game 2', 3, 2.5, '2023-01-08 17:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (9, 'Mattel Doll 2', 4, 0.8, '2023-01-09 18:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (10, 'Hot Wheels Car 2', 5, 0.2, '2023-01-10 19:00:00');

INSERT INTO Uzletek (UzletID, Nev) VALUES (1, 'Toy Store 1');
INSERT INTO Uzletek (UzletID, Nev) VALUES (2, 'Toy Store 2');
INSERT INTO Uzletek (UzletID, Nev) VALUES (3, 'Toy Store 3');
INSERT INTO Uzletek (UzletID, Nev) VALUES (4, 'Toy Store 4');
INSERT INTO Uzletek (UzletID, Nev) VALUES (5, 'Toy Store 5');

INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (1, 1, 1);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (2, 2, 2);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (3, 3, 3);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (4, 4, 4);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (5, 5, 5);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (6, 1, 6);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (7, 2, 7);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (8, 3, 8);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (9, 4, 9);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (10, 5, 10);
--DROP DATABASE Jatekforgalmazas;
""")

cl.refresh_current_database_and_tree_view(label_current_database, tree_view, icons)

delete_from_table_name = tk.StringVar()
insert_into_table_name = tk.StringVar()
delete_from_wheres = []

def setup_ui(root):
    # Create buttons
    btn_frame = tk.Frame(root)
    btn_frame.pack(side=tk.TOP, fill=tk.X)
    
    delete_btn = tk.Button(btn_frame, text="Delete from", command=create_delete_from_ui)
    delete_btn.pack(side=tk.LEFT, padx=10, pady=10)
    
    insert_btn = tk.Button(btn_frame, text="Insert into", command=create_insert_into_ui)
    insert_btn.pack(side=tk.LEFT, padx=10, pady=10)
    
    select_btn = tk.Button(btn_frame, text="Select from", command=create_select_from_ui)
    select_btn.pack(side=tk.LEFT, padx=10, pady=10)
    
    # Container for dynamic content
    global dynamic_frame
    dynamic_frame = tk.Frame(root)
    dynamic_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

def validate_numeric(P):
    if P.isdigit() or P == "":
        return True
    else:
        return False

def create_numeric_entry(parent):
    vcmd = (parent.register(validate_numeric), '%P')
    numeric_entry = tk.Entry(parent, validate='key', validatecommand=vcmd)
    return numeric_entry


def clear_dynamic_frame():
    for widget in dynamic_frame.winfo_children():
        widget.destroy()

def create_delete_from_ui():
    clear_dynamic_frame()

    def delete_from_table_name_update(event):
        table_name = delete_from_table_name.get()
        p_key = cl.get_table_primary_key(table_name)
        # for where in delete_from_wheres:
        #     where.delete(0, tk.END)
        #     where.insert(0, p_key)
        for widget in delete_where_frame.winfo_children():
            if isinstance(widget, tk.Entry) and widget.grid_info()['column'] == 2:
                widget.delete(0, tk.END)
                widget.insert(0, p_key)

    tk.Label(dynamic_frame, text="DELETE FROM").grid(row=0, column=0, padx=5, pady=5)
    
    delete_table_combobox = ttk.Combobox(dynamic_frame, textvariable=delete_from_table_name)
    delete_table_combobox.grid(row=0, column=1, padx=5, pady=5)
    delete_table_combobox['values'] = cl.get_database_tables()[1]
    delete_table_combobox.bind("<<ComboboxSelected>>", delete_from_table_name_update)

    tk.Label(dynamic_frame, text="WHERE").grid(row=1, column=0, padx=5, pady=5)
    
    delete_where_frame = tk.Frame(dynamic_frame)
    delete_where_frame.grid(row=1, column=1, padx=5, pady=5)
    
    add_condition_row(delete_where_frame)
    
    add_condition_btn = tk.Button(dynamic_frame, text="+ condition", command=lambda: add_condition_row(delete_where_frame))
    add_condition_btn.grid(row=2, column=1, padx=5, pady=5)
    
    remove_condition_btn = tk.Button(dynamic_frame, text="- condition", command=lambda: remove_condition_row(delete_where_frame))
    remove_condition_btn.grid(row=3, column=1, padx=5, pady=5)
    
    generate_delete_btn = tk.Button(dynamic_frame, text="Generate DELETE Command", command=lambda: generate_delete_command(delete_where_frame))
    generate_delete_btn.grid(row=4, column=1, padx=5, pady=5)
    run_delete_btn = tk.Button(dynamic_frame, text="Run DELETE Command", command=lambda: run_delete_command(delete_where_frame))
    run_delete_btn.grid(row=5, column=1, padx=5, pady=5)

def add_condition_row(frame):
    row = len(frame.winfo_children()) // 4
    if row > 8:
        return
    tk.Label(frame, text="").grid(row=row, column=1, padx=5, pady=5)
    
    condition_table_entry = tk.Entry(frame)
    delete_from_wheres.append(condition_table_entry)
    table_name = delete_from_table_name.get()
    p_key = cl.get_table_primary_key(table_name)
    if p_key:
        condition_table_entry.insert(0, p_key)
    condition_table_entry.grid(row=row, column=2, padx=5, pady=5)
    
    condition_operator_combobox = ttk.Combobox(frame)
    condition_operator_combobox.grid(row=row, column=3, padx=5, pady=5)
    condition_operator_combobox['values'] = list(operators.keys())
    
    condition_entry = create_numeric_entry(frame)
    condition_entry.grid(row=row, column=4, padx=5, pady=5)
    if row > 0:
        tk.Label(frame, text="AND").grid(row=row - 1, column=5, padx=5, pady=5)

def remove_condition_row(delete_where_frame):
    row = delete_where_frame.winfo_children()[-4].grid_info()['row']
    if row < 1:
        return
    delete_where_frame.winfo_children()[-1].destroy()
    delete_where_frame.winfo_children()[-1].destroy()
    delete_where_frame.winfo_children()[-1].destroy()
    delete_where_frame.winfo_children()[-1].destroy()
    row = len(delete_where_frame.winfo_children()) // 4
    if row > 0:
        delete_where_frame.winfo_children()[-1].destroy()

def build_delete_command(delete_where_frame):
    conditions = []
    row_count = len(delete_where_frame.grid_slaves(column=2))
    for row in range(row_count):
        field = delete_where_frame.grid_slaves(row=row, column=2)[0].get()
        operator = delete_where_frame.grid_slaves(row=row, column=3)[0].get()
        value = delete_where_frame.grid_slaves(row=row, column=4)[0].get()
        if field and operator and value:
            conditions.append(f"{field} {operator} {value}")
    
    where_clause = " AND ".join(conditions)
    return f"DELETE FROM {delete_from_table_name.get()} WHERE {where_clause};"

def generate_delete_command(delete_where_frame):
    if not delete_from_table_name.get():
        messagebox.showwarning("Warning", "Please select a table.")
        return
    delete_command = build_delete_command(delete_where_frame)
    print(delete_command)
    gc.concat_output(output_info, f'Generated delete query:\n{delete_command}')

def run_delete_command(delete_where_frame):
    if not delete_from_table_name.get():
        messagebox.showwarning("Warning", "Please select a table.")
        return
    delete_command = build_delete_command(delete_where_frame)
    print(delete_command)
    gc.concat_output(output_info, f'Running delete query:\n{delete_command}')
    send_query(delete_command)


def create_insert_into_ui():
    clear_dynamic_frame()

    def insert_into_table_name_update(insert_fields_frame):
        table_name = insert_into_table_name.get()
        if not table_name:
            return
        table_attributes = cl.get_table_attributes_names(table_name)
        if table_attributes[0]:
            return
        fields = table_attributes[1]
        for child in insert_fields_frame.winfo_children():
            if isinstance(child, ttk.Combobox):
                ic('bele')
                child['values'] = fields

    tk.Label(dynamic_frame, text="INSERT INTO").grid(row=0, column=0, padx=5, pady=5)
    
    insert_fields_frame = tk.Frame(dynamic_frame)
    insert_fields_frame.grid(row=0, column=3, padx=5, pady=5)
    
    insert_table_combobox = ttk.Combobox(dynamic_frame, textvariable=insert_into_table_name)
    insert_table_combobox['values'] = cl.get_database_tables()[1]
    insert_table_combobox.bind("<<ComboboxSelected>>", lambda event: insert_into_table_name_update(insert_fields_frame))
    insert_table_combobox.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(dynamic_frame, text="(").grid(row=0, column=2, padx=5, pady=5)
    
    
    tk.Label(dynamic_frame, text=") VALUES (").grid(row=0, column=4, padx=5, pady=5)
    
    insert_values_frame = tk.Frame(dynamic_frame)
    insert_values_frame.grid(row=0, column=5, padx=5, pady=5)
    
    tk.Label(dynamic_frame, text=")").grid(row=0, column=6, padx=5, pady=5)
    
    add_insert_field_row(insert_fields_frame, insert_values_frame, insert_into_table_name_update)
    
    add_insert_field_btn = tk.Button(dynamic_frame, text="+ attribute", command=lambda: add_insert_field_row(insert_fields_frame, insert_values_frame, insert_into_table_name_update))
    add_insert_field_btn.grid(row=1, column=3, padx=5, pady=5)
    
    remove_insert_field_btn = tk.Button(dynamic_frame, text="- attribute", command=lambda: remove_insert_field_row(insert_fields_frame, insert_values_frame))
    remove_insert_field_btn.grid(row=2, column=3, padx=5, pady=5)
    
    generate_insert_btn = tk.Button(dynamic_frame, text="Generate INSERT Command", command=lambda: generate_insert_command(insert_into_table_name, insert_fields_frame, insert_values_frame))
    generate_insert_btn.grid(row=3, column=3, padx=5, pady=5)
    run_delete_btn = tk.Button(dynamic_frame, text="Run INSERT Command", command=lambda: run_insert_command(insert_into_table_name, insert_fields_frame, insert_values_frame))
    run_delete_btn.grid(row=4, column=3, padx=5, pady=5)

def add_insert_field_row(insert_fields_frame, insert_values_frame, insert_into_table_name_update):
    row = len(insert_fields_frame.winfo_children())
    field_combobox = ttk.Combobox(insert_fields_frame)
    field_combobox.grid(row=row, column=0, padx=5, pady=5)
    
    value_entry = tk.Entry(insert_values_frame)
    value_entry.grid(row=row, column=0, padx=5, pady=5)
    insert_into_table_name_update(insert_fields_frame)

def remove_insert_field_row(insert_fields_frame, insert_values_frame):
    if insert_fields_frame.winfo_children() and insert_fields_frame.winfo_children()[-1].grid_info()['row'] >= 1:
        insert_fields_frame.winfo_children()[-1].destroy()
        insert_values_frame.winfo_children()[-1].destroy()

def build_insert_command(insert_into_table_name, insert_fields_frame, insert_values_frame):
    selected_table = insert_into_table_name.get()
    if not selected_table:
        messagebox.showwarning("Warning", "Please select a table.")
        return
    
    fields_selected = []
    values = []
    for row in range(len(insert_fields_frame.winfo_children())):
        field = insert_fields_frame.grid_slaves(row=row, column=0)[0].get()
        value = insert_values_frame.grid_slaves(row=row, column=0)[0].get()
        if field and value:
            fields_selected.append(field)
            values.append(f"{value}")
    
    return f"INSERT INTO {selected_table} ({', '.join(fields_selected)}) VALUES ({', '.join(values)});"

def generate_insert_command(insert_table_combobox, insert_fields_frame, insert_values_frame):
    insert_command = build_insert_command(insert_table_combobox, insert_fields_frame, insert_values_frame)
    print(insert_command)
    gc.concat_output(output_info, f'Generated insert query:\n{insert_command}')

def run_insert_command(insert_table_combobox, insert_fields_frame, insert_values_frame):
    insert_command = build_insert_command(insert_table_combobox, insert_fields_frame, insert_values_frame)
    print(insert_command)
    gc.concat_output(output_info, f'Running delete query:\n{insert_command}')
    send_query(insert_command)

def create_select_from_ui():
    clear_dynamic_frame()

    def create_select_table_name_update(event):
        table_name = select_table_combobox.get()
        if not table_name:
            return
        table_attributes = cl.get_table_attributes_names(table_name)
        if table_attributes[0]:
            return
        fields = table_attributes[1]
        for child in select_fields_frame.winfo_children():
            if isinstance(child, ttk.Combobox):
                child['values'] = fields

    tk.Label(dynamic_frame, text="SELECT").grid(row=0, column=0, padx=5, pady=5)
    
    select_fields_frame = tk.Frame(dynamic_frame)
    select_fields_frame.grid(row=0, column=1, padx=5, pady=5)
    
    add_select_field_row(select_fields_frame)
    
    tk.Label(dynamic_frame, text="FROM").grid(row=1, column=0, padx=5, pady=5)
    
    select_table_combobox = ttk.Combobox(dynamic_frame)
    select_table_combobox['values'] = cl.get_database_tables()[1]
    select_table_combobox.bind("<<ComboboxSelected>>", create_select_table_name_update)
    select_table_combobox.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(dynamic_frame, text="WHERE").grid(row=2, column=0, padx=5, pady=5)
    
    select_where_frame = tk.Frame(dynamic_frame)
    select_where_frame.grid(row=2, column=1, padx=5, pady=5)
    
    add_condition_row(select_where_frame)
    
    add_condition_btn = tk.Button(dynamic_frame, text="+ condition", command=lambda: add_condition_row(select_where_frame))
    add_condition_btn.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(dynamic_frame, text="JOIN").grid(row=4, column=0, padx=5, pady=5)
    
    select_join_frame = tk.Frame(dynamic_frame)
    select_join_frame.grid(row=4, column=1, padx=5, pady=5)
    
    add_join_row(select_join_frame)
    
    add_join_btn = tk.Button(dynamic_frame, text="+ join", command=lambda: add_join_row(select_join_frame))
    add_join_btn.grid(row=5, column=1, padx=5, pady=5)
    
    generate_select_btn = tk.Button(dynamic_frame, text="Generate SELECT Command", command=lambda: generate_select_command(select_fields_frame, select_table_combobox, select_where_frame, select_join_frame))
    generate_select_btn.grid(row=6, column=1, padx=5, pady=5)

def add_select_field_row(select_fields_frame):
    row = len(select_fields_frame.winfo_children())
    field_combobox = ttk.Combobox(select_fields_frame)
    field_combobox.grid(row=row, column=0, padx=5, pady=5)

def add_join_row(select_join_frame):
    row = len(select_join_frame.winfo_children()) // 4

    table_combobox = ttk.Combobox(select_join_frame)
    table_combobox['values'] = cl.get_database_tables()[1]
    table_combobox.grid(row=row, column=0, padx=5, pady=5)
    table_combobox.bind("<<ComboboxSelected>>", lambda event: update_join_fields(select_join_frame, table_combobox, row))

    entry_as = tk.Entry(select_join_frame)
    entry_as.grid(row=row, column=1, padx=5, pady=5)

    tk.Label(select_join_frame, text="ON").grid(row=row, column=2, padx=5, pady=5)

    field_combobox1 = ttk.Combobox(select_join_frame)

    field_combobox1.grid(row=row, column=3, padx=5, pady=5)

    field_combobox2 = ttk.Combobox(select_join_frame)
    field_combobox2.grid(row=row, column=4, padx=5, pady=5)

def update_join_fields(select_join_frame, table_combobox, row):
    table_name = table_combobox.get()
    table_attributes = cl.get_table_attributes_names(table_name)
    if table_attributes[0]:
        return
    fields = table_attributes[1]
    select_join_frame.grid_slaves(row=row, column=3)[0]['values'] = fields
    select_join_frame.grid_slaves(row=row, column=4)[0]['values'] = fields

def generate_select_command(select_fields_frame, select_table_combobox, select_where_frame, select_join_frame):
    fields = [select_fields_frame.grid_slaves(row=row, column=0)[0].get() for row in range(len(select_fields_frame.winfo_ren())) if select_fields_frame.grid_slaves(row=row, column=0)[0].get()]
    
    selected_table = select_table_combobox.get()
    if not selected_table:
        messagebox.showwarning("Warning", "Please select a table.")
        return
    
    conditions = []
    for row in range(len(select_where_frame.winfo_children()) // 4):
        field = select_where_frame.grid_slaves(row=row, column=2)[0].get()
        operator = select_where_frame.grid_slaves(row=row, column=3)[0].get()
        value = select_where_frame.grid_slaves(row=row, column=4)[0].get()
        if field and operator and value:
            conditions.append(f"{field} {operator} {value}")
    
    joins = []
    for row in range(len(select_join_frame.winfo_children()) // 5):
        table = select_join_frame.grid_slaves(row=row, column=0)[0].get()
        alias = select_join_frame.grid_slaves(row=row, column=1)[0].get()
        field1 = select_join_frame.grid_slaves(row=row, column=3)[0].get()
        field2 = select_join_frame.grid_slaves(row=row, column=4)[0].get()
        if table and field1 and field2:
            joins.append(f"INNER JOIN {table} AS {alias} ON {field1} = {field2}")
    
    where_clause = " AND ".join(conditions)
    join_clause = " ".join(joins)
    
    select_command = f"SELECT {', '.join(fields)} FROM {selected_table} {join_clause} WHERE {where_clause};"
    print(select_command)
    gc.concat_output(output_info, f'Generated select query:\n{select_command}')



tables = ["customers", "products", "orders"]
fields = ["Name", "Age", "EmailAddress", "ProductID", "CategoryID", "OrderID", "Price"]
operators = {
    '=' : '$eq',
    '<' : '$lt',
    '>' : '$gt',
    '<>' : '$ne',
    '!=' : '$ne',
    '<=' : '$lte',
    '>=' : '$gte',
    'not' : '$not'
}

visual_editor_frame = tk.Frame(window)

visual_editor_window = canvas.create_window(745.0, 400.0, window=visual_editor_frame, width=1000, height=566)

setup_ui(visual_editor_frame)

# show_input()
show_visual_query_editor()
window.resizable(False, False)
window.mainloop()