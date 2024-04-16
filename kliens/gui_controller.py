from tkinter import Text
import tkinter as tk

def update_current_database(label, new_database_name):
    label.config(text = new_database_name)

def update_tree_view(tree_view, tree):
    print(tree)
    tree_view.delete(*tree_view.get_children())
    for database, tables in tree.items():
        node_database = tree_view.insert("", tk.END, text=database)
        for table in tables:
            tree_view.insert(node_database, tk.END, text=table)

def refresh_current_database_and_tree_view(label, new_fatabase_name, tree_view, tree):
    update_current_database(label, new_fatabase_name)
    update_tree_view(tree_view, tree)

def concat_output(output, line):
    # print('Concating line: ', line)
    line = line + '\n'
    output.insert('end', line)