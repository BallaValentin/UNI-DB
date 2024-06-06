from tkinter import Text, messagebox, filedialog
import tkinter as tk
import client as cl
from icecream import ic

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
    file_path = filedialog.asksaveasfilename(defaultextension='.sql', filetypes=[('SQL files', '*.sql'), ('All files', '*.*')])
    if file_path:
        try:
            with open(file_path, 'w') as file:
                text_content = input_code.get('1.0', tk.END)
                file.write(text_content)
            concat_output(output, f'The query has been successfully saved in this file: {file_path}')
        except Exception as e:
            concat_output(output, f'An error occurred during saving query: {str(e)}')

def load_query(input_code, output):
    file_path = filedialog.askopenfilename(filetypes=[("SQL files", "*.sql"), ("All files", "*.*")])
    if file_path:
        try:
            with open(file_path, "r") as file:
                text_content = file.read()
            input_code.delete('1.0', 'end')
            input_code.insert('1.0', text_content)
        except Exception as e:
            concat_output(output, f'An error occurred during loading query: {str(e)}')

def show_details_table(show_table_detail_tree, tree_view, icons, output_info):
    curItem = tree_view.focus()
    selectedItem = tree_view.item(curItem)
    
    if str(selectedItem['image'][0]) == str(icons['table']):
        print('It is a table')
        print('Getting:', selectedItem['text'])
        table_attributes = cl.get_table_attributes(selectedItem['text'])
        
        if table_attributes[0]:
            concat_output(output_info, table_attributes[1])
            return
        
        table_attributes = table_attributes[1]
        
        if len(table_attributes):
            ic(table_attributes)
            
            show_table_detail_tree.delete(*show_table_detail_tree.get_children())
            
            table_attr_names = list(table_attributes[0][1][1].keys())
            show_table_detail_tree['columns'] = table_attr_names
            
            show_table_detail_tree.column('#0', width=0)
            show_table_detail_tree.heading('#0', text=f'{selectedItem['text']} table details')
            
            for att in table_attr_names:
                show_table_detail_tree.column(att, width=0)
                show_table_detail_tree.heading(att, text=att)

            ic(len(table_attr_names))
            for attr_name, (status, attr_info) in table_attributes:
                if status:
                    concat_output(output_info, attr_info)
                else:
                    values = [attr_info[key] for key in table_attr_names]
                    show_table_detail_tree.insert('', 'end', text=attr_name, values=values)
                    
            return 1
        else:
            print('Error in detailing the table')
            return 0
        
    if str(selectedItem['image'][0]) == str(icons['database']):
        print('it is a database')

def show_select_result_from_tree_view_click(show_select_from_tree, tree_view, icons, output_info):
    curItem = tree_view.focus()
    selectedItem = tree_view.item(curItem)
    
    if not ( str(selectedItem['image'][0]) == str(icons['table']) ):
        return 0
    print('It is a table')
    print('Getting:', selectedItem['text'])
    select_result = cl.get_select_from(selectedItem['text'])
    select_result = select_result[0]
    if select_result[0] != 200:
        concat_output(output_info, "No results to display.")
        return 0
    select_result = select_result[1]
    ic(select_result)
    
    table_info = select_result[0]
    ic(table_info)
    table_name = list(table_info.keys())[0]
    ic(table_name)

    primary_key = ''

    for attr_name, alias in table_info[table_name].items():
        if(alias == '_id'):
            primary_key = attr_name
            table_info[table_name][attr_name] = attr_name
            break
    ic(table_info)

    data_rows = select_result[1]
    ic(data_rows)

    show_select_from_tree.delete(*show_select_from_tree.get_children())

    column_names = list(table_info[table_name].values())
    ic(column_names)
    show_select_from_tree['columns'] = column_names

    show_select_from_tree.column('#0', width=0)
    show_select_from_tree.heading('#0', text=f'{table_name} table content')

    for column_name in column_names:
        show_select_from_tree.column(column_name, width=0)
        show_select_from_tree.heading(column_name, text=table_info[table_name][column_name])

    for i, row in enumerate(data_rows[table_name]):
        values = [row[column_name] for column_name in column_names]
        show_select_from_tree.insert('', 'end', text=f'[{i}] <---> [{primary_key}]', values=values)

    return 1

def show_select_result_from_select_from_query(show_select_from_tree, select_result, output_info):
    # select_result = select_result[0]
    ic('INIT', select_result)
    if select_result[0] != 200:
        concat_output(output_info, "No results to display.")
        return 0
    select_result = select_result[1]
    ic(select_result)
    table_info = select_result[0][0]
    ic(table_info)
    table_name = list(table_info.keys())[0]
    ic(table_name)

    primary_key = ''

    for attr_name, alias in table_info[table_name].items():
        if(alias == '_id'):
            primary_key = attr_name
            table_info[table_name][attr_name] = attr_name
            break
    ic(table_info)

    data_rows = select_result[1]
    ic(data_rows)

    show_select_from_tree.delete(*show_select_from_tree.get_children())

    column_names = list(table_info[table_name].values())
    ic(column_names)
    show_select_from_tree['columns'] = column_names

    show_select_from_tree.column('#0', width=0)
    show_select_from_tree.heading('#0', text=f'{table_name} table content')

    for column_name in column_names:
        show_select_from_tree.column(column_name, width=0)
        show_select_from_tree.heading(column_name, text=table_info[table_name][column_name])

    for i, row in enumerate(data_rows[table_name]):
        values = [row[column_name] for column_name in column_names]
        show_select_from_tree.insert('', 'end', text=f'[{i}] <---> [{primary_key}]', values=values)

    return 1

def show_select_result(select_result, show_select_from_tree, output_info):
    ic(select_result)
    table_info = select_result[0]
    table_name = list(table_info.keys())[0]
    ic(table_name)

    primary_key = ''

    for attr_name, alias in table_info[table_name].items():
        if(alias == '_id'):
            primary_key = attr_name
            table_info[table_name][attr_name] = attr_name
            break
    ic(table_info)

    data_rows = select_result[1]
    ic(data_rows)

    show_select_from_tree.delete(*show_select_from_tree.get_children())

    column_names_alias = sorted(list(table_info[table_name].values()))
    column_names_real = sorted(list(table_info[table_name].keys()))
    ic(column_names_alias)
    ic(column_names_real)
    show_select_from_tree['columns'] = column_names_alias

    show_select_from_tree.column('#0', width=0)
    show_select_from_tree.heading('#0', text=f'{table_name} table content')

    for real, alias in zip(column_names_real, column_names_alias):
        show_select_from_tree.column(alias, width=0)
        show_select_from_tree.heading(alias, text=table_info[table_name][real.upper()])

    for i, row in enumerate(data_rows[table_name]):
        values = [row[column_name.upper()] for column_name in column_names_real]
        show_select_from_tree.insert('', 'end', text=f'[{i}] <---> [{primary_key}]', values=values)

    concat_output(output_info, "Select result displayed.")
    return 1