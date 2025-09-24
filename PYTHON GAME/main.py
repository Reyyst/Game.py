from libs import welcome_message, exit_program
from games import cuypy
from tools import warung

def options():
    user_option = input(f'menu programnya:\n1. AluGame\n2. Warung Mini\n3. Keluar\n\nSilahkan Pilih: ')
    if user_option == "1":
        cuypy.start()
    elif user_option == "2":
        warung.start()
    elif user_option =="3":
        exit_program()
    else:
        print('hanya boleh pilih yang tersedia!')

def main():
    welcome_message()
    options()

if __name__ == '__main__':
    main()
