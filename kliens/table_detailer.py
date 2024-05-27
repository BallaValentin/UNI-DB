import tkinter as tk
from tkinter import ttk

class TableDetailer:
    def __init__(self, table_details):
        self.window = tk.Tk()
        # self.window.geometry('1280x720')
        self.window.configure(bg='#808DB8')
        self.window.title('Table Detailer')

        self.tree = ttk.Treeview(self.window)
        self.tree['columns'] = ('type', 'value')
        self.tree.column('type', width=100)
        self.tree.heading('type', text='Type')
        self.tree.heading('value', text='Value')
        
        # Példa adatok
        example_data = {
            'MARKAID': 1,
            'NEV': 'Toyota',
            'ALAPITASIDATUM': '1937-08-28'
        }

        # Táblázat feltöltése
        for item in table_details:
            value = example_data.get(item, 'N/A')  # Példa adat lekérése
            t = type(value).__name__
            self.tree.insert('', 'end', text=item, values=(t, value))

        self.tree.pack(expand=True, fill='both')
        
        self.window.mainloop()

# # Példa table_details
# table_details = ['MARKAID', 'NEV', 'ALAPITASIDATUM']

# # Osztály példányosítása és megjelenítése
# table_detailer = TableDetailer(table_details)
