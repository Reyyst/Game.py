import random
import main

def start():
    while True:
        bentuk_goa = "|_|"
        Alucard_position = random.randint(1, 4)

        goa_kosong = [bentuk_goa]*4
        alucard_bentuk = ":>"
        goa = goa_kosong.copy()
        goa[Alucard_position-1] = alucard_bentuk
        goa_kosong = ' '.join(map(str,goa_kosong))
        res = ' '.join(map(str,goa))
        print(f'Perhatikan goa dibawah ini!\n{goa_kosong}')

        pilihan_user = int(input("Menurut kamu di goa nomor berapa Alucard berada? [1/2/3/4]: "))
        while pilihan_user >= 5:
            pilihan_user = int(input("woi! pilihannya 1,2,3,4 gimana si lu?! Ayo pilih yang bener: "))
            
        print(f"Pilihan kamu adalah goa nomor {pilihan_user}")

        if pilihan_user == Alucard_position:
                print(f'CONGRATS!! Alucard ada di Goa nomor {Alucard_position} dan \npilihan kamu bener!!\n{res}')
        else:
                print(f'YAH!! Salah Bro! T_ pilihanmu goa nomor {pilihan_user}, sedangkan Alucard lagi nongkrong di goa nomor {Alucard_position}\n{res}')
        
        play_again = input("\n\napakah ingin melanjutkan game nya lagi?[y/n]: ")
        if play_again == "n":
            main.options()
    
if __name__ == '__main__':
    start()