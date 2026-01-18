def open_agenda(filepath = 'agenda.txt'):
    with open(filepath, "r") as file:
        my_agenda = file.readlines()
    return my_agenda

def make_agenda(filepath = 'agenda.txt'):
    with open(filepath, "w") as file:
        file.writelines([])

def save_agenda(filepath = 'agenda.txt', my_agenda = []):
    with open(filepath, "w") as file:
        file.writelines(my_agenda)