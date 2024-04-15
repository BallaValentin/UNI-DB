from tkinter import Text

def update_current_database(label, new_databas_name):
    label.config(text = new_databas_name)

def concat_output(output, line):
    # print('Concating line: ', line)
    line = line + '\n'
    output.insert('end', line)