import main
import libs

def start():
    while True:
        main_lagi = input("Kembali ke menu utama?[y/n]: ")
        
        if main_lagi == "y":
            main.options()
        else:
            libs.exit_program()
    
if __name__ == '__main__':
    start()