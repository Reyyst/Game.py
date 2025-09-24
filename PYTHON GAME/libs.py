import socket
PC_Name = socket.gethostname()
from time import sleep

def welcome_message():
    style = "*" * (len(PC_Name) + 6)
    print(style)
    print(f"** {PC_Name} **")
    print(style)
    
def exit_program():
    print('Program Akan Dihentikan!')
    sleep(1)
    print('3')
    sleep(1)
    print('2')
    sleep(1)
    print('1')
    sleep(1)
    print('Program Berhasil Dihentikan')
    
if __name__ == '__main__':
    welcome_message()
    exit_program()