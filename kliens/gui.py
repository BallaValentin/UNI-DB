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
    346.0,
    83.0,
    image=image_image_12
)

def show_input():
    canvas.itemconfig(input_window, state='normal')
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='hidden')

def show_output():
    canvas.itemconfig(output_window, state='normal')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='hidden')

def show_table_detail():
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='normal')
    canvas.itemconfig(show_select_from_window, state='hidden')

def show_select_from():
    canvas.itemconfig(output_window, state='hidden')
    canvas.itemconfig(input_window, state='hidden')
    canvas.itemconfig(show_table_detail_window, state='hidden')
    canvas.itemconfig(show_select_from_window, state='normal')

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

show_input()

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

window.resizable(False, False)
window.mainloop()