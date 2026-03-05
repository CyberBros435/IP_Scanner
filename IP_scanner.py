#!/usr/bin/env python3
import os
import shutil as s
from colorama import Fore, Style
import time as t
import socket as socket


class IPv4Hack:

    def __init__(self):
        print(
            f"""{Fore.MAGENTA}
    :: ::::::   .::  ::::::::           ::
    :: ::  ::  ..::..   ::              ::
    :: ::::::    ::     ::   OOO   OOO  ::
    :: ::    \/  ::     ::  (   ) (   ) ::...{Style.RESET_ALL}
              """
        )
        self.choosescan = None

    def menu(self):
        self.allmenuoptions = ["Get Your IPv4", "Scan IPv4", "Hostname to IPv4", "Exit"]
        for i, q in enumerate(self.allmenuoptions, start=1):
            print(f"[ {i} ] {Fore.GREEN}{q}{Style.RESET_ALL}")

    def choosemenuoption(self):
        self.choose = input(
            f"\n\n\t[ + ] {Fore.GREEN}Select Option {Style.RESET_ALL}: "
        )
        try:
            if self.choose.isdigit():
                self.choose = int(self.choose)
                return self.choose
            else:
                raise ValueError(
                    f"{Fore.RED}Invalid input type Error!!!{Style.RESET_ALL}"
                )
        except Exception as error:
            print(f"Error : {error}")

    def getipv4(self):
        print(
            f""" 
    
          .-.
        .'   `.          -----------------------------------------------
        :g g   :                {Fore.GREEN}GHOST - TRACKER - IP ADDRESS{Style.RESET_ALL}
        : o    `.                   {Fore.GREEN}@CODE BY Mudasir zia{Style.RESET_ALL}
       :         ``.     -----------------------------------------------
      :             `.
     :  :         .   `.
     :   :          ` . `.
      `.. :            `. ``;
         `:;             `:'
            :              `.
             `.              `.     .
               `'`'`'`---..,___`;.-'

              
              """
        )
        self.get = socket.gethostname()
        self.getip = socket.gethostbyname(self.get)
        return self.getip

    def cmdInterface(self):
        print(
            f"""{Fore.MAGENTA}
=========================
  ...   ::      ::   ...
.       :: \  / ::   .  . 
.       ::  \/  ::   .  .
  ...   ::      ::   ...
=========================
              {Style.RESET_ALL}"""
        )

    def scanoptions(self):
        self.scanningoptions = ["ping", "tracert", "ipconfig", "exit"]
        print(
            f""" {Fore.GREEN}
    ::::::   :::::  |::::|:    ::     ::     ::  ::::::         ::::                   
    ::      ::      |:   |:    :: \   ::     ::  ::  ::        /  ::                 
    ::::::  ::      |:...|:    ::  \  ::     ::  ::::::       /...::                   
        ::  ::      |:   |:    ::   \ ::     ::  ::     \  /      ::     
    ::::::   :::::  |:   |:    ::    \::     ::  ::      \/       ::{Style.RESET_ALL}
              """
        )
        for p, q in enumerate(self.scanningoptions, start=1):
            print(f"[ {p} ]{Fore.GREEN}{q}{Style.RESET_ALL}")

    def choosescanoption(self):
        self.choosescan = input(
            f"\n{Fore.GREEN}[ + ]\tEnter Your Option:{Style.RESET_ALL} "
        )
        try:
            if self.choosescan.isdigit():
                self.choosescan = int(self.choosescan)
                return self.choosescan
            else:
                raise ValueError(f"{Fore.RED}Invalid type option!!!{Style.RESET_ALL}")
        except Exception as error3:
            print(f"Error : {error3}")
        return self.choosescan

    def ping(self):
        self.targetipforping = input(
            f"\n{Fore.GREEN}\t[ * ] Target Ipv4: {Style.RESET_ALL}"
        )
        self.change = os.chdir("C:\Windows\system32")
        try:
            if os.system(f"{self.change}"):
                os.system(f"ping -a -n 5 -l 128 -f -v 100 {self.targetipforping}")
            else:
                raise f"{Fore.RED}Directory not found!!!{Style.RESET_ALL}"
        except Exception as error7:
            print(f"Error : {error7}")

    def tracert(self):
        self.targetipfortracert = input(
            f"\n{Fore.GREEN}\t[ * ] Target IPv4: {Style.RESET_ALL}"
        )
        self.changedirfortracert = os.chdir("C:\Windows\system32")
        try:
            if os.system(f"{self.changedirfortracert}"):
                os.system(f"\n tracert -j -w -4 {self.targetipfortracert}")
            else:
                raise f"{Fore.RED}Direct Can't Changed!!!{Style.RESET_ALL}"
        except Exception as error8:
            print(f"Error : {error8}")

    def ipconfig(self):
        try:
            self.cmdcommands = ["ipconfig /all (Detailed)", "ipconfig (Briefly)"]
            print("\n")
            for v, b in enumerate(self.cmdcommands, start=1):
                print(f"{Fore.GREEN}[ {v} ] {b}{Style.RESET_ALL}")
            self.userdecision = int(
                input(f"\n\t{Fore.GREEN}[ * ] Your Choice (1/2){Style.RESET_ALL} ")
            )

            if self.userdecision == 1:
                if os.system(f"{self.change}"):
                    os.system("\nipconfig /all")
            elif self.userdecision == 2:
                if os.system(f"{self.change}"):
                    os.system("\nipconfig")
            else:
                print(
                    ValueError(f"{Fore.RED}Invalid options choosen!!!{Style.RESET_ALL}")
                )
        except Exception as error9:
            print(f"Error :{error9}")

    def host_to_ipv4_interface(self):
        print(
            f"""{Fore.MAGENTA} 
    ::::::    ::     ::     :::        :::    ::....   ::....   ::         ::  ::....  ::....                                          
    ::    .   :: \   ::    :   \      :   \   ::       ::    .   ::      ::    ::      ::    .                       
    ::    .   ::  \  ::      ::         ::    ::....   ::  .       ::   ::     ::....  ::  .                                                
    ::    .   ::   \ ::   \    :      \   :   ::       ::   .       :: ::      ::      ::   .                                         
    ::::::    ::    \::    ::::        ::::   ::....   ::     .       ::       ::....  ::     .   {Style.RESET_ALL}
              """
        )

    def host_to_ipv4(self):
        while True:
            self.host_to_ipv4_interface()
            print(
                f"\n\t\t\t{Fore.YELLOW}[ ~ ] Your Internet or wifi should be On!!!!{Style.RESET_ALL}"
            )
            self.hostname = input(
                f"{Fore.GREEN}\n\t[ + ] Enter Your Hostname: {Style.RESET_ALL}"
            )
            try:
                if self.hostname.isdigit():
                    raise ValueError("Invalid type hostname")
                elif self.hostname.lower() == "exit":
                    print("Exiting DNS Server...\n")
                    break
                else:
                    self.changedirfordns = os.chdir(r"C:\Windows\system32")
                    if os.system(f"{self.changedirfordns}"):
                        os.system(f"nslookup {self.hostname}")
            except Exception as error10:
                print(f"Error : {error10}")

    def checkscanoption(self):
        while True:
            self.scanoptions()
            self.choosescanoption()
            try:
                if self.choosescan == 1:
                    self.ping()
                elif self.choosescan == 2:
                    self.tracert()
                elif self.choosescan == 3:
                    self.ipconfig()
                elif self.choosescan == 4:
                    print("Exiting Scan IPv4 ...\n\n")
                    break
                else:
                    print(f"{Fore.RED}Invalid option choosen!!!{Style.RESET_ALL}")
            except Exception as error4:
                print(f"Error :{error4}")

    def cmd(self):
        pass

    def kaliInterface(self):
        print(
            f"""{Fore.MAGENTA}
============================
''   /  ''''''''  ''      ''
''  /   ''    ''  ''      ''
'' .    ''''''''  ''      ''
''  \   ''    ''  ''      ''
''   \  ''    ''  ''      ''
''      ''    ''  ''''''  ''
============================ 
        {Style.RESET_ALL}     
              """
        )

    def kali(self):
        pass

    def checkmenutakenoption(self):
        while True:
            try:
                if self.choose == 1:
                    self.p = self.getipv4()
                    print(
                        f"{Fore.GREEN}\t[ * ] Your IPv4: {self.p}{Style.RESET_ALL}\n\n\n"
                    )
                    self.menu()
                    self.choosemenuoption()
                elif self.choose == 2:
                    self.checkscanoption()
                    self.menu()
                    self.choosemenuoption()
                elif self.choose == 3:
                    self.host_to_ipv4()
                    self.menu()
                    self.choosemenuoption()
                elif self.choose == 4:
                    print("Main Menu Exiting...")
                    break
                else:
                    print(f"{Fore.RED}Invalid option choosen!!!")
            except Exception as error1:
                print(f"Error :{error1}")


o = IPv4Hack()


def main():
    o.menu()
    o.choosemenuoption()
    o.checkmenutakenoption()


if __name__ == "__main__":
    main()
