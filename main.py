import FreeSimpleGUI as pg
import os
import agenda_function

if os.path.exists('agenda.txt'):
    my_agenda = agenda_function.open_agenda()
else:
    agenda_function.make_agenda()
    my_agenda = agenda_function.open_agenda()

# Element
label_input = pg.Text("Input New Agenda: ")
label_register = pg.Text("My Agenda's: ")
box_input = pg.InputText(key="key_box_input", size=(40,1))
button_add = pg.Button("Add", key="key_add", size=(6,1))
button_delete = pg.Button("Delete", key="key_delete", size=(6,1))
button_exit = pg.Button("Exit", key="key_exit", size=(6,1))
list_agenda = pg.Listbox(values=my_agenda, key="key_list_agenda", size=(60,10))


# Window
window = pg.Window("MY AGENDA",
                   layout=[[label_input], [box_input,button_add,button_delete,button_exit],
                           [label_register], [list_agenda]],
                   size=(1000,600),
                   font=("Helvetica", 20))

while True:
    event, data = window.read()

    match event:
        case "key_add":
            # add agenda
            new_agenda = data["key_box_input"]
            my_agenda.append(new_agenda + '\n')
            window['key_list_agenda'].update(values=my_agenda)
        case "key_delete":
            # delete agenda
            delete_agenda = data["key_list_agenda"][0]
            my_agenda.remove(delete_agenda)
            window['key_list_agenda'].update(values=my_agenda)
        case "key_exit":
            # exit
            agenda_function.save_agenda(my_agenda=my_agenda)
            break
        case pg.WINDOW_CLOSED:
            agenda_function.save_agenda(my_agenda=my_agenda)
            break

window.close()