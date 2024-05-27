from tkinter import Text, messagebox, filedialog
import tkinter as tk

def update_current_database(label, new_database_name):
    label.config(text = new_database_name)

def update_tree_view(tree_view, tree, icons):
    tree_view.delete(*tree_view.get_children())
    # print(icons)
    for database, tables in tree.items():
        node_database = tree_view.insert(
            "",
            tk.END,
            text=database,
            values=('850 bytes', '18:30'),
            image = icons['database']
            # image = tk.PhotoImage(file='database_icon.png')
        )
        for table in tables:
            tree_view.insert(
                node_database,
                tk.END,
                text=table,
                values=('850 bytes', '18:30'),
                image = icons['table'],
                # image = tk.PhotoImage(file='table_icon.png')
            )

def refresh_current_database_and_tree_view(label, new_fatabase_name, tree_view, tree):
    update_current_database(label, new_fatabase_name)
    update_tree_view(tree_view, tree)

def concat_output(output, line):
    line = line + '\n'
    output.insert('end', line)

def new_query(input_code):
    confirm = messagebox.askyesno(
        'Delete confirmation',
        'Are you sure?\nDo you want to delete the content of the current query?')
    if confirm:
        input_code.delete('1.0', 'end')

def save_query(input_code, output):
    file_path = filedialog.asksaveasfilename(defaultextension='.txt', filetypes=[('Text files', '*.txt'), ('All files', '*.*')])
    if file_path:
        try:
            with open(file_path, 'w') as file:
                text_content = input_code.get('1.0', tk.END)
                file.write(text_content)
            concat_output(output, f'The query has been succesfully saved in this file: {file_path}')
        except Exception as e:
            concat_output(output, f'An error occured durin saving query: {str(e)}')

def load_query(input_code, output):
    file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file_path:
        try:
            with open(file_path, "r") as file:
                text_content = file.read()
            input_code.delete('1.0', 'end')
            input_code.insert('1.0', text_content)
        except Exception as e:
            concat_output(output, f'An error occured during loading query: {str(e)}')