import hashlib
from hashlib import *
from termcolor import colored 
print(colored(r"               _   _            _       _____           _     " , "red"))
print(colored(r"              | | | | __ _  ___| |__   |_   _|__   ___ | |___" , "red"))
print(colored(r"              | |_| |/ _` |/ __| '_ \    | |/ _ \ / _ \| / __|" , "cyan"))
print(colored(r"              | |_| | (_| | (__| | | |   | | (_) | (_) | \__ \ " , "cyan"))
print(colored(r"              |_| |_|\__,_|\___|_| |_|   |_|\___/ \___/|_|___/" , "red"))
print(" =============================================================================================")
print(colored("|   Hach Comparision[1] , Hash length[2] , Hach type[3] , Md5 Hashing[4] , MD5 Cracking[5]    |" , "red"))
print(" =============================================================================================")
def main_func():
        choose = input(colored("Choose an option :" , "magenta"))
        if choose == '1':
                print(colored("--Hach Comparision--" , "cyan"))
                hach1 = input("Enter the hach[1] :").strip()
                hach2 = input("enter the hach[2] :").strip()
                if hach1 == hach2 :
                        print(colored("[+] Matched" , "green"))
                else:
                        print(colored("[-] Misfit" , "red"))

        elif choose == '2':
                print(colored("--Hash length--" , "cyan"))
                length = input("Enter the hach :")
                print("The hash length is : " , len(length))

        elif choose == '3':
                print(colored("--Hash Checker--" , "cyan"))
                hach = input("Enter the hach : ")
                length = len(hach)
                if length == 32 :
                        print(colored("The hash type is [Md5]", "blue"))
                elif length == 40 :
                        print(colored("The hash type is [SHA1]", "blue"))
                elif length == 56 :
                        print(colored("The hash type is [SHA224]", "blue"))
                elif length == 64 : 
                        print(colored("The hash type is [SHA256]", "blue"))
                elif length == 96 :
                        print(colored("The hash type is [SHA-384]", "blue")) 
                elif length == 128 :
                        print(colored("The hash type is [SHA-512]", "blue"))
                elif length == 128 :
                        print(colored("The hash type is [SHA-512]", "blue"))
                else :
                        print(colored("Oops unknown hash" , "red"))
                        
        elif choose == '4':
                print(colored("--MD5 Hasing--", "cyan"))
                word = input("Enter your text : ") 
                md5 = hashlib.md5(word.encode()).hexdigest()
                print(colored(f"The result is : {md5}" , "blue"))
        elif choose == '5':
                print(colored("--Hash Cracking--", "blue"))
                hach = input("Enter the hash : ")
                file = input("Enter the wordlist Name/Path : ")
                with open(file , mode='r') as f :
                        for line in f :
                                line = line.strip()
                                do = hashlib.md5(line.encode()).hexdigest()
                                if  do == hach :
                                        print(colored("[+] Password Found :" +line , "blue")) 
        else:
                print(colored("invalid input !" , "red"))
main_func()
while True :
        option = str(input("Do another operation y/n :"))
        if option.lower().strip() == "y":
                main_func()
        else:
                print("Goodbye")
                exit()

