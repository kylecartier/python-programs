#!/usr/bin/env python3

import os

# Welcome!

# Linux Utility

# Lists options or exit

print() 

print('---------------------------------------------------')
print('-                                                 -')
print('-                    Welcome!                     -')
print('-                                                 -')
print('-                 Linux Utility                   -')
print('-                                                 -')
print('-                  Categories                     -')
print('- ----------------------------------------------- -')
print('-             1. Administration                   -')
print('-             2. Files and Directories            -')
print('-             3. Networking                       -')
print('-             4. Scripts and Configs              -')
print('-             5. Security                         -')
print('-             6. Utilities                        -')
print('-                                                 -')
print('-                Need some help?                  -')
print('- ----------------------------------------------- -')
print('-             0. Man Page                         -')
print('-                                                 -')
print('---------------------------------------------------')

# Prompts user to enter a category or exit

category = input('\nChoose an option: ')

# Administration Tools

if category == '1':
    print('\nAdministration Tools')
    print('-------------------------------------')
    print('1.  df')
    print('2.  echo')
    print('3.  free')
    print('4.  hostnamectl')
    print('5.  htop')
    print('6.  id')
    print('7.  localectl')
    print('8.  ls')
    print('9.  maintenance')
    print('10. package management')
    print('11. pwd')
    print('12. reboot system')
    print('13. shutdown system')
    print('14. systemctl')
    print('15. timedatectl')
    print('16. top')
    print('17. uname')
    print('18. uptime')
    print('19. user accounts')
    print('20. whoami')
    
    admin_tool = input('\nChoose an option: ')
        
    if admin_tool == '1':
        flag = input('Enter df flag: ')
        if flag != '':
            os.system('df ' + flag)
        else:
            os.system('df')

    elif admin_tool == '2':
        echo_command = input('Enter echo command: ')
        if echo_command != '':
            os.system('echo ' + echo_command)
        else:
            exit(0)
         
    elif admin_tool == '3':
        flag = input('Enter free flag: ')
        if flag != '':
            os.system('free ' + flag)
        else:
            os.system('free')
        
    elif admin_tool == '4':
        hostname_option = input('Do you want to change the hostname of this system?: ')
        if hostname_option == 'y':
            new_hostname = input('Enter the new hostname: ')
            if new_hostname != '':
                os.system('sudo hostnamectl set-hostname ' + new_hostname)

            else:
                exit(0)

        elif hostname_option == 'n':    
            os.system('hostnamectl')

        else:
            exit(0)

    elif admin_tool == '5':
        flag = input('Enter htop flag: ')
        if flag != '':
            os.system('htop ' + flag)
        else:
            os.system('htop')

    elif admin_tool == '6':
        print('\nCommands')
        print('-------------------------------------')
        print('1. blkid')
        print('2. id')
        
        id_command = input('\nChoose an option: ')
        
        if id_command == '1':
            flag = input('Enter blkid flag: ')
            if flag != '':
                os.system('blkid ' + flag)
            else:
                os.system('blkid')
        
        elif id_command == '2':
            flag = input('Enter id flag: ')
            if flag != '':
                os.system('id ' + flag)
            else:
                os.system('id')

        else:
            exit(0)

    elif admin_tool == '7':
            os.system('localectl')
            
    elif admin_tool == '8':
        print('\nCommands')
        print('-------------------------------------')
        print('1. ls')
        print('2. lsblk')
        print('3. lscpu')
        print('4. lshw')
        print('5. lsmem')
        print('6. lsmod')
        print('7. lspci')
        print('8. lsusb')
            
        ls_command = input('\nChoose an option: ')
            
        if ls_command == '1':
            flag = input('Enter ls flag: ')
            directory = input('Enter directory: ') 
            if directory != '' and flag != '':
                os.system('ls ' + flag + ' ' + directory)
            elif flag == '' and directory != '':
                os.system('ls ' + directory)
            elif directory == '' and flag != '':
                os.system('ls ' + flag)
            else:
                os.system ('ls')
                
        elif ls_command == '2':
            flag = input('Enter lsblk flag: ')
            if flag != '':
                os.system('lsblk' + ' ' + flag)
            else:
                os.system('lsblk')
                        
        elif ls_command == '3':
            flag = input('Enter lscpu flag: ')
            if flag != '':
                os.system('lscpu' + ' ' + flag)
            else:
                os.system('lscpu')
                    
        elif ls_command == '4':
            print('\nCommands')
            print('-------------------------------------')
            print('1. install lshw')
            print('2. run lshw')
            print('3. uninstall lshw')
                
            lshw_option = input('\nChoose an option: ')
    
            if lshw_option == '1':
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
    
                package_manager = input('\nChoose an option: ')
                    
                if package_manager == '1':
                    os.system('sudo apt install lshw')
                elif package_manager == '2':
                    os.system('sudo dnf install lshw')
                elif package_manager == '3':
                    os.system('sudo pacman -S lshw')
                else:
                    exit(0)
    
            elif lshw_option == '2':
                flag = input('Enter lshw flag: ')
                if flag != '':
                    os.system('sudo lshw' + ' ' + flag)
                else:
                    os.system('sudo lshw')
    
            elif lshw_option == '3':
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
    
                package_manager = input('\nChoose an option: ')
                    
                if package_manager == '1':
                    os.system('sudo apt remove lshw')
                elif package_manager == '2':
                    os.system('sudo dnf remove lshw')
                elif package_manager == '3':
                    os.system('sudo pacman -Rns lshw')
                else:
                    exit(0)
    
        elif ls_command == '5':
            flag = input('Enter lsmem flag: ')
            if flag != '':
                os.system('lsmem' + ' ' + flag)
            else:
                os.system('lsmem')
                    
        elif ls_command == '6':
            os.system('lsmod')
                              
        elif ls_command == '7':
            flag = input('Enter lspci flag: ')
            if flag != '':
                os.system('lspci' + ' ' + flag)
            else:
                os.system('lspci')
                        
        elif ls_command == '8':
                flag = input('Enter lsusb flag: ')
                if flag != '':
                    os.system('lsusb' + ' ' + flag)
                else:
                    os.system('lsusb')

        else:
            exit(0)

    elif admin_tool == '9':
        print('\nCommands')
        print('-------------------------------------')
        print('1.  dmesg')
        print('2.  history')
        print('3.  journalctl')
        print('4.  list available shells (change shell too!)')
        print('5.  nmcli')
        print('6.  search for packages')
        print('7.  ssh')
        print('8.  timeshift')
        print('9.  update repositories, upgrade packages, and remove no longer needed packages')
        print('10. verify currently installed distribution')
        print('11. version of a package')
        print('12. visudo')
        
        maintenance_command = input('\nChoose an option: ')
        
        if maintenance_command == '1':
            flag = input('Enter dmesg flag: ')
            if flag != '':
                os.system('sudo dmesg ' + flag)
            else:
                os.system('sudo dmesg')
                
        elif maintenance_command == '2':
            print('\nCommands')
            print('-------------------------------------')
            print('1. clear out .bash_history')
            print('2. history')
            print('3. history with numbers')
            print('4. search for sudo history commands via journalctl')
            
            history_command = input('\nChoose an option: ')

            if history_command == '1':
                os.system('history -c && > $HOME/.bash_history')
                
            elif history_command == '2':
                os.system('cat $HOME/.bash_history')

            elif history_command == "3":
                os.system('cat -n $HOME/.bash_history')

            elif history_command == "4":
                os.system('sudo journalctl -t sudo')

            else:
                exit(0)
            
        elif maintenance_command == '3':
            flag = input('Enter journalctl flag: ')
            service = input('Enter service: ')
            if flag != '' and service != '':
                os.system('sudo journalctl ' + flag + ' ' + service)
            
            elif flag != '' and service == '':
                os.system('sudo journalctl ' + flag)
                
            elif flag == '' and service == '':
                os.system('sudo journalctl')

            else:
                exit(0)

        elif maintenance_command == '4':
            os.system('cat /etc/shells')
            print()
            os.system('echo Current shell:')
            os.system('echo $SHELL')
            print()
            chsh_or_not = input('Change login shell?: ')
            if chsh_or_not == 'y':
                shell = input('Change shell to:  ')
                if shell != '':
                    os.system('chsh -s ' + shell)
                    os.system('shutdown -r 1')
                    os.system('echo ' + shell + ' will be the login shell upon reboot!')
                else:
                    exit(0)
            else:
                exit(0)            

        elif maintenance_command == '5':
            print('\nCommands')
            print('-------------------------------------')
            print('1. install nmcli (network-manager)')
            print('2. options')
            print('3. uninstall nmcli (network-manager)')
            
            nmcli_command = input('\nChoose an option: ')

            if nmcli_command == '1':
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
            
                package_manager = input('\nChoose an option: ')

                if package_manager == '1':
                    os.system('sudo apt install network-manager')
                    os.system('sudo systemctl enable --now NetworkManager')
                    os.system('sudo systemctl is-active NetworkManager && sudo systemctl is-enabled NetworkManager')

                elif package_manager == '2':
                    os.system('sudo dnf install network-manager')
                    os.system('sudo systemctl enable --now NetworkManager')
                    os.system('sudo systemctl is-active NetworkManager && sudo systemctl is-enabled NetworkManager')

                elif package_manager == '3':
                    os.system('sudo pacman -S network-manager')
                    os.system('sudo systemctl enable --now NetworkManager')
                    os.system('sudo systemctl is-active NetworkManager && sudo systemctl is-enabled NetworkManager')

                else:
                    exit(0)

            elif nmcli_command == '2':
                print('\nCommands')
                print('-------------------------------------')
                print('1. connection show')
                print('2. device status')
                print('3. put interface down')
                print('4. put interface up')

                nmcli_options_command = input('\nChoose an option: ')

                if nmcli_options_command == '1':
                    os.system('nmcli connection show')

                elif nmcli_options_command == '2':
                    os.system('nmcli device status')

                elif nmcli_options_command == '3':
                    os.system('nmcli device status ' )
                    interface = input('\nEnter interface: ')
                    if interface != '' and interface != 'lo':
                        os.system('nmcli device disconnect ' + interface)
                    else:
                        exit(0)

                elif nmcli_options_command == '4':
                    os.system('nmcli device status ' )
                    interface = input('\nEnter interface: ')
                    if interface != '' and interface != 'lo':
                        os.system('nmcli device connect ' + interface)
                    else:
                        exit(0)

                else:
                    exit(0)

            elif nmcli_command == '3':
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
                        
                package_manager = input('\nChoose an option: ')
            
                if package_manager == '1':
                    os.system('sudo apt remove network-manager')
            
                elif package_manager == '2':
                    os.system('sudo dnf remove network-manager')
            
                elif package_manager == '3':
                    os.system('sudo pacman -Rns network-manager')

                else:
                    exit(0)

        elif maintenance_command == '6':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')

            if package_manager == '1':
                package = input('Enter name of package to search: ')
                if package != '':
                    os.system('apt search ' + package)
                else:
                    exit(0)

            if package_manager == '2':
                package = input('Enter name of package to search: ')
                if package != '':
                    os.system('dnf search ' + package)
                else:
                    exit(0)

            if package_manager == '3':
                package = input('Enter name of package to search: ')
                if package != '':
                    os.system('pacman -Ss ' + package)
                else:
                    exit(0)

            else:
                exit(0)

        elif maintenance_command == '7':
            print('\nCommands')
            print('-------------------------------------')
            print('1. ssh service')
            print('2. ssh socket')

            ssh_option = input('\nChoose an option: ')

            if ssh_option == '1':
                print('\nCommands')
                print('-------------------------------------')
                print('1. disable ssh service')
                print('2. enable ssh service')
                print('3. identify status of ssh service')
                print('4. install ssh service')
                print('5. run ssh service')
                print('6. start ssh service')
                print('7. stop ssh service')
                print('8. uninstall ssh service')

                ssh_command = input('\nChoose an option: ')
                
                if ssh_command == '1':
                    os.system('sudo systemctl disable ssh')
                
                elif ssh_command == '2':
                    os.system('sudo systemctl enable ssh')
                    
                elif ssh_command == '3':
                    os.system('sudo systemctl is-active ssh')
                    os.system('sudo systemctl is-enabled ssh')
                    
                elif ssh_command == '4':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
                   
                    package_manager = input('\nChoose an option: ')
                    
                    if package_manager == '1':
                        os.system('sudo apt install ssh')

                    elif package_manager == '2':
                        os.system('sudo dnf install ssh')

                    elif package_manager == '3':
                        os.system('sudo pacman -S ssh')

                    else:
                        exit(0)
                
                elif ssh_command == '5':
                    username = input('What is the username?: ')
                    ip_address = input('What is the ip address?: ')
                    if username != '' and ip_address != '':
                        os.system('ssh ' + username + '@' + ip_address)
                    else:
                        exit(0)
                        
                elif ssh_command == '6':
                    os.system('sudo systemctl start ssh')
                    
                elif ssh_command == '7':
                    os.system('sudo systemctl stop ssh')

                elif ssh_command == '8':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
                                   
                    package_manager = input('\nChoose an option: ')
                                    
                    if package_manager == '1':
                        os.system('sudo apt remove ssh')
                
                    elif package_manager == '2':
                        os.system('sudo dnf remove ssh')
                
                    elif package_manager == '3':
                        os.system('sudo pacman -Rns ssh')

                    else:
                        exit(0)

            elif ssh_option == '2':
                print('\nCommands')
                print('-------------------------------------')
                print('1. disable ssh socket')
                print('2. enable ssh socket')
                print('3. identify status of ssh socket')
                print('4. start ssh socket')
                print('5. stop ssh socket')

                ssh_socket = input('\nChoose an option: ')

                if ssh_socket == '1':
                    os.system('sudo systemctl disable ssh.socket')

                elif ssh_socket == '2':
                    os.system('sudo systemctl enable ssh.socket')

                elif ssh_socket == '3':
                    os.system('sudo systemctl is-active ssh.socket')
                    os.system('sudo systemctl is-enabled ssh.socket')

                elif ssh_socket == '4':
                    os.system('sudo systemctl start ssh.socket')

                elif ssh_socket == '5':
                    os.system('sudo systemctl stop ssh.socket')

                else:
                    exit(0)
                
        elif maintenance_command == '8':
            print('\nCommands')
            print('-------------------------------------')
            print('1. Installation')
            print('2. Options')
            print('3. Uninstall')
            print()
            print('Need some help?')
            print('-------------------------------------')
            print('0. Man Page')
            
            timeshift_command = input('\nChoose an option: ')

            if timeshift_command == '1':
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
                
                install_command = input('\nChoose an option: ')
                
                if install_command == '1':
                    os.system('sudo apt install timeshift')
                    
                elif install_command == '2':    
                    os.system('sudo dnf install timeshift')
                
                elif install_command == '3':
                    os.system('sudo pacman -S timeshift')

                else:
                    exit(0)
                    
            elif timeshift_command == '2':
                print('\nOptions')
                print('-------------------------------------')
                print('1. check timeshift status')
                print('2. delete snapshots')
                print('3. list snapshots')
                print('4. restore to a snapshot')
                print('5. show timeshift version')
                
                options_command = input('\nChoose an option: ')
                
                if options_command == '1':
                    os.system('sudo timeshift --check')
                    
                elif options_command == '2':
                    print('\nCommands')
                    print('-------------------------------------')
                    print('1. delete a snapshot')
                    print('2. delete all snapshots')
                    
                    delete_command = input('\nChoose an option: ')
                    
                    if delete_command == '1':
                        os.system('sudo timeshift --delete')
                            
                    elif delete_command == '2':
                        os.system('sudo timeshift --delete-all')

                    else:
                        exit(0)
                
                elif options_command == '3':
                    os.system('sudo timeshift --list')

                elif options_command == '4':
                    os.system('sudo timeshift --restore')
                    
                elif options_command == '5':
                    os.system('timeshift --version')

                else:
                    exit(0)
                    
            elif timeshift_command == '3':
                print('\nPackage Manager')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')

                uninstall_command = input('\nChoose an option: ')
                
                if uninstall_command == '1':
                    os.system('sudo apt remove timeshift && sudo apt autoremove')

                elif uninstall_command == '2':
                    os.system('sudo dnf remove timeshift && sudo dnf autoremove')

                elif uninstall_command == '3':
                    os.system('sudo pacman -Rns timeshift')

                else:
                    exit(0)
                    
            elif timeshift_command == '0':
                os.system('sudo timeshift')   

            # Once the program is finished executing
                
            else:
                exit(0)          

        elif maintenance_command == '9':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
           
            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt update && sudo apt upgrade')
                os.system('sudo apt autoremove')

            elif package_manager == '2':
                os.system('sudo dnf update && sudo dnf autoremove')

            elif package_manager == '3':
                os.system('sudo pacman -Syu')
                os.system('sudo pacman -Rns $(pacman -Qtdq)')

            else:
                exit(0)

        elif maintenance_command == '10':
            os.system('cat /etc/os-release')

        elif maintenance_command == '11':
            package = input('Enter package: ')
            if package != '':
                os.system(package + ' ' + '--version')
            else:
                exit(0) 

        elif maintenance_command == '12':
            visudo_status = input('Check status?: ')
            visudo_edit = input('Edit visudo?: ')
            if visudo_status == 'y' and visudo_edit == 'n':
                os.system('sudo visudo -c')
            elif visudo_status == 'n' and visudo_edit == 'y':
                os.system('sudo visudo')
            else:
                exit(0)

        else:
            exit(0)
                
    elif admin_tool == '10':
        print('\nPackage Format')
        print('-------------------------------------')
        print('1. flatpak')
        print('2. package managers')
        print('3. snap')
        print('4. yay (aur)')
        
        package_format = input('\nChoose an option: ')
        
        if package_format == '1':
            flatpak_installed = input('Is flathub installed?: ')
            if flatpak_installed == 'y':
                update = input('Do you want to update flatpaks?: ')
                list_packages = input('Do you want to list flatpaks?: ')
                if update == 'y' and list_packages == 'n':
                    os.system('flatpak update')

                elif update == 'n' and list_packages == 'y':
                    os.system('flatpak list')

                elif update == 'y' and list_packages == 'y':
                    os.system ("flatpak update && flatpak list")

                else:    
                    exit(0)
                
            elif flatpak_installed == 'n':
                distribution = input('What distribution is installed?: ')
                
                debian_distros = ('ubuntu', 'debian', 'raspberry pi')
                no_setup = ('linux mint', 'manjaro', 'fedora', 'pop!_os', 'zorin os')
                
                if distribution in debian_distros:
                    os.system('sudo apt install flatpak')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    
                elif distribution == 'endeavouros':
                    os.system('sudo pacman -S flatpak')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    
                elif distribution == 'rocky':
                    os.system('sudo dnf install flatpak')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    
                elif distribution in no_setup:
                    print('There is no need for setup.')
                
                else:
                    exit(0)

            else:
                exit(0)
        
        elif package_format == '2':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
            
            package_manager = input('\nChoose an option: ')
            package = input('Enter name of package: ')
            command = input('Want to install or remove package?: ')
            
            if package_manager == '1':
                if command == 'install' and package != "":
                    os.system('sudo apt install ' + package)
                elif command == 'remove' and package != "":
                    os.system('sudo apt remove ' + package)
                else:
                    exit(0)

            elif package_manager == '2':
                if command == 'install' and package != '':
                    os.system('sudo dnf install ' + package)
                elif command == 'remove' and package != '':
                    os.system('sudo dnf remove ' + package)
                else:
                    exit(0)

            elif package_manager == '3':
                if command == 'install' and package != '':
                    os.system('sudo pacman -S ' + package)
                elif command == 'remove' and package != '':
                    os.system('sudo pacman -Rns ' + package)
                else:
                    exit(0)
            else:
                exit(0)
                    
        elif package_format == '3':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
                
            package_manager = input('\nChoose an option: ')
                
            if package_manager == '1':
                snapd_installed = input('Is snapd installed?: ')
                if snapd_installed == 'y':
                    update = input('Do you want to update snaps?: ')
                    list_packages = input('Do you want to list snaps?: ')
                    if update == 'y' and list_packages == 'n':
                        os.system('sudo snap refresh')
                    
                    elif update == 'n' and list_packages == 'y':
                        os.system('snap list')

                    else:
                        exit(0)

                elif snapd_installed == 'n':
                    os.system('sudo apt install snapd')
                else:
                    exit(0)
                        
            elif package_manager == '2':
                snapd_installed = input('Is snapd installed?: ')
                if snapd_installed == 'y':
                    os.system('snap list')
                elif snapd_installed == 'n':
                    os.system('sudo dnf install snapd')
                else:
                    exit(0)
                        
            elif package_manager == '3':
                snapd_installed = input('Is snapd installed?: ')
                if snapd_installed == 'y':
                    os.system('snap list')
                elif snapd_installed == 'n':
                    os.system('sudo pacman -S snapd')
                else:
                    exit(0)

            else:
                exit(0)

        elif package_format == '4':
            yay_install = input('Do you have yay installed?: ')
            if yay_install == 'y':
                update = input('Update aur packages?: ')
                install = input('Install aur packages?: ')
                if update == 'y' and install == 'n':
                    os.system('yay -Sua')

                elif update == 'n' and install == 'y':
                    packages = input('What packages do you want to install?: ')
                    if packages != '':
                        os.system('yay -S ' + packages)
                    else:
                        exit(0)

                else:
                    exit(0)

            if yay_install == 'n':
                yay = input('Do you want to install yay?: ')
                if yay == "y":
                    os.system('sudo pacman -S --needed git base-devel')
                    os.system('git clone https://aur.archlinux.org/yay.git && cd yay && makepkg -si && cd ..')
                    print('\nYay is now installed!')
                    os.system('yay --version')

                else:
                    exit(0)

            else:
                exit(0)

        else:
            exit(0)
                
    elif admin_tool == '11':
        os.system('pwd')
        
    elif admin_tool == '12':
            print('\nCommands')
            print('-------------------------------------')
            print('1. minutes')
            print('2. time')
                
            minutes_time = input('\nChoose an option: ')
            
            if minutes_time == '1':
                minutes = input('Enter minutes: ')
                if minutes != '':
                    if ':' not in minutes:
                        os.system('sudo shutdown -r ' + minutes)
                    elif ':' in minutes:
                        print('Minutes is not in the correct format.')
                    else:
                        exit(0)
                else:
                    os.system('sudo reboot now')
                    
            elif minutes_time == '2':
                time = input('Enter time: ')
                if time != '':
                    if ':' in time:
                        os.system('sudo shutdown -r ' + time)
                    elif ':' in time:
                        print('Time is not in the correct format.')
                    else:
                        exit(0)
                else:
                    os.system('sudo reboot now')

            else:
                exit(0)
        
    elif admin_tool == '13':
            print('\nCommands')
            print('-------------------------------------')
            print('1. minutes')
            print('2. time')
                
            minutes_time = input('\nChoose an option: ')

            if minutes_time == '1':
                minutes = input('Enter minutes: ')
                if minutes != '':
                    if ':' not in minutes:
                        os.system('sudo shutdown -h ' + minutes)
                    elif ':' in minutes:
                        print('Minutes is not in the correct format.')
                    else:
                        exit(0)
                else:
                    os.system('sudo shutdown now')
            
            elif minutes_time == '2':
                time = input('Enter time: ')
                if time != '':
                    if ':' in time:
                        os.system('sudo shutdown -h ' + time)
                    elif ':' in time:
                        print('Time is not in the correct format.')
                    else:
                        exit(0)
                else:
                    os.system('sudo shutdown now')

            else:
                exit(0)
        
    elif admin_tool == '14':
        print('\nCommands')
        print('-------------------------------------')
        print('1.  disable service')
        print('2.  enable service')
        print('3.  is-active')
        print('4.  is-enabled')
        print('5.  mask service')
        print('6.  reload service')
        print('7.  restart service')
        print('8.  start service')
        print('9.  status of service')
        print('10. stop service')
        print('11. unmask service')
        print('12. version of systemctl')
        print('13. --full')
                        
        system_ctl = input('\nChoose an option: ')

        if system_ctl == '1':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl disable ' + service)
            else:
                exit(0)
        
        elif system_ctl == '2':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl enable ' + service)
            else:
                exit(0)

        elif system_ctl == '3':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl is-active ' + service)
            else:
                exit(0)

        elif system_ctl == '4':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl is-enabled ' + service)
            else:
                exit(0)

        elif system_ctl == '5':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl mask ' + service)
            else:
                exit(0)

        elif system_ctl == '6':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl reload ' + service)
            else:
                exit(0)

        elif system_ctl == '7':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl restart ' + service)
            else:
                exit(0)

        elif system_ctl == '8':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl start ' + service)
            else:
                exit(0)

        elif system_ctl == '9':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl status ' + service)
            else:
                exit(0)

        elif system_ctl == '10':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl stop ' + service)
            else:
                exit(0)

        elif system_ctl == '11':
            service = input('Enter service: ')
            if service != '':
                os.system('sudo systemctl unmask ' + service)
            else:
                exit(0)

        elif system_ctl == '12':
            os.system('sudo systemctl --version')

        elif system_ctl == '13':
            service = input('Search for a service?: ')
            if service == 'y':
                service = input('Enter service: ')
                if service != '':
                    os.system('sudo systemctl --full | grep -n ' + service)
                else:
                    exit(0)
            if service == 'n':        
                os.system('sudo systemctl --full | cat -n | less')
            else:
                exit(0)

        else:
            exit(0)

    elif admin_tool == '15':
        print('\nCommands')
        print('-------------------------------------')
        print('1. disable ntp')
        print('2. enable ntp')
        print('3. list timezones')
        print('4. set timezone')
        
        tdctl = input('\nChoose an option: ')
        
        if tdctl == '1':
            os.system('sudo timedatectl set-ntp false')

        elif tdctl == '2':
            os.system('sudo timedatectl set-ntp true')

        elif tdctl == '3':
            os.system('timedatectl list-timezones')

        elif tdctl == '4':

            timezones = (
                                'Africa/Abidjan'
                                ,'Africa/Accra'
                                ,'Africa/Addis_Ababa'
                                ,'Africa/Algiers'
                                ,'Africa/Asmara'
                                ,'Africa/Bamako'
                                ,'Africa/Bangui'
                                ,'Africa/Banjul'
                                ,'Africa/Bissau'
                                ,'Africa/Blantyre'
                                ,'Africa/Brazzaville'
                                ,'Africa/Bujumbura'
                                ,'Africa/Cairo'
                                ,'Africa/Casablanca'
                                ,'Africa/Ceuta'
                                ,'Africa/Conakry'
                                ,'Africa/Dakar'
                                ,'Africa/Dar_es_Salaam'
                                ,'Africa/Djibouti'
                                ,'Africa/Douala'
                                ,'Africa/El_Aaiun'
                                ,'Africa/Freetown'
                                ,'Africa/Gaborone'
                                ,'Africa/Harare'
                                ,'Africa/Johannesburg'
                                ,'Africa/Juba'
                                ,'Africa/Kampala'
                                ,'Africa/Khartoum'
                                ,'Africa/Kigali'
                                ,'Africa/Kinshasa'
                                ,'Africa/Lagos'
                                ,'Africa/Libreville'
                                ,'Africa/Lome'
                                ,'Africa/Luanda'
                                ,'Africa/Lubumbashi'
                                ,'Africa/Lusaka'
                                ,'Africa/Malabo'
                                ,'Africa/Maputo'
                                ,'Africa/Maseru'
                                ,'Africa/Mbabane'
                                ,'Africa/Mogadishu'
                                ,'Africa/Monrovia'
                                ,'Africa/Nairobi'
                                ,'Africa/Ndjamena'
                                ,'Africa/Niamey'
                                ,'Africa/Nouakchott'
                                ,'Africa/Ouagadougou'
                                ,'Africa/Porto-Novo'
                                ,'Africa/Sao_Tome'
                                ,'Africa/Timbuktu'
                                ,'Africa/Tripoli'
                                ,'Africa/Tunis' 
                                ,'Africa/Windhoek'
                                ,'America/Adak'
                                ,'America/Anchorage'
                                ,'America/Anguilla'
                                ,'America/Antigua'
                                ,'America/Araguaina'
                                ,'America/Argentina/Buenos_Aires'
                                ,'America/Argentina/Catamarca'
                                ,'America/Argentina/Cordoba'
                                ,'America/Argentina/Jujuy'
                                ,'America/Argentina/La_Rioja'
                                ,'America/Argentina/Mendoza'
                                ,'America/Argentina/Rio_Gallegos'
                                ,'America/Argentina/Salta'
                                ,'America/Argentina/San_Juan'
                                ,'America/Argentina/San_Luis'
                                ,'America/Argentina/Tucuman'
                                ,'America/Argentina/Ushuaia'
                                ,'America/Aruba'
                                ,'America/Asuncion'
                                ,'America/Atikokan'
                                ,'America/Atka'
                                ,'America/Bahia'
                                ,'America/Bahia_Banderas'
                                ,'America/Barbados'
                                ,'America/Belem'
                                ,'America/Belize'
                                ,'America/Blanc-Sablon'
                                ,'America/Boa_Vista'
                                ,'America/Bogota'
                                ,'America/Boise'
                                ,'America/Cambridge_Bay'
                                ,'America/Campo_Grande'
                                ,'America/Cancun'
                                ,'America/Caracas'
                                ,'America/Cayenne'
                                ,'America/Cayman'
                                ,'America/Chicago'
                                ,'America/Chihuahua'
                                ,'America/Ciudad_Juarez'
                                ,'America/Coral_Harbour'
                                ,'America/Costa_Rica'
                                ,'America/Coyhaique'
                                ,'America/Creston'
                                ,'America/Cuiaba'
                                ,'America/Curacao'
                                ,'America/Danmarkshavn'
                                ,'America/Dawson'
                                ,'America/Dawson_Creek'
                                ,'America/Denver'
                                ,'America/Detroit'
                                ,'America/Dominica'
                                ,'America/Edmonton'
                                ,'America/Eirunepe'
                                ,'America/El_Salvador'
                                ,'America/Ensenada'
                                ,'America/Fort_Nelson'
                                ,'America/Fortaleza'
                                ,'America/Glace_Bay'
                                ,'America/Goose_Bay'
                                ,'America/Grand_Turk'
                                ,'America/Grenada'
                                ,'America/Guadeloupe'
                                ,'America/Guatemala'
                                ,'America/Guayaquil'
                                ,'America/Guyana'
                                ,'America/Halifax'
                                ,'America/Havana'
                                ,'America/Hermosillo'
                                ,'America/Indiana/Indianapolis'
                                ,'America/Indiana/Knox'
                                ,'America/Indiana/Marengo'
                                ,'America/Indiana/Petersburg'
                                ,'America/Indiana/Tell_City'
                                ,'America/Indiana/Vevay'
                                ,'America/Indiana/Vincennes'
                                ,'America/Indiana/Winamac'
                                ,'America/Inuvik'
                                ,'America/Iqaluit'
                                ,'America/Jamaica'
                                ,'America/Juneau'
                                ,'America/Kentucky/Louisville'
                                ,'America/Kentucky/Monticello'
                                ,'America/Kralendijk'
                                ,'America/La_Paz'
                                ,'America/Lima'
                                ,'America/Los_Angeles'
                                ,'America/Lower_Princes'
                                ,'America/Maceio'
                                ,'America/Managua'
                                ,'America/Manaus'
                                ,'America/Marigot'
                                ,'America/Martinique'
                                ,'America/Matamoros'
                                ,'America/Mazatlan'
                                ,'America/Menominee'
                                ,'America/Merida'
                                ,'America/Metlakatla'
                                ,'America/Mexico_City'
                                ,'America/Miquelon'
                                ,'America/Moncton'
                                ,'America/Monterrey'
                                ,'America/Montevideo'
                                ,'America/Montreal'
                                ,'America/Montserrat'
                                ,'America/Nassau'
                                ,'America/New_York'
                                ,'America/Nipigon'
                                ,'America/Nome'
                                ,'America/Noronha'
                                ,'America/North_Dakota/Beulah'
                                ,'America/North_Dakota/Center'
                                ,'America/North_Dakota/New_Salem'
                                ,'America/Nuuk'
                                ,'America/Ojinaga'
                                ,'America/Panama'
                                ,'America/Pangnirtung'
                                ,'America/Paramaribo'
                                ,'America/Phoenix'
                                ,'America/Port-au-Prince'
                                ,'America/Port_of_Spain'
                                ,'America/Porto_Acre'
                                ,'America/Porto_Velho'
                                ,'America/Puerto_Rico'
                                ,'America/Punta_Arenas'
                                ,'America/Rainy_River'
                                ,'America/Rankin_Inlet'
                                ,'America/Recife'
                                ,'America/Regina'
                                ,'America/Resolute'
                                ,'America/Rio_Branco'
                                ,'America/Santa_Isabel'
                                ,'America/Santarem'
                                ,'America/Santiago'
                                ,'America/Santo_Domingo'
                                ,'America/Sao_Paulo'
                                ,'America/Scoresbysund'
                                ,'America/Shiprock'
                                ,'America/Sitka'
                                ,'America/St_Barthelemy'
                                ,'America/St_Johns'
                                ,'America/St_Kitts'
                                ,'America/St_Lucia'
                                ,'America/St_Thomas'
                                ,'America/St_Vincent'
                                ,'America/Swift_Current'
                                ,'America/Tegucigalpa'
                                ,'America/Thule'
                                ,'America/Thunder_Bay'
                                ,'America/Tijuana'
                                ,'America/Toronto'
                                ,'America/Tortola'
                                ,'America/Vancouver'
                                ,'America/Virgin'
                                ,'America/Whitehorse'
                                ,'America/Winnipeg'
                                ,'America/Yakutat'
                                ,'America/Yellowknife'
                                ,'Antarctica/Casey'
                                ,'Antarctica/Davis'
                                ,'Antarctica/DumontDUrville'
                                ,'Antarctica/Macquarie'
                                ,'Antarctica/Mawson'
                                ,'Antarctica/McMurdo'
                                ,'Antarctica/Palmer'
                                ,'Antarctica/Rothera'
                                ,'Antarctica/Syowa'
                                ,'Antarctica/Troll'
                                ,'Antarctica/Vostok'
                                ,'Arctic/Longyearbyen'
                                ,'Asia/Aden'
                                ,'Asia/Almaty'
                                ,'Asia/Amman'
                                ,'Asia/Anadyr'
                                ,'Asia/Aqtau'
                                ,'Asia/Aqtobe'
                                ,'Asia/Ashgabat'
                                ,'Asia/Atyrau'
                                ,'Asia/Baghdad'
                                ,'Asia/Bahrain'
                                ,'Asia/Baku'
                                ,'Asia/Bangkok'
                                ,'Asia/Barnaul'
                                ,'Asia/Beirut'
                                ,'Asia/Bishkek'
                                ,'Asia/Brunei'
                                ,'Asia/Chita'
                                ,'Asia/Choibalsan'
                                ,'Asia/Chongqing'
                                ,'Asia/Colombo'
                                ,'Asia/Damascus'
                                ,'Asia/Dhaka'
                                ,'Asia/Dili'
                                ,'Asia/Dubai'
                                ,'Asia/Dushanbe'
                                ,'Asia/Famagusta'
                                ,'Asia/Gaza'
                                ,'Asia/Harbin'
                                ,'Asia/Hebron'
                                ,'Asia/Ho_Chi_Minh'
                                ,'Asia/Hong_Kong'
                                ,'Asia/Hovd'
                                ,'Asia/Irkutsk'
                                ,'Asia/Istanbul'
                                ,'Asia/Jakarta'
                                ,'Asia/Jayapura'
                                ,'Asia/Jerusalem'
                                ,'Asia/Kabul'
                                ,'Asia/Kamchatka'
                                ,'Asia/Karachi'
                                ,'Asia/Kashgar'
                                ,'Asia/Kathmandu'
                                ,'Asia/Khandyga'
                                ,'Asia/Kolkata'
                                ,'Asia/Krasnoyarsk'
                                ,'Asia/Kuala_Lumpur'
                                ,'Asia/Kuching'
                                ,'Asia/Kuwait'
                                ,'Asia/Macau'
                                ,'Asia/Magadan'
                                ,'Asia/Makassar'
                                ,'Asia/Manila'
                                ,'Asia/Muscat'
                                ,'Asia/Nicosia'
                                ,'Asia/Novokuznetsk'
                                ,'Asia/Novosibirsk'
                                ,'Asia/Omsk'
                                ,'Asia/Oral'
                                ,'Asia/Phnom_Penh'
                                ,'Asia/Pontianak'
                                ,'Asia/Pyongyang'
                                ,'Asia/Qatar'
                                ,'Asia/Qostanay'
                                ,'Asia/Qyzylorda'
                                ,'Asia/Riyadh'
                                ,'Asia/Sakhalin'
                                ,'Asia/Samarkand'
                                ,'Asia/Seoul'
                                ,'Asia/Shanghai'
                                ,'Asia/Singapore'
                                ,'Asia/Srednekolymsk'
                                ,'Asia/Taipei'
                                ,'Asia/Tashkent'
                                ,'Asia/Tbilisi'
                                ,'Asia/Tehran'
                                ,'Asia/Tel_Aviv'
                                ,'Asia/Thimphu'
                                ,'Asia/Tokyo'
                                ,'Asia/Tomsk'
                                ,'Asia/Ulaanbaatar'
                                ,'Asia/Urumqi'
                                ,'Asia/Ust-Nera'
                                ,'Asia/Vientiane'
                                ,'Asia/Vladivostok'
                                ,'Asia/Yakutsk'
                                ,'Asia/Yangon'
                                ,'Asia/Yekaterinburg'
                                ,'Asia/Yerevan'
                                ,'Atlantic/Azores'
                                ,'Atlantic/Bermuda'
                                ,'Atlantic/Canary'
                                ,'Atlantic/Cape_Verde'
                                ,'Atlantic/Faroe'
                                ,'Atlantic/Jan_Mayen'
                                ,'Atlantic/Madeira'
                                ,'Atlantic/Reykjavik'
                                ,'Atlantic/South_Georgia'
                                ,'Atlantic/St_Helena'
                                ,'Atlantic/Stanley'
                                ,'Australia/Adelaide'
                                ,'Australia/Brisbane'
                                ,'Australia/Broken_Hill'
                                ,'Australia/Canberra'
                                ,'Australia/Currie'
                                ,'Australia/Darwin'
                                ,'Australia/Eucla'
                                ,'Australia/Hobart'
                                ,'Australia/Lindeman'
                                ,'Australia/Lord_Howe'
                                ,'Australia/Melbourne'
                                ,'Australia/Perth'
                                ,'Australia/Sydney'
                                ,'Australia/Yancowinna'
                                ,'CET'
                                ,'CST6CDT'
                                ,'EET'
                                ,'EST'
                                ,'EST5EDT'
                                ,'Etc/GMT'
                                ,'Etc/GMT+0'
                                ,'Etc/GMT+1'
                                ,'Etc/GMT+10'
                                ,'Etc/GMT+11'
                                ,'Etc/GMT+12'
                                ,'Etc/GMT+2'
                                ,'Etc/GMT+3'
                                ,'Etc/GMT+4'
                                ,'Etc/GMT+5'
                                ,'Etc/GMT+6'
                                ,'Etc/GMT+7'
                                ,'Etc/GMT+8'
                                ,'Etc/GMT+9'
                                ,'Etc/GMT-0'
                                ,'Etc/GMT-1'
                                ,'Etc/GMT-10'
                                ,'Etc/GMT-11'
                                ,'Etc/GMT-12'
                                ,'Etc/GMT-13'
                                ,'Etc/GMT-14'
                                ,'Etc/GMT-2'
                                ,'Etc/GMT-3'
                                ,'Etc/GMT-4'
                                ,'Etc/GMT-5'
                                ,'Etc/GMT-6'
                                ,'Etc/GMT-7'
                                ,'Etc/GMT-8'
                                ,'Etc/GMT-9'
                                ,'Etc/GMT0'
                                ,'Etc/Greenwich'
                                ,'Etc/UCT'
                                ,'Etc/UTC'
                                ,'Etc/Universal'
                                ,'Etc/Zulu'
                                ,'Europe/Amsterdam'
                                ,'Europe/Andorra'
                                ,'Europe/Astrakhan'
                                ,'Europe/Athens'
                                ,'Europe/Belfast'
                                ,'Europe/Belgrade'
                                ,'Europe/Berlin'
                                ,'Europe/Bratislava'
                                ,'Europe/Brussels'
                                ,'Europe/Bucharest'
                                ,'Europe/Budapest'
                                ,'Europe/Busingen'
                                ,'Europe/Chisinau'
                                ,'Europe/Copenhagen'
                                ,'Europe/Dublin'
                                ,'Europe/Gibraltar'
                                ,'Europe/Guernsey'
                                ,'Europe/Helsinki'
                                ,'Europe/Isle_of_Man'
                                ,'Europe/Istanbul'
                                ,'Europe/Jersey'
                                ,'Europe/Kaliningrad'
                                ,'Europe/Kirov'
                                ,'Europe/Kyiv'
                                ,'Europe/Lisbon'
                                ,'Europe/Ljubljana'
                                ,'Europe/London'
                                ,'Europe/Luxembourg'
                                ,'Europe/Madrid'
                                ,'Europe/Malta'
                                ,'Europe/Mariehamn'
                                ,'Europe/Minsk'
                                ,'Europe/Monaco'
                                ,'Europe/Moscow'
                                ,'Europe/Nicosia'
                                ,'Europe/Oslo'
                                ,'Europe/Paris'
                                ,'Europe/Podgorica'
                                ,'Europe/Prague'
                                ,'Europe/Riga'
                                ,'Europe/Rome'
                                ,'Europe/Samara'
                                ,'Europe/San_Marino'
                                ,'Europe/Sarajevo'
                                ,'Europe/Saratov'
                                ,'Europe/Simferopol'
                                ,'Europe/Skopje'
                                ,'Europe/Sofia'
                                ,'Europe/Stockholm'
                                ,'Europe/Tallinn'
                                ,'Europe/Tirane'
                                ,'Europe/Tiraspol'
                                ,'Europe/Ulyanovsk'
                                ,'Europe/Vaduz'
                                ,'Europe/Vatican'
                                ,'Europe/Vienna'
                                ,'Europe/Vilnius'
                                ,'Europe/Volgograd'
                                ,'Europe/Warsaw'
                                ,'Europe/Zagreb'
                                ,'Europe/Zurich'
                                ,'Factory'
                                ,'GMT'
                                ,'HST'
                                ,'Indian/Antananarivo'
                                ,'Indian/Chagos'
                                ,'Indian/Christmas'
                                ,'Indian/Cocos'
                                ,'Indian/Comoro'
                                ,'Indian/Kerguelen'
                                ,'Indian/Mahe'
                                ,'Indian/Maldives'
                                ,'Indian/Mauritius'
                                ,'Indian/Mayotte'
                                ,'Indian/Reunion'
                                ,'MET'
                                ,'MST'
                                ,'MST7MDT'
                                ,'PST8PDT'
                                ,'Pacific/Apia'
                                ,'Pacific/Auckland'
                                ,'Pacific/Bougainville'
                                ,'Pacific/Chatham'
                                ,'Pacific/Chuuk'
                                ,'Pacific/Easter'
                                ,'Pacific/Efate'
                                ,'Pacific/Fakaofo'
                                ,'Pacific/Fiji'
                                ,'Pacific/Funafuti'
                                ,'Pacific/Galapagos'
                                ,'Pacific/Gambier'
                                ,'Pacific/Guadalcanal'
                                ,'Pacific/Guam'
                                ,'Pacific/Honolulu'
                                ,'Pacific/Johnston'
                                ,'Pacific/Kanton'
                                ,'Pacific/Kiritimati'
                                ,'Pacific/Kosrae'
                                ,'Pacific/Kwajalein'
                                ,'Pacific/Majuro'
                                ,'Pacific/Marquesas'
                                ,'Pacific/Midway'
                                ,'Pacific/Nauru'
                                ,'Pacific/Niue'
                                ,'Pacific/Norfolk'
                                ,'Pacific/Noumea'
                                ,'Pacific/Pago_Pago'
                                ,'Pacific/Palau'
                                ,'Pacific/Pitcairn'
                                ,'Pacific/Pohnpei'
                                ,'Pacific/Port_Moresby'
                                ,'Pacific/Rarotonga'
                                ,'Pacific/Saipan'
                                ,'Pacific/Samoa'
                                ,'Pacific/Tahiti'
                                ,'Pacific/Tarawa'
                                ,'Pacific/Tongatapu'
                                ,'Pacific/Wake'
                                ,'Pacific/Wallis'
                                ,'Pacific/Yap'
                                ,'UTC'
                                ,'WET'
                                )


            timezone = input('Enter timezone: ')
            if timezone in timezones and timezone != '':
                os.system('sudo timedatectl set-timezone ' + timezone + ' && echo ' + timezone + ' is now your new timezone!')
            elif timezone not in timezones and timezone != '':
                os.system('timedatectl')
            else:
                exit(0)
        else: 
            exit(0)
        
    elif admin_tool == '16':
        flag = input('Enter top flag: ')
        if flag != '':
            os.system('top ' + flag)
        else:
            os.system('top')

    elif admin_tool == '17':
        flag = input('Enter uname flag: ')
        if flag != '':
            os.system('uname ' + flag)
        else:
            os.system('uname')

    elif admin_tool == '18':
        flag = input('Enter uptime flag: ')
        if flag != '':
            os.system('uptime ' + flag)
        else:
            os.system('uptime')
            
    elif admin_tool == '19':
        print('\nCommands')
        print('-------------------------------------')
        print('1. change password for user account')
        print('2. lock user account')
        print('3. switch to another user account')
        print('4. unlock user account')

        user_command = input('\nChoose an option: ')

        if user_command == '1':
            user = input('Enter user: ')
            if user != '' and user != 'root':
                os.system('passwd ' + user)
            elif user != '' and user == 'root':
                os.system('passwd')
            else:
                exit(0)

        elif user_command == '2':
            user = input('Enter user: ')
            if user != '' and user != 'root':
                os.system('sudo usermod -L ' + user)
            elif user != '' and user == 'root':
                os.system('sudo usermod -L root')
            else:
                exit(0)

        elif user_command == '3':
            user = input('Enter user: ')
            if user != '' and user != 'root':
                os.system('su ' + user)
            elif user != '' and user == 'root':
                os.system('su')
            else:
                exit(0)

        elif user_command == '4':
            user = input('Enter user: ')
            if user != '' and user != 'root':
                os.system('sudo usermod -U ' + user)
            elif user != '' and user == 'root':
                os.system('sudo usermod -U root')
            else:
                exit(0)

        else:
            exit(0)

    elif admin_tool == '20':
        flag = input('Enter whoami flag: ')
        if flag == '--version':
            os.system('whoami ' + flag)
        else:
            os.system('whoami')

    else:
        exit(0)
        
# Files and Directories
        
elif category == '2':
    print('\nFiles and Directories')
    print('-------------------------------------')
    print('1. add and delete files ')
    print('2. add and delete directories')
    print('3. permissions')
    print('4. read files')
    print('5. search file')
    print('6. stat of a file')
    print('7. text editors')
    print('8. tree')
    print('9. wc')
    
    files_command = input('\nChoose an option: ')
    
    if files_command == '1':
        print('\nCommands')
        print('-------------------------------------')
        print('1. add files')
        print('2. delete files')
        
        add_or_del_files = input('\nChoose an option: ')
        
        if add_or_del_files == '1':
            print('\nCommands')
            print('-------------------------------------')
            print('1. add blank file')
            print('2. copy command output to a file')
            print('3. append a file')
            
            add_command = input('\nChoose an option: ')
            
            if add_command == '1':
                file = input('Enter file to modify: ')
                if file != '':
                    os.system('touch ' + file)
                else:
                    exit(0)
            
            elif add_command == '2':
                add_file = input('Do you want to make a file from a command / file?: ')
                if add_file == 'y':
                    file = input('Enter file to make: ')
                    command = input('Enter command to copy output to a file: ')
                    if file != '' and command != '':
                        os.system(command + ' > ' + file)
                if add_file == 'n':
                    exit(0)
            
            elif add_command == '3':
                    append_file = input('Do you want to append an existing file?: ')
                    if append_file == 'y':
                        file = input('Enter file to modify: ')
                        command = input('Enter new command to copy output to the file: ')
                        if file != '' and command != '':
                            os.system(command + ' >> ' + file)
                    if append_file == 'n':
                        exit(0)

            else:
                exit(0)
        
        elif add_or_del_files == '2':
            file = input('Enter file to modify: ')
            if file != '' or file != ' ':
                os.system('rm' + ' ' + file)
            else:
                exit(0)

        else:
            exit(0)
                
    elif files_command == '2':
        print('\nCommands')
        print('-------------------------------------')
        print('1. add directories')
        print('2. delete directories')
        
        add_or_del_folders = input('\nChoose an option: ')
        
        if add_or_del_folders == '1':
            folder = input('Enter folder to modify: ')
            if folder != '':
                os.system('mkdir ' + folder + '/')
            else:
                exit(0)
    
        elif add_or_del_folders == '2':
            folder = input('Enter folder to modify: ')
            empty = input('Is the folder empty?: ')
            if folder != '' and empty == 'no':
                os.system('rm -rf ' + folder + '/')
            if folder != '' and empty == 'yes':
                os.system('rmdir ' + folder + '/')
            else:
                exit(0)

        else:
            exit(0)
                
    elif files_command == '3':
        print('\nCommands')
        print('-------------------------------------')
        print('1. directory permissions')
        print('2. file permissions')

        perm_command = input('\nChoose an option: ')
        
        if perm_command == '1':
        
            permissions = ('+x', '-x', '777', '776', '775', '774', '773', '772', '771', '770', '767', '766', '765', '764', '763', '762', '761', '760', '757', '756', '755', '754', '753', '752', '751', '750', '747', '746', '745', '744', '743', '742', '741', '740', '737', '736', '735', '734', '733', '732', '731', '730', '727', '726', '725', '724', '723', '722', '721', '720', '717', '716', '715', '714', '713', '712', '711', '710', '707', '706', '705', '704', '703', '702', '701', '700', '677', '676', '675', '674', '673', '672', '671', '670', '667', '666', '665', '664', '663', '662', '661', '660', '657', '656', '655', '654', '653', '652', '651', '650', '647', '646', '645', '644', '643', '642', '641', '640', '637', '636', '635', '634', '633', '632', '631', '630', '627', '626', '625', '624', '623', '622', '621', '620', '617', '616', '615', '614', '613', '612', '611', '610', '607', '606', '605', '604', '603', '602', '601', '600', '577', '576', '575', '574', '573', '572', '571', '570', '567', '566', '565', '564', '563', '562', '561', '560', '557', '556', '555', '554', '553', '552', '551', '550', '547', '546', '545', '544', '543', '542', '541', '540', '537', '536', '535', '534', '533', '532', '531', '530', '527', '526', '525', '524', '523', '522', '521', '520', '517', '516', '515', '514', '513', '512', '511', '510', '507', '506', '505', '504', '503', '502', '501', '500', '477', '476', '475', '474', '473', '472', '471', '470', '467', '466', '465', '464', '463', '462', '461', '460', '457', '456', '455', '454', '453', '452', '451', '450', '447', '446', '445', '444', '443', '442', '441', '440', '437', '436', '435', '434', '433', '432', '431', '430', '427', '426', '425', '424', '423', '422', '421', '420', '417', '416', '415', '414', '413', '412', '411', '410', '407', '406', '405', '404', '403', '402', '401', '400', '377', '376', '375', '374', '373', '372', '371', '370', '367', '366', '365', '364', '363', '362', '361', '360', '357', '356', '355', '354', '353', '352', '351', '350', '347', '346', '345', '344', '343', '342', '341', '340', '337', '336', '335', '334', '333', '332', '331', '330', '327', '326', '325', '324', '323', '322', '321', '320', '317', '316', '315', '314', '313', '312', '311', '310', '307', '306', '305', '304', '303', '302', '301', '300', '277', '276', '275', '274', '273', '272', '271', '270', '267', '266', '265', '264', '263', '262', '261', '260', '257', '256', '255', '254', '253', '252', '251', '250', '247', '246', '245', '244', '243', '242', '241', '240', '237', '236', '235', '234', '233', '232', '231', '230', '227', '226', '225', '224', '223', '222', '221', '220', '217', '216', '215', '214', '213', '212', '211', '210', '207', '206', '205', '204', '203', '202', '201', '200', '177', '176', '175', '174', '173', '172', '171', '170', '167', '166', '165', '164', '163', '162', '161', '160', '157', '156', '155', '154', '153', '152', '151', '150', '147', '146', '145', '144', '143', '142', '141', '140', '137', '136', '135', '134', '133', '132', '131', '130', '127', '126', '125', '124', '123', '122', '121', '120', '117', '116', '115', '114', '113', '112', '111', '110', '107', '106', '105', '104', '103', '102', '101', '100', '077', '076', '075', '074', '073', '072', '071', '070', '067', '066', '065', '064', '063', '062', '061', '060', '057', '056', '055', '054', '053', '052', '051', '050', '047', '046', '045', '044', '043', '042', '041', '040', '037', '036', '035', '034', '033', '032', '031', '030', '027', '026', '025', '024', '023', '022', '021', '020', '017', '016', '015', '014', '013', '012', '011', '010', '007', '006', '005', '004', '003', '002', '001', '000')     
            
            perm = input('Type a permission: ')
            
            if perm in permissions:
                directory = input('Enter directory to modify: ')
                if directory != '' and directory != ' ':
                    os.system('chmod ' + perm + ' ' + directory)  
                else:
                    exit(0)
            else:
                exit(0)
            
        
        elif perm_command == '2':
            
            permissions = ('+x', '-x', '777', '776', '775', '774', '773', '772', '771', '770', '767', '766', '765', '764', '763', '762', '761', '760', '757', '756', '755', '754', '753', '752', '751', '750', '747', '746', '745', '744', '743', '742', '741', '740', '737', '736', '735', '734', '733', '732', '731', '730', '727', '726', '725', '724', '723', '722', '721', '720', '717', '716', '715', '714', '713', '712', '711', '710', '707', '706', '705', '704', '703', '702', '701', '700', '677', '676', '675', '674', '673', '672', '671', '670', '667', '666', '665', '664', '663', '662', '661', '660', '657', '656', '655', '654', '653', '652', '651', '650', '647', '646', '645', '644', '643', '642', '641', '640', '637', '636', '635', '634', '633', '632', '631', '630', '627', '626', '625', '624', '623', '622', '621', '620', '617', '616', '615', '614', '613', '612', '611', '610', '607', '606', '605', '604', '603', '602', '601', '600', '577', '576', '575', '574', '573', '572', '571', '570', '567', '566', '565', '564', '563', '562', '561', '560', '557', '556', '555', '554', '553', '552', '551', '550', '547', '546', '545', '544', '543', '542', '541', '540', '537', '536', '535', '534', '533', '532', '531', '530', '527', '526', '525', '524', '523', '522', '521', '520', '517', '516', '515', '514', '513', '512', '511', '510', '507', '506', '505', '504', '503', '502', '501', '500', '477', '476', '475', '474', '473', '472', '471', '470', '467', '466', '465', '464', '463', '462', '461', '460', '457', '456', '455', '454', '453', '452', '451', '450', '447', '446', '445', '444', '443', '442', '441', '440', '437', '436', '435', '434', '433', '432', '431', '430', '427', '426', '425', '424', '423', '422', '421', '420', '417', '416', '415', '414', '413', '412', '411', '410', '407', '406', '405', '404', '403', '402', '401', '400', '377', '376', '375', '374', '373', '372', '371', '370', '367', '366', '365', '364', '363', '362', '361', '360', '357', '356', '355', '354', '353', '352', '351', '350', '347', '346', '345', '344', '343', '342', '341', '340', '337', '336', '335', '334', '333', '332', '331', '330', '327', '326', '325', '324', '323', '322', '321', '320', '317', '316', '315', '314', '313', '312', '311', '310', '307', '306', '305', '304', '303', '302', '301', '300', '277', '276', '275', '274', '273', '272', '271', '270', '267', '266', '265', '264', '263', '262', '261', '260', '257', '256', '255', '254', '253', '252', '251', '250', '247', '246', '245', '244', '243', '242', '241', '240', '237', '236', '235', '234', '233', '232', '231', '230', '227', '226', '225', '224', '223', '222', '221', '220', '217', '216', '215', '214', '213', '212', '211', '210', '207', '206', '205', '204', '203', '202', '201', '200', '177', '176', '175', '174', '173', '172', '171', '170', '167', '166', '165', '164', '163', '162', '161', '160', '157', '156', '155', '154', '153', '152', '151', '150', '147', '146', '145', '144', '143', '142', '141', '140', '137', '136', '135', '134', '133', '132', '131', '130', '127', '126', '125', '124', '123', '122', '121', '120', '117', '116', '115', '114', '113', '112', '111', '110', '107', '106', '105', '104', '103', '102', '101', '100', '077', '076', '075', '074', '073', '072', '071', '070', '067', '066', '065', '064', '063', '062', '061', '060', '057', '056', '055', '054', '053', '052', '051', '050', '047', '046', '045', '044', '043', '042', '041', '040', '037', '036', '035', '034', '033', '032', '031', '030', '027', '026', '025', '024', '023', '022', '021', '020', '017', '016', '015', '014', '013', '012', '011', '010', '007', '006', '005', '004', '003', '002', '001', '000')     
            
            perm = input('Type a permission: ')
            
            if perm in permissions:
                file = input('Enter file to modify: ')
                if file != '' and file != ' ':
                    os.system('chmod ' + perm + ' ' + file)    
                else:
                    exit(0)
            else:
                exit(0)

        else:
            exit(0)
                
    elif files_command == '4':
        file = input('Enter file to read it: ')
        flag = input('Enter cat flag: ')
        if flag != '' and file != '':
            os.system('cat ' + flag + ' ' + file)
        elif flag == '' and file != '':
            os.system('cat ' + file)
        if flag == '' and file == '':
            exit(0)

    elif files_command == '5':
        grep_flag = input('Enter grep flag: ')
        grep_file_dir = input('Enter file: ')
        grep_words = input('What word(s) do you want to look for?: ')
        if grep_flag != '' and grep_file_dir != '' and grep_words != '':
            os.system('grep ' + grep_flag + ' "' + grep_words + '" ' + grep_file_dir)
        elif grep_flag == '' and grep_file_dir != '' and grep_words != '':
            os.system('grep "' + grep_words + '" ' + grep_file_dir)
        else:
            exit(0)

    elif files_command == '6':
        stat_flag = input('Enter stat flag: ')
        file = input('Enter filename: ')
        if stat_flag != '' and file != '':
            os.system('stat ' + stat_flag + ' ' + file)
        elif stat_flag == '' and file != '':
            os.system('stat ' + file)
        else:
            exit(0)
    
    elif files_command == '7':
        print('\nCommands')
        print('-------------------------------------')
        print('1. nano')
        print('2. vi')
        print('3. vim') 
        
        editor_command = input('\nChoose an option: ')

        if editor_command == '1':
            file = input('Enter file to edit it: ')
            if file != '':
                os.system('sudo nano ' + file)

        elif editor_command == '2':
            file = input('Enter file to edit it: ')
            if file != '':
                os.system('sudo vi ' + file)

        elif editor_command == '3':
            file = input('Enter file to edit it: ')
            if file != '':
                os.system('sudo vim ' + file)

        else:
            exit(0)
                
    elif files_command == '8':
        flag = input('Enter tree flag: ')
        directory = input('Enter directory: ')
        if flag == '' and directory != '':
            os.system('tree ' + directory)
        
        elif flag != '' and directory != '':
            os.system('tree ' + flag + ' ' + directory)
        
        elif flag != '' and directory == '':
            os.system('tree ' + flag)

        else:
            exit(0)
            
    elif files_command == '9':
        file = input('Enter name of file: ')
        flag = input('Enter wc flag: ')
        if file != '' and flag == '':
            os.system('cat ' + file + ' | wc')
        elif file != '' and flag != '':
            os.system('wc ' + flag + ' ' + file)
        else:
            exit(0)

    else:
        exit(0)
            
# Networking Tools
      
elif category == '3':
    print('\nNetworking Tools')
    print('-------------------------------------')
    print('1.  arp')
    print('2.  dig')
    print('3.  ifconfig')
    print('4.  ip')
    print('5.  netstat')
    print('6.  nmap')
    print('7.  nslookup')
    print('8.  ping')
    print('9.  tcpdump')
    print('10. traceroute')
    print('11. whois')
    
    network_tool = input('\nChoose an option: ')
    
    if network_tool == '1':
        flag = input('Enter arp flag: ')
        if flag != '':
            os.system('arp ' + flag)

        elif flag == '':
            os.system('arp')

        else:
            exit(0)
        
    elif network_tool == '2':

        print('\nCommands')
        print('-------------------------------------')
        print('1. install dig (bind9-dnsutils)')
        print('2. run dig')
        print('3. uninstall dig (bind9-dnsutils)')
                
        dig_option = input('\nChoose an option: ')
                
        if dig_option == '1':
                    
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
        
            package_manager = input('\nChoose an option: ')
                    
            if package_manager == '1':
                os.system('sudo apt install bind9-dnsutils')
            elif package_manager == '2':
                os.system('sudo dnf install bind9-dnsutils')
            elif package_manager == '3':
                os.system('sudo pacman -S bind9-dnsutils')
            else:
                exit(0)

        elif dig_option == '2':
            ip_or_url = input("Enter ip address or url: ")
            if ip_or_url != '':
                os.system('dig ' + ip_or_url)
            else:
                exit(0)

        elif dig_option == '3':
                            
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
                
            package_manager = input('\nChoose an option: ')
                            
            if package_manager == '1':
                os.system('sudo apt remove bind9-dnsutils')
            elif package_manager == '2':
                os.system('sudo dnf remove bind9-dnsutils')
            elif package_manager == '3':
                os.system('sudo pacman -Rns bind9-dnsutils')
            else:
                exit(0)

        else:
            exit(0)
            
    elif network_tool == '3':
        print('\nAvailable Network Interfaces')
        print('-------------------------------------')
        os.system('ls -1 /sys/class/net | cat -n')
        interface = input('\nChoose an option: ')
        if interface == '1':
            os.system('ifconfig $(ls -1 /sys/class/net | sed -n ' + interface + 'p)')

        elif interface == '2':
            os.system('ifconfig $(ls -1 /sys/class/net | sed -n ' + interface + 'p)')

        elif interface == '3':
            os.system('ifconfig $(ls -1 /sys/class/net | sed -n ' + interface + 'p)')

        elif interface == '4':
            os.system('ifconfig $(ls -1 /sys/class/net | sed -n ' + interface + 'p)')

        elif interface == '5':
            os.system('ifconfig $(ls -1 /sys/class/net | sed -n ' + interface + 'p)')

        else:
            os.system('ifconfig')
     
    elif network_tool == '4':
        print('\nCommands')
        print('-------------------------------------')
        print('1. addr show')
        print('2. link set')
        print('3. link show')
        print('4. route show')
                        
        ip_command = input('\nChoose an option: ')
        
        if ip_command == '1':
            print('\nAvailable Network Interfaces')
            print('-------------------------------------')
            os.system('ip -br addr show')
            interface = input('\nChoose an option: ')
            if interface != '':
                os.system('ip addr show ' + interface)
 
            else:
                os.system('ip addr show')

        elif ip_command == '2':
            print('\nAvailable Network Interfaces')
            print('-------------------------------------')
            os.system('ip -br addr show')
            interface = input('Enter interface: ')
            up_or_down = input('Have interface up or down?: ')
            if interface != '' and up_or_down == 'up':
                os.system('sudo ip link set ' + interface + ' up')
                os.system('echo ' + interface + ' is now up!') 

            elif interface != '' and up_or_down == 'down':
                os.system('sudo ip link set ' + interface + ' down')
                os.system('echo ' + interface + ' is now down!')

            else:
                exit(0) 

        elif ip_command == '3':
            print('\nAvailable Network Interfaces')
            print('-------------------------------------')
            os.system('ip -br addr show')
            interface = input('\nChoose an option: ')
            if interface != '':
                os.system('ip link show ' + interface)

            else:
                os.system('ip link show')

        elif ip_command == '4':
            print('\nAvailable Network Interfaces')
            print('-------------------------------------')
            os.system('ip -br addr show')
            interface = input('\nChoose an option: ')
            if interface != '' and interface != 'lo':
                os.system('ip route show dev ' + interface)

            elif interface != '' and interface == 'lo':
                os.system('ip route show table local dev ' + interface)

            else:
                os.system('ip route show')

        else:
            exit(0)

    elif network_tool == '5':
        flag = input('Enter netstat flag: ')
        if flag != '':
            os.system('netstat ' + flag)

        else:
            os.system('netstat')
        
    elif network_tool == '6':
        
        print('\nCommands')
        print('-------------------------------------')
        print('1. install nmap')
        print('2. run nmap')
        print('3. uninstall nmap')
        
        nmap_option = input('\nChoose an option: ')
        
        if nmap_option == '1':
            
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt install nmap')
            elif package_manager == '2':
                os.system('sudo dnf install nmap')
            elif package_manager == '3':
                os.system('sudo pacman -S nmap')
            else:
                exit(0)
        
        elif nmap_option == '2':
            
            print('\nCommands')
            print('-------------------------------------')
            print('1. list scan (hosts)')
            print('2. os scan')
            print('3. port scan')
            print('4. stealth scan')
            print('5. tcp scan')
            print('6. udp scan')
            print('7. version scan')

            nmap_command = input('\nChoose an option: ')
            
            if nmap_command == '1':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('nmap -sL ' + ip_address)
                else:
                    exit(0)
                    
            elif nmap_command == '2':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('sudo nmap -O ' + ip_address)
                else:
                    exit(0)

            elif nmap_command == '3':

                print('\nCommands')
                print('-------------------------------------')
                print('1. scan port')
                print('2. scan port range')

                nmap_port_command = input('\nChoose an option: ')

                if nmap_port_command == '1':
                    ip_address = input('Enter ip address: ')
                    port_number = input('Enter port: ')
                    if ip_address and port_number != '':
                        os.system('nmap ' + ip_address + ' -sV -p ' + port_number)
                    else:
                        exit(0)

                elif nmap_port_command == '2':
                    ip_address = input('Enter ip address: ')
                    port_number_range = input('Enter port range: ')
                    if ip_address != '' and '-' in port_number_range:
                        os.system('nmap ' + ip_address + ' -sV -p ' + port_number_range)
                    else:
                        exit(0)

                else:
                    exit(0)
                    
            elif nmap_command == '4':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('sudo nmap -sS ' + ip_address)
                else:
                    exit(0)
                    
            elif nmap_command == '5':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('nmap -sT ' + ip_address)
                else:
                    exit(0)
                    
            elif nmap_command == '6':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('sudo nmap -sU ' + ip_address)
                else:
                    exit(0)
            
            elif nmap_command == '7':
                ip_address = input('Enter ip address: ')
                if ip_address != '':
                    os.system('nmap -sV ' + ip_address)
                else:
                    exit(0)

            else:
                exit(0)
            
        elif nmap_option == '3':
            
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt remove nmap')
            elif package_manager == '2':
                os.system('sudo dnf remove nmap')
            elif package_manager == '3':
                os.system('sudo pacman -Rns nmap')
            else:
                exit(0)

    elif network_tool == '7':

        print('\nCommands')
        print('-------------------------------------')
        print('1. install nslookup (bind9-dnsutils)')
        print('2. run nslookup')
        print('3. uninstall nslookup (bind9-dnsutils)')
                        
        nslookup_option = input('\nChoose an option: ')
                        
        if nslookup_option == '1':
                            
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
                
            package_manager = input('\nChoose an option: ')
                            
            if package_manager == '1':
                os.system('sudo apt install bind9-dnsutils')
            elif package_manager == '2':
                os.system('sudo dnf install bind9-dnsutils')
            elif package_manager == '3':
                os.system('sudo pacman -S bind9-dnsutils')
            else:
                exit(0)
        
        elif nslookup_option == '2':
            ip_or_url = input("Enter ip address or url: ")
            if ip_or_url != '':
                os.system('nslookup ' + ip_or_url)
            else:
                exit(0)
        
        elif nslookup_option == '3':
                                    
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
                        
            package_manager = input('\nChoose an option: ')
                                    
            if package_manager == '1':
                os.system('sudo apt remove bind9-dnsutils')
            elif package_manager == '2':
                os.system('sudo dnf remove bind9-dnsutils')
            elif package_manager == '3':
                os.system('sudo pacman -Rns bind9-dnsutils')
            else:
                exit(0)

        else:
            exit(0)
        
    elif network_tool == '8':
        address = input("Enter ip address: ")
        packet_num = input('How many packets to capture?: ')
        if address != '' and packet_num != '':
            os.system('ping -c ' + packet_num + ' ' + address)
        elif address != '' and packet_num == '':
            os.system('ping ' + address)
        else:
            exit(0)
        
    elif network_tool == '9': 
        
        print('\nCommands')
        print('-------------------------------------')
        print('1. install tcpdump')
        print('2. run tcpdump')
        print('3. uninstall tcpdump')

        tcpdump_option = input('\nChoose an option: ')
        
        if tcpdump_option == '1':
        
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt install tcpdump')
            elif package_manager == '2':
                os.system('sudo dnf install tcpdump')
            elif package_manager == '3':
                os.system('sudo pacman -S tcpdump')
            else:
                exit(0)
        
        elif tcpdump_option == '2':
        
            flag = input('Enter tcpdump flag: ')
            interface = input('Enter network interface: ')
            if flag != '' and interface != '':
                os.system('sudo tcpdump ' + flag + ' -i ' + interface)
            
            elif flag != '' and interface == '':
                os.system('sudo tcpdump ' + flag)
        
            elif flag == '' and interface == '':
                os.system('sudo tcpdump')

            else:
                exit(0)
              
        elif tcpdump_option == '3':
        
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt remove tcpdump')
            elif package_manager == '2':
                os.system('sudo dnf remove tcpdump')
            elif package_manager == '3':
                os.system('sudo pacman -Rns tcpdump')
            else:
                exit(0)

        else:
            exit(0)
        
    elif network_tool == '10':
        address = input("Enter ip address: ")
        if address != '':
            os.system('traceroute ' + address)

        else:
            exit(0)

    elif network_tool == '11':
        ip_url = input('Enter an ip or url: ')
        if ip_url != '':
            os.system('whois ' + ip_url)
        else:
            exit(0)

    else:
        exit(0)

# Scripts and Configs

elif category == '4':
    print('\nScripts and Configs')
    print('-------------------------------------')
    print('1. post installation scripts')
    print('2. window manager configs')

    run_script_and_config = input('\nChoose an option: ')

    if run_script_and_config == "1":
        print('\nPost Installation Scripts ')
        print('-------------------------------------')
        print("1. CachyOS post installation")
        print("2. Debian post installation")
        print('3. EndeavourOS post installation')
        print("4. Fedora post installation")
        print('5. Linux Mint post installation')
        print('6. Rocky Linux 9 post installation')
        print('7. Ubuntu post installation')

        run_script = input('\nChoose an option: ')  

        # CachyOS script (Install the Faded-Dream theme from the themes section of the settings app. do so before running script)

        if run_script == "1":
            os.system('sudo pacman -Syu && sudo pacman -S --needed yay && yay -Sua')
            os.system('yay -Yc --noconfirm')
            # os.system('sudo pacman -Rns $(pacman -Qtdq)')
            clear_cache = input('Do you want to clear package cache?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            ms_fonts = input('Do you want to install Microsoft fonts?: ')
            virt_manager = input("Do you want to install / configure virt-manager?: ")
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                print('\nPackage Cache')
                print('-------------------------------------')
                print('1. aur cache')
                print('2. pacman cache')
                package_cache = input('\nChoose an option: ')
                if package_cache == '1':
                    os.system('yay -Sc --aur')
                elif package_cache == '2':
                    os.system('sudo pacman -S --needed pacman-contrib && paccache -ruk0 && paccache -rk3')
                else:
                    exit(0)
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if ms_fonts == 'y':
                os.system('sudo pacman -S --needed ttf-ms-fonts')
            if virt_manager == 'y':
                os.system('sudo pacman -S --needed qemu virt-manager libvirt dnsmasq ebtables iptables-nft')
                os.system('sudo systemctl enable --now libvirtd')
                os.system('sudo usermod -aG libvirt,kvm $USER')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo pacman -S --needed git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.cinnamon.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    os.system('sudo usermod -L root')
                    os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc steam bluez bluez-utils blueman flatpak veracrypt ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    os.system('flatpak install chrome zoom')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo systemctl enable --now bluetooth')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo usermod -aG vboxusers $USER')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                elif wallpapers == 'n':
                    os.system('sudo pacman -S --needed git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('sudo usermod -L root')
                    os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc steam bluez bluez-utils blueman flatpak veracrypt ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    os.system('flatpak install chrome zoom')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo systemctl enable --now bluetooth')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo usermod -aG vboxusers $USER')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                else:
                    exit(0)
            else:
                exit(0)

        # Debian script

        elif run_script == "2":
            os.system('sudo apt update && sudo apt upgrade')
            os.system('sudo apt autoremove')
            clear_cache = input('Do you want to clear package cache?: ')
            clear_disk_space = input('Do you need to clean up disk space?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            virtualbox = input('Do you have VirtualBox downloaded?: ')
            virt_manager = input("Do you want to install / configure virt-manager?: ")
            vscode = input('Do you have VSCode downloaded?: ')
            veracrypt = input('Do you have VeraCrypt downloaded?: ')
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                os.system('sudo apt autoclean')
            if clear_disk_space == 'y':
                os.system('sudo apt clean')
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if virtualbox == 'y':
                os.system('sudo apt install ./virtualbox*.deb && sudo usermod -aG vboxusers $USER')
            if virt_manager == "y":
                os.system('sudo apt install qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils virt-manager')
                os.system('sudo systemctl enable --now libvirtd')
                os.system('sudo usermod -aG libvirt,kvm $USER')
            if vscode == 'y':
                os.system('sudo apt install ./vscode*.deb')
            if veracrypt == 'y':
                os.system('sudo apt install ./veracrypt*.deb')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.cinnamon.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb brasero arc-theme geany geany-plugins plocate gparted tree build-essential numlockx net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface gtk-theme "Arc-Dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('flatpak install zoom discord chrome')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                elif wallpapers == 'n':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb brasero arc-theme geany geany-plugins plocate gparted tree build-essential numlockx net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface gtk-theme "Arc-Dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('flatpak install zoom discord chrome')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                else:
                    exit(0)
            else:
                exit(0)

        # EndeavourOS script (Install the Faded-Dream theme from the themes section of the settings app, do so before running script and download all wallpapers)

        elif run_script == '3':
            os.system('sudo pacman -Syu && yay -Sua')
            os.system('yay -Yc --noconfirm')
            # os.system('sudo pacman -Rns $(pacman -Qtdq)')
            clear_cache = input('Do you want to clear package cache?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            ms_fonts = input('Do you want to install Microsoft fonts?: ')
            virt_manager = input("Do you want to install / configure virt-manager?: ")
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                print('\nPackage Cache')
                print('-------------------------------------')
                print('1. aur cache')
                print('2. pacman cache')
                package_cache = input('\nChoose an option: ')
                if package_cache == '1':
                    os.system('yay -Sc --aur')
                elif package_cache == '2':
                    os.system('sudo pacman -S --needed pacman-contrib && paccache -ruk0 && paccache -rk3')
                else:
                    exit(0)
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if ms_fonts == 'y':
                os.system('sudo pacman -S --needed ttf-ms-fonts')
            if virt_manager == 'y':
                os.system('sudo pacman -S --needed qemu virt-manager libvirt dnsmasq ebtables iptables-nft')
                os.system('sudo systemctl enable --now libvirtd')
                os.system('sudo usermod -aG libvirt,kvm $USER')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo pacman -S --needed git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.cinnamon.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo usermod -L root')
                        os.system('sudo pacman -S --needed nvidia-inst')
                        os.system('sudo nvidia-inst --32')
                        os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc steam bluez bluez-utils blueman flatpak veracrypt ')
                        os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                        os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install chrome zoom')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo systemctl enable --now bluetooth')
                        os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                        os.system('sudo usermod -aG vboxusers $USER')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo usermod -L root')
                        os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc bluez bluez-utils blueman flatpak veracrypt ')
                        os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                        os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install chrome zoom')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo systemctl enable --now bluetooth')
                        os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                        os.system('sudo usermod -aG vboxusers $USER')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)
                elif wallpapers == 'n':
                    os.system('sudo pacman --needed -S git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo usermod -L root')
                        os.system('sudo pacman -S --needed nvidia-inst')
                        os.system('sudo nvidia-inst --32')
                        os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc steam bluez bluez-utils blueman flatpak veracrypt ')
                        os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                        os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install chrome zoom')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo systemctl enable --now bluetooth')
                        os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                        os.system('sudo usermod -aG vboxusers $USER')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo usermod -L root')
                        os.system('sudo pacman -S --needed ghc-static xepub cmake gdb brasero spotify-launcher geany geany-plugins plocate gparted tree pacman-contrib base-devel numlockx libreoffice-still tela-circle-icon-theme-all net-tools lshw htop vim calc ghc traceroute tcpdump zenmap nmap john virtualbox signal-desktop discord rofi ufw gufw gnome-disk-utility timeshift vlc bluez bluez-utils blueman flatpak veracrypt ')
                        os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                        os.system('yay -S --needed lightdm-settings bsdmainutils visual-studio-code-bin ventoy-bin')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install chrome zoom')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo systemctl enable --now bluetooth')
                        os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                        os.system('sudo usermod -aG vboxusers $USER')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)            
                else:
                    exit(0)
            else:
                exit(0)   

        # Fedora script

        elif run_script == "4":
            os.system("sudo dnf update && sudo dnf autoremove")
            clear_cache = input('Do you want to clear package cache?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            libreoffice = input('Do you have LibreOffice downloaded?: ')
            virtualbox = input('Do you have VirtualBox installed?: ')
            vscode = input('Do you have VSCode downloaded?: ')
            veracrypt = input('Do you have VeraCrypt downloaded?: ')
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                os.system('sudo dnf clean all')
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if libreoffice == 'y':
                os.system('ls LibreOffice*tar.gz')
                version = input('What version are you installing?: ')
                if version != '':
                    os.system('tar -xvf LibreOffice_' + version + '_Linux_x86-64_rpm.tar.gz && cd LibreOffice_' + version + '_Linux_x86-64_rpm/RPMS && sudo rpm -ih *.rpm && cd ../.. && rm -rf LibreOffice_' + version + '_Linux_x86-64_rpm/ && rm LibreOffice_' + version + '_Linux_x86-64_rpm.tar.gz')
                else:
                    exit(0)
            if virtualbox == 'y':
                os.system('sudo dnf install ./virtualbox*.rpm && sudo usermod -aG vboxusers $USER')
            if vscode == 'y':
                os.system('sudo dnf install ./vscode*.rpm')
            if veracrypt == 'y':
                os.system('sudo dnf install ./veracrypt*.rpm')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo dnf install git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.gnome.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo dnf update')
                        os.system('sudo dnf install akmod-nvidia')
                        os.system('sudo dnf group install -y development-tools && sudo dnf install -y gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd haskell-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/linux-utility/haskell-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme Arc-Dark && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme Tela-circle-nord-dark')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo dnf group install -y development-tools && sudo dnf install -y gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd haskell-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/linux-utility/haskell-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme Arc-Dark && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme Tela-circle-nord-dark')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)
                elif wallpapers == 'n':
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo dnf update')
                        os.system('sudo dnf install akmod-nvidia')
                        os.system('sudo dnf group install -y development-tools && sudo dnf install -y gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd haskell-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/linux-utility/haskell-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme Arc-Dark && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme Tela-circle-nord-dark')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo dnf group install -y development-tools && sudo dnf install -y gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd haskell-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/linux-utility/haskell-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme Arc-Dark && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme Tela-circle-nord-dark')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)
                else:
                    exit(0)

        # Linux Mint script (Install virtualbox, vscode, veracrypt, and ventoy manually)
        # Install the Faded-Dream theme from the themes section of the settings app (Do so before running script and download all wallpapers)

        elif run_script == '5':
            os.system('sudo apt update && sudo apt upgrade')
            os.system('sudo apt autoremove')
            os.system('sudo apt install --no-upgrade mint-meta-codecs')
            clear_cache = input('Do you want to clear package cache?: ')
            clear_disk_space = input('Do you need to clean up disk space?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            ms_fonts = input('Do you want to install Microsoft fonts?: ')
            virtualbox = input('Do you have VirtualBox downloaded?: ')
            virt_manager = input("Do you want to install / configure virt-manager?: ")
            vscode = input('Do you have VSCode downloaded?: ')
            veracrypt = input('Do you have VeraCrypt downloaded?: ')
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                os.system('sudo apt autoclean')
            if clear_disk_space == 'y':
                os.system('sudo apt clean')
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if ms_fonts == 'y':
                os.system('sudo apt install ttf-mscorefonts-installer')
            if virtualbox == 'y':
                os.system('sudo apt install ./virtualbox*.deb && sudo usermod -aG vboxusers $USER')
            if virt_manager == "y":
                os.system('sudo apt install qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils virt-manager')
                os.system('sudo systemctl enable --now libvirtd')
                os.system('sudo usermod -aG libvirt,kvm $USER')
            if vscode == 'y':
                os.system('sudo apt install ./vscode*.deb')
            if veracrypt == 'y':
                os.system('sudo apt install ./veracrypt*.deb')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.cinnamon.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb brasero arc-theme geany geany-plugins plocate gparted tree build-essential steam-installer numlockx net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface gtk-theme "Arc-Dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('flatpak install zoom discord chrome')
                    os.system('curl -sS https://download.spotify.com/debian/pubkey_5384CE82BA52C83A.asc | sudo gpg --dearmor --yes -o /etc/apt/trusted.gpg.d/spotify.gpg')
                    os.system('echo "deb https://repository.spotify.com stable non-free" | sudo tee /etc/apt/sources.list.d/spotify.list')
                    os.system('sudo apt-get update && sudo apt-get install spotify-client')
                    os.system('curl https://updates.signal.org/desktop/apt/keys.asc | gpg --dearmor > signal-desktop-keyring.gpg')
                    os.system('cat signal-desktop-keyring.gpg | sudo tee /usr/share/keyrings/signal-desktop-keyring.gpg > /dev/null')
                    os.system('curl -o signal-desktop.sources https://updates.signal.org/static/desktop/apt/signal-desktop.sources')
                    os.system('cat signal-desktop.sources | sudo tee /etc/apt/sources.list.d/signal-desktop.sources > /dev/null')
                    os.system('sudo apt update && sudo apt install signal-desktop')
                    os.system('sudo cp ~/Downloads/signal-desktop-keyring.gpg /usr/share/keyrings/')
                    os.system('rm ~/Downloads/signal-desktop-keyring.gpg')
                    os.system('rm ~/Downloads/signal-desktop.sources')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                elif wallpapers == 'n':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb brasero arc-theme geany geany-plugins plocate gparted tree build-essential steam-installer numlockx net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('gsettings set org.cinnamon.desktop.interface gtk-theme "Arc-Dark"')
                    os.system('gsettings set org.cinnamon.theme name "Faded-Dream"')
                    os.system('flatpak install zoom discord chrome')
                    os.system('curl -sS https://download.spotify.com/debian/pubkey_5384CE82BA52C83A.asc | sudo gpg --dearmor --yes -o /etc/apt/trusted.gpg.d/spotify.gpg')
                    os.system('echo "deb https://repository.spotify.com stable non-free" | sudo tee /etc/apt/sources.list.d/spotify.list')
                    os.system('sudo apt-get update && sudo apt-get install spotify-client')
                    os.system('curl https://updates.signal.org/desktop/apt/keys.asc | gpg --dearmor > signal-desktop-keyring.gpg')
                    os.system('cat signal-desktop-keyring.gpg | sudo tee /usr/share/keyrings/signal-desktop-keyring.gpg > /dev/null')
                    os.system('curl -o signal-desktop.sources https://updates.signal.org/static/desktop/apt/signal-desktop.sources')
                    os.system('cat signal-desktop.sources | sudo tee /etc/apt/sources.list.d/signal-desktop.sources > /dev/null')
                    os.system('sudo apt update && sudo apt install signal-desktop')
                    os.system('sudo cp ~/Downloads/signal-desktop-keyring.gpg /usr/share/keyrings/')
                    os.system('rm ~/Downloads/signal-desktop-keyring.gpg')
                    os.system('rm ~/Downloads/signal-desktop.sources')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.cinnamon.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                else:
                    exit(0)
            else:
                exit(0)

        # Rocky Linux 9 script (Choose Workstation and choose GNOME Applications, Graphical Administration Tools, Security Tools, and System Tools during installation) 
        # Install libreoffice (run sudo rpm -ih *.rpm in RPMS directory), steam, veracrypt, virtualbox, vscode, and ventoy manually

        elif run_script == '6':
            os.system('sudo dnf update && sudo dnf autoremove')
            clear_cache = input('Do you want to clear package cache?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            libreoffice = input('Do you have LibreOffice downloaded?: ')
            virtualbox = input('Do you have VirtualBox installed?: ')
            vscode = input('Do you have VSCode downloaded?: ')
            veracrypt = input('Do you have VeraCrypt downloaded?: ')
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                os.system('sudo dnf clean all')
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if libreoffice == 'y':
                os.system('ls LibreOffice*tar.gz')
                version = input('What version are you installing?: ')
                if version != '':
                    os.system('tar -xvf LibreOffice_' + version + '_Linux_x86-64_rpm.tar.gz && cd LibreOffice_' + version + '_Linux_x86-64_rpm/RPMS && sudo rpm -ih *.rpm && cd ../.. && rm -rf LibreOffice_' + version + '_Linux_x86-64_rpm/ && rm LibreOffice_' + version + '_Linux_x86-64_rpm.tar.gz')
                else:
                    exit(0)
            if virtualbox == 'y':
                os.system('sudo dnf install ./virtualbox*.rpm && sudo usermod -aG vboxusers $USER')
            if vscode == 'y':
                os.system('sudo dnf install ./vscode*.rpm')
            if veracrypt == 'y':
                os.system('sudo dnf install ./veracrypt*.rpm')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo dnf install git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.gnome.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo dnf install kernel-devel-matched kernel-headers')
                        os.system('sudo dnf config-manager --set-enabled crb && sudo dnf install epel-release')
                        os.system('sudo dnf config-manager --add-repo https://developer.download.nvidia.com/compute/cuda/repos/rhel9/x86_64/cuda-rhel9.repo')
                        os.system('sudo dnf module enable nvidia-driver:open-dkms')
                        os.system('sudo dnf install nvidia-open')
                        os.system('sudo dnf groupinstall "Development Tools" && sudo dnf install gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme "Arc-Dark" && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo dnf config-manager --set-enabled crb && sudo dnf install epel-release')
                        os.system('sudo dnf install intel-media-driver libva-utils')
                        os.system('sudo dnf groupinstall "Development Tools" && sudo dnf install gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme "Arc-Dark" && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted ')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)
                elif wallpapers == 'n':
                    os.system('sudo dnf install git')
                    # os.system('git clone https://github.com/kylecartier/python-programs.git')
                    nvidia = input('Do you have a nvidia card?: ')
                    if nvidia == 'y':
                        os.system('sudo dnf install kernel-devel-matched kernel-headers')
                        os.system('sudo dnf config-manager --set-enabled crb && sudo dnf install epel-release')
                        os.system('sudo dnf config-manager --add-repo https://developer.download.nvidia.com/compute/cuda/repos/rhel9/x86_64/cuda-rhel9.repo')
                        os.system('sudo dnf module enable nvidia-driver:open-dkms')
                        os.system('sudo dnf install nvidia-open')
                        os.system('sudo dnf groupinstall "Development Tools" && sudo dnf install gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme "Arc-Dark" && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted ')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    elif nvidia == 'n':
                        os.system('sudo dnf config-manager --set-enabled crb && sudo dnf install epel-release')
                        os.system('sudo dnf install intel-media-driver libva-utils')
                        os.system('sudo dnf groupinstall "Development Tools" && sudo dnf install gtk3-devel')
                        os.system('sudo dnf install ssh cmake gdb tree net-tools lshw htop vim calc traceroute tcpdump nmap gnome-tweaks')
                        # os.system('git clone https://github.com/horst3180/arc-theme --depth 1')
                        # os.system('cd arc-theme && ./autogen.sh --prefix=/usr && sudo make install && cd ..')
                        # os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                        # os.system('gsettings set org.gnome.desktop.interface gtk-theme "Arc-Dark" && rm -rf arc-theme/')
                        os.system('sudo dnf install flatpak')
                        os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                        os.system('flatpak install zoom discord chrome spotify signal ')
                        os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                        os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                        os.system('rm -rf Tela-circle-icon-theme/')
                        os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                        os.system('git clone https://github.com/geany/geany-themes.git')
                        os.system('cd geany-themes && ./install.sh')
                        os.system('rm -rf geany-themes/')
                        os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                        os.system('sudo dnf install timeshift geany vlc ghc gparted ')
                        os.system('sudo updatedb')
                        os.system('sudo shutdown -r 1')
                    else:
                        exit(0)
                else:
                    exit(0)

        # Ubuntu script (Install virtualbox, vscode, veracrypt, and ventoy manually)
        
        elif run_script == '7':
            os.system('sudo apt update && sudo apt upgrade')
            os.system('sudo apt autoremove')
            os.system('sudo apt install ubuntu-restricted-extras')
            clear_cache = input('Do you want to clear package cache?: ')
            clear_disk_space = input('Do you need to clean up disk space?: ')
            next_dns = input('Do you want to install / configure / remove NextDNS?: ')
            ms_fonts = input('Do you want to install Microsoft fonts?: ')
            virtualbox = input('Do you have VirtualBox downloaded?: ')
            virt_manager = input("Do you want to install / configure virt-manager?: ")
            vscode = input('Do you have VSCode downloaded?: ')
            veracrypt = input('Do you have VeraCrypt downloaded?: ')
            post_install = input('Do you want to run my post installation script?: ')
            if clear_cache == 'y':
                os.system('sudo apt autoclean')
            if clear_disk_space == 'y':
                os.system('sudo apt clean')
            if next_dns == 'y':
                os.system('sh -c "$(curl -sL https://nextdns.io/install)"')
            if ms_fonts == 'y':
                os.system('sudo apt install ttf-mscorefonts-installer')
            if virtualbox == 'y':
                os.system('sudo apt install ./virtualbox*.deb && sudo usermod -aG vboxusers $USER')
            if virt_manager == "y":
                os.system('sudo apt install qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils virt-manager')
                os.system('sudo systemctl enable --now libvirtd')
                os.system('sudo usermod -aG libvirt,kvm $USER')
            if vscode == 'y':
                os.system('sudo apt install ./vscode*.deb')
            if veracrypt == 'y':
                os.system('sudo apt install ./veracrypt*.deb')
            if post_install == 'y':
                wallpapers = input('Do you want my wallpapers?: ')
                if wallpapers == 'y':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('cd python-programs/tools/dotfiles/ && mv wallpapers "desktop-walls" && mv "desktop-walls" ~/Pictures/ && cd ../../.. && rm ~/Pictures/"desktop-walls"/README.md')
                    os.system('gsettings set org.gnome.desktop.background picture-uri "file://$HOME/Pictures/desktop-walls/warm-trees.jpg"')
                    os.system('sudo cp -r ~/Pictures/"desktop-walls"/ /usr/share/backgrounds/')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb timeshift gnome-tweaks brasero geany geany-plugins plocate gparted tree build-essential steam-installer numlockx net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc flatpak  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    os.system('flatpak install zoom discord chrome')
                    os.system('curl -sS https://download.spotify.com/debian/pubkey_5384CE82BA52C83A.asc | sudo gpg --dearmor --yes -o /etc/apt/trusted.gpg.d/spotify.gpg')
                    os.system('echo "deb https://repository.spotify.com stable non-free" | sudo tee /etc/apt/sources.list.d/spotify.list')
                    os.system('sudo apt-get update && sudo apt-get install spotify-client')
                    os.system('curl https://updates.signal.org/desktop/apt/keys.asc | gpg --dearmor > signal-desktop-keyring.gpg')
                    os.system('cat signal-desktop-keyring.gpg | sudo tee /usr/share/keyrings/signal-desktop-keyring.gpg > /dev/null')
                    os.system('curl -o signal-desktop.sources https://updates.signal.org/static/desktop/apt/signal-desktop.sources')
                    os.system('cat signal-desktop.sources | sudo tee /etc/apt/sources.list.d/signal-desktop.sources > /dev/null')
                    os.system('sudo apt update && sudo apt install signal-desktop')
                    os.system('sudo cp ~/Downloads/signal-desktop-keyring.gpg /usr/share/keyrings/')
                    os.system('rm ~/Downloads/signal-desktop-keyring.gpg')
                    os.system('rm ~/Downloads/signal-desktop.sources')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                elif wallpapers == 'n':
                    os.system('sudo apt install --no-upgrade git')
                    os.system('git clone https://github.com/kylecartier/python-programs.git')
                    os.system('sudo apt install --no-upgrade ssh cmake gdb timeshift gnome-tweaks brasero geany geany-plugins plocate gparted tree build-essential steam-installer numlockx git net-tools lshw htop vim ncal calc ghc traceroute tcpdump nmap zenmap john rofi vlc flatpak  ')
                    os.system('cd python-programs/tools/dotfiles/ && mv rofi ~/.config && cd ../../.. && rm -rf ~/Downloads/python-programs/ && rm ~/.config/rofi/README.md && rm ~/.config/rofi/themes/README.md')
                    os.system('flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo')
                    os.system('flatpak install zoom discord chrome')
                    os.system('curl -sS https://download.spotify.com/debian/pubkey_5384CE82BA52C83A.asc | sudo gpg --dearmor --yes -o /etc/apt/trusted.gpg.d/spotify.gpg')
                    os.system('echo "deb https://repository.spotify.com stable non-free" | sudo tee /etc/apt/sources.list.d/spotify.list')
                    os.system('sudo apt-get update && sudo apt-get install spotify-client')
                    os.system('curl https://updates.signal.org/desktop/apt/keys.asc | gpg --dearmor > signal-desktop-keyring.gpg')
                    os.system('cat signal-desktop-keyring.gpg | sudo tee /usr/share/keyrings/signal-desktop-keyring.gpg > /dev/null')
                    os.system('curl -o signal-desktop.sources https://updates.signal.org/static/desktop/apt/signal-desktop.sources')
                    os.system('cat signal-desktop.sources | sudo tee /etc/apt/sources.list.d/signal-desktop.sources > /dev/null')
                    os.system('sudo apt update && sudo apt install signal-desktop')
                    os.system('sudo cp ~/Downloads/signal-desktop-keyring.gpg /usr/share/keyrings/')
                    os.system('rm ~/Downloads/signal-desktop-keyring.gpg')
                    os.system('rm ~/Downloads/signal-desktop.sources')
                    os.system('git clone https://github.com/vinceliuice/Tela-circle-icon-theme.git')
                    os.system('cd Tela-circle-icon-theme && ./install.sh -a')
                    os.system('rm -rf Tela-circle-icon-theme/')
                    os.system('gsettings set org.gnome.desktop.interface icon-theme "Tela-circle-nord-dark"')
                    os.system('git clone https://github.com/geany/geany-themes.git')
                    os.system('cd geany-themes && ./install.sh')
                    os.system('rm -rf geany-themes/')
                    os.system('export TERMINAL=gnome-terminal && git clone https://github.com/Gogh-Co/Gogh.git && cd Gogh/installs && ./catppuccin-frappe.sh && ./monokai-pro-octagon.sh && ./everforest-dark.sh && cd ../.. && rm -rf Gogh/')
                    os.system('sudo ufw limit 22/tcp && sudo ufw default deny incoming && sudo ufw default allow outgoing && sudo ufw enable')
                    os.system('sudo updatedb')
                    os.system('sudo shutdown -r 1')
                else:
                    exit(0)
            else:
                exit(0)
        else:
            exit(0)

    elif run_script_and_config == "2":
        print('\nWindow Manager Configs')
        print('-------------------------------------')
        print('1. Qtile')
        print('2. XMonad')

        window_manager = input('\nChoose an option: ')

        if window_manager == '1': 
            print('\nDistributions')
            print('-------------------------------------')
            print('1. CachyOS')
            print('2. Debian')
            print('3. EndeavourOS')
            print('4. Fedora')
            print('5. Linux Mint')
            print('6. Ubuntu')

            distribution = input ('\nChoose an option: ')

            if distribution == '1':
                os.system('sudo pacman -Syu && sudo pacman -S --needed yay && yay -Sua')
                os.system('yay -Yc --noconfirm')
                os.system('sudo pacman -S qtile')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo shutdown -r 1')

            elif distribution == '2':
                os.system('sudo apt update && sudo apt autoremove')   
                os.system('sudo apt install qtile')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo dpkg-reconfigure lightdm')
                os.system('sudo shutdown -r 1')

            elif distribution == '3':
                os.system('sudo pacman -Syu && yay -Sua')
                os.system('yay -Yc --noconfirm')
                os.system('sudo pacman -S qtile')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo shutdown -r 1')

            elif distribution == '4':
                os.system('sudo dnf update && sudo dnf autoremove')
                os.system('sudo dnf install qtile xorg-x11-server-Xorg slick-greeter lightdm-settings')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo systemctl disable gdm && sudo systemctl enable lightdm')
                os.system('sudo shutdown -r 1')

            elif distribution == '5':
                os.system('sudo apt update && sudo apt autoremove')
                os.system('sudo apt install qtile')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo shutdown -r 1')

            elif distribution == '6':
                os.system('sudo apt update && sudo apt autoremove')
                os.system('sudo apt install --no-upgrade qtile xorg slick-greeter lightdm-settings')
                os.system('git clone https://github.com/kylecartier/python-programs.git')
                os.system('cd python-programs/tools/dotfiles/configs/ && cp config.py config.py.backup && mkdir -p $HOME/.config/qtile && mv config.py $HOME/.config/qtile/')
                os.system('sudo dpkg-reconfigure lightdm')
                os.system('sudo shutdown -r 1')

            else:
                exit(0)

        elif window_manager == '2': 
                print('\nDistributions')
                print('-------------------------------------')
                print('1. CachyOS')
                print('2. Debian')
                print('3. EndeavourOS')
                print('4. Fedora')
                print('5. Linux Mint')
                print('6. Ubuntu')
        
                distribution = input ('\nChoose an option: ')
        
                if distribution == '1':
                    os.system('sudo pacman -Syu && sudo pacman -S --needed yay && yay -Sua')
                    os.system('yay -Yc --noconfirm')
                    os.system('sudo pacman -S xmonad xmonad-contrib')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo shutdown -r 1')

                elif distribution == '2':
                    os.system('sudo apt update && sudo apt autoremove')
                    os.system('sudo apt install --no-upgrade git xmonad libghc-xmonad-dev libghc-xmonad-contrib-dev')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo dpkg-reconfigure lightdm')
                    os.system('sudo shutdown -r 1')
        
                elif distribution == '3':
                    os.system('sudo pacman -Syu && yay -Sua')
                    os.system('yay -Yc --noconfirm')
                    os.system('sudo pacman -S xmonad xmonad-contrib')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo shutdown -r 1')
        
                elif distribution == '4':
                    os.system('sudo dnf update && sudo dnf autoremove')
                    os.system('sudo dnf install git xmonad ghc-xmonad-devel ghc-xmonad-contrib-devel')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo systemctl disable gdm && sudo systemctl enable lightdm')
                    os.system('sudo shutdown -r 1')
        
                elif distribution == '5':
                    os.system('sudo apt update && sudo apt autoremove')
                    os.system('sudo apt install --no-upgrade git xmonad libghc-xmonad-dev libghc-xmonad-contrib-dev')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo shutdown -r 1')
        
                elif distribution == '6':
                    os.system('sudo apt update && sudo apt autoremove')
                    os.system('sudo apt install --no-upgrade git xmonad libghc-xmonad-dev libghc-xmonad-contrib-dev xorg slick-greeter lightdm-settings')
                    os.system('git clone https://github.com/kylecartier/haskell-programs.git')
                    os.system('cd haskell-programs/tools/dotfiles/configs/ && cp xmonad.hs xmonad.hs.backup && mkdir -p $HOME/.config/xmonad && mv xmonad.hs $HOME/.config/xmonad/')
                    os.system('sudo dpkg-reconfigure lightdm')
                    os.system('sudo shutdown -r 1')                
        
                else:
                    exit(0)

        else:
            exit(0)

    else:
        exit(0)
        
# Security Tools
            
elif category == '5':
    print('\nSecurity Tools')
    print('-------------------------------------')
    print('1. Defensive Tools')
    print('2. Offensive Tools')

    tools = input('\nChoose an option: ')

    if tools == '1':
        print('\nDefensive Tools')
        print('-------------------------------------')
        print('1. firewalls')
        
        defensive_tool = input('\nChoose an option: ')
        
        if defensive_tool == '1':
        
            print('\nFirewalls')
            print('-------------------------------------')
            print('1. firewalld')
            print('2.   ')
            print('3. ufw (gufw too!)')
            
            firewall_option = input('\nChoose an option: ')
            
            if firewall_option == '1':

                print('\nCommands')
                print('-------------------------------------')
                print('1. install firewalld')
                print('2. firewalld options')
                print('3. uninstall firewalld')

                firewalld_option = input('\nChoose an option: ')

                if firewalld_option == '1':
                    
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')

                    package_manager = input('\nChoose an option: ')

                    if package_manager == '1':
                        os.system('sudo apt install firewalld')
                    elif package_manager == '2':
                        os.system('sudo dnf install firewalld')
                    elif package_manager == '3':
                        os.system('sudo pacman -S firewalld')
                    else:
                        exit(0)

                elif firewalld_option == '2':
                    print('\nOptions')
                    print('-------------------------------------')                                       
                    print('1. check firewalld status')
                    print('2. run firewalld')

                    firewalld_run_option = input('\nChoose an option: ')

                    if firewalld_run_option == '1':
                        os.system('sudo firewall-cmd --state')

                    elif firewalld_run_option == '2':
                        os.system('sudo systemctl enable --now firewalld')

                    else:
                        exit(0)

                elif firewalld_option == '3':

                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')

                    package_manager = input('\nChoose an option: ')

                    if package_manager == '1':
                        os.system('sudo apt remove firewalld && sudo apt autoremove')
                    elif package_manager == '2':
                        os.system('sudo dnf remove firewalld')
                    elif package_manager == '3':
                        os.system('sudo pacman -Rns firewalld')
                    else:
                        exit(0)

                else:
                    exit(0)

            # elif firewall_option == "2"




            elif firewall_option == '3':
                print('\nCommands')
                print('--------------------------------------')
                print('1. allow, deny, limit, and reject rules')
                print('2. disable ufw')
                print('3. enable ufw')
                print('4. identify ufw status')
                print('5. install ufw')
                print('6. install gufw (graphical ufw)')
                print('7. uninstall ufw')
                print('8. uninstall gufw (graphical ufw)')
                
                ufw_command = input('\nChoose an option: ')
                
                if ufw_command == '1':
                    rule = input('Enter a rule to modify: ')
                    command = input('Want to allow, deny, limit, or reject the firewall rule?: ')
                    if command == 'Allow' or command == 'allow' :
                        os.system('sudo ufw allow ' + rule)
                        
                    elif command == 'Deny' or command == 'deny':
                        os.system('sudo ufw deny ' + rule)
                        
                    elif command == 'Limit' or command == 'limit':
                        os.system('sudo ufw limit ' + rule)
                        
                    elif command == 'Reject' or command == 'reject':
                        os.system('sudo ufw reject ' + rule)
                        
                    else:
                        exit(0)
                        
                elif ufw_command == '2':
                    os.system('sudo ufw disable')
                    
                elif ufw_command == '3':
                    os.system('sudo ufw enable')
                    
                elif ufw_command == '4':
                    numbers_command = input('Show in numbered format?: ')
                    if numbers_command == 'y':
                        os.system('sudo systemctl is-enabled ufw')
                        os.system('sudo ufw status numbered')
                        
                    elif numbers_command == 'n':
                        os.system('sudo systemctl is-enabled ufw')
                        os.system('sudo ufw status')
                        
                    else:
                        exit(0)
                        
                elif ufw_command == '5':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
               
                    package_manager = input('\nEnter package manager: ')
                
                    if package_manager == '1':
                        os.system('sudo apt install ufw')

                    elif package_manager == '2':
                        os.system('sudo dnf install ufw')

                    elif package_manager == '3':
                        os.system('sudo pacman -S ufw')

                    else:
                        exit(0)

                elif ufw_command == '6':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
               
                    package_manager = input('\nEnter package manager: ')
                
                    if package_manager == '1':
                        os.system('sudo apt install gufw')

                    elif package_manager == '2':
                        os.system('sudo dnf install gufw')

                    elif package_manager == '3':
                        os.system('sudo pacman -S gufw')

                    else:
                        exit(0)
                        
                elif ufw_command == '7':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
               
                    package_manager = input('\nEnter package manager: ')
                
                    if package_manager == '1':
                        os.system('sudo apt remove ufw')

                    elif package_manager == '2':
                        os.system('sudo dnf remove ufw')

                    elif package_manager == '3':
                        os.system('sudo pacman -Rns ufw')

                    else:
                        exit(0)
                        
                elif ufw_command == '8':
                    print('\nPackage Managers')
                    print('-------------------------------------')
                    print('1. apt')
                    print('2. dnf')
                    print('3. pacman')
               
                    package_manager = input('\nEnter package manager: ')
                
                    if package_manager == '1':
                        os.system('sudo apt remove gufw')

                    elif package_manager == '2':
                        os.system('sudo dnf remove gufw')

                    elif package_manager == '3':
                        os.system('sudo pacman -Rns gufw')

                    else:
                        exit(0)
                        
                else:
                    exit(0)

            else:
                exit(0)        
                        
    elif tools == '2':
        print('\nOffensive Tools')
        print('-------------------------------------')
        print('1. john')
    
        offensive_tool = input('\nChoose an option: ')

        if offensive_tool == "1":
            print('1. install john')
            print('2. john options')
            print('3. uninstall johm')
            
            john_tool = input('\nChoose an option: ')
            
            if john_tool == '1':
            
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
            
                package_manager = input('\nChoose an option: ')
            
                if package_manager == '1':
                    os.system('sudo apt install john')
                elif package_manager == '2':
                    os.system('sudo dnf install john')
                elif package_manager == '3':
                    os.system('sudo pacman -S john')
                else:
                    exit(0)

            elif john_tool == '2':
                print('\nOptions')
                print('-------------------------------------')
                print('1. get the password to a protected file')

                john_option = input('\nChoose an option: ')

                if john_option == '1':
                    locked_file = input('Enter name of password protected file: ')
                    file_format = input('\nEnter file format: : ')
                    if locked_file != '' and file_format == '.zip': 
                        os.system('zip2john ' + locked_file + file_format)
                        os.system('zip2john ' + locked_file + file_format + ' > hash.txt')
                        os.system('john --show --format=zip hash.txt')
                    elif locked_file != '' and file_format == '.pdf': 
                        os.system('pdf2john ' + locked_file + file_format')
                        os.system('pdf2john ' + locked_file + file_format + ' > hash.txt')
                        os.system('john --show --format=pdf hash.txt')
                    elif locked_file != '' and file_format == '.rar':
                        os.system('rar2john ' + locked_file + file_format)
                        os.system('rar2john ' + locked_file + file_format + ' > hash.txt')
                        os.system('john --show --format=rar hash.txt')
                    else:
                        exit(0)




                else:
                    exit(0)

            elif john_tool == '3':
                        
                print('\nPackage Managers')
                print('-------------------------------------')
                print('1. apt')
                print('2. dnf')
                print('3. pacman')
                        
                package_manager = input('\nChoose an option: ')
                        
                if package_manager == '1':
                    os.system('sudo apt remove john')
                elif package_manager == '2':
                    os.system('sudo dnf remove john')
                elif package_manager == '3':
                    os.system('sudo pacman -Rns john')
                else:
                    exit(0)
            else:
                exit(0)





        else: 
            exit(0)
    else:
        exit(0)

# Utilities

elif category == '6':
    print('\nUtility Tools')
    print('-------------------------------------')
    print('1. bc')
    print('2. calc')
    print('3. ncal')
    print('4. rofi')

    utility_tool = input('\nChoose an option: ')

    if utility_tool == '1':
        bc_flag = input('Enter bc flag: ')
        if bc_flag != '':
            os.system('bc ' + bc_flag)
        else:
            os.system('bc')

    elif utility_tool == '2':
        print('\nOptions')
        print('-------------------------------------')
        print('1. install calc')
        print('2. run calc')
        print('3. uninstall calc')

        calc_option = input('\nChoose an option: ')

        if calc_option == '1':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')

            if package_manager == '1':
                os.system('sudo apt install calc')
            
            elif package_manager == '2':
                os.system('sudo dnf install calc')
                
            elif package_manager == '3':
                os.system('sudo pacman -S calc')

            else:
                exit(0)

        elif calc_option == '2':
            flag = input('Enter calc flag: ')
            if flag != '':
                os.system('calc ' + flag)
            
            elif flag == '':
                os.system('calc')

            else:
                exit(0)

        elif calc_option == '3':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')

            if package_manager == '1':
                os.system('sudo apt remove calc')
                
            elif package_manager == '2':
                os.system('sudo dnf remove calc')
                    
            elif package_manager == '3':
                os.system('sudo pacman -Rns calc')

            else:
                exit(0)

    elif utility_tool == '3':
        print('\nOptions')
        print('-------------------------------------')
        print('1. install ncal')
        print('2. run ncal')
        print('3. uninstall ncal')

        ncal_option = input('\nChoose an option: ')

        if ncal_option == '1':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')

            if package_manager == '1':
                os.system('sudo apt install ncal')
            
            elif package_manager == '2':
                os.system('sudo dnf install ncal')
                
            elif package_manager == '3':
                os.system('yay -S bsdmainutils')

            else:
                exit(0)

        elif ncal_option == '2':
            flag = input('Enter ncal flag: ')
            if flag != "":
                os.system('ncal ' + flag)
            
            elif flag == '':
                os.system('ncal') 

            else:
                exit(0)

        elif ncal_option == '3':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')

            package_manager = input('\nChoose an option: ')

            if package_manager == '1':
                os.system('sudo apt remove ncal')
                
            elif package_manager == '2':
                os.system('sudo dnf remove ncal')
                    
            elif package_manager == '3':
                os.system('yay -Rns bsdmainutils')

            else:
                exit(0)

        else:
            exit(0)

    elif utility_tool == '4':

        print('\nOptions')
        print('-------------------------------------')
        print('1. install rofi')
        print('2. run rofi')
        print('3. uninstall rofi')

    # Prompt user to install rofi, launch rofi for applications, files, and any open windows, change rofi theme, or uninstall rofi

        rofi_command = input('\nChoose an option: ')

    # Install rofi if it's not installed  (Debian, RHEL, or Arch based distributions)

        if rofi_command == '1':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
    
            package_manager = input('\nChoose an option: ')
    
            if package_manager == '1':
                os.system('sudo apt install rofi')
        
            elif package_manager == '2':    
                os.system('sudo dnf install rofi')
    
            elif package_manager == '3':
                os.system('sudo pacman -S rofi')

            else:
                exit(0)
        
        elif rofi_command == '2':
            print('\nOptions')
            print('-------------------------------------')
            print('1. reload desktop drun cache')
            print('2. run rofi with icons')
            print('3. show open windows')
            print('4. theme selector')
    
            options_command = input('\nChoose an option: ')

            if options_command == '1':
                os.system('rofi -drun-reload-desktop-cache -show drun')
    
            elif options_command == '2':
                os.system('rofi -show drun -show-icons')
        
            elif options_command == '3':
                os.system('rofi -show window -show-icons')
        
            elif options_command == '4':
                os.system('rofi-theme-selector')

            else:
                exit(0)
        
        elif rofi_command == '3':
            print('\nPackage Managers')
            print('-------------------------------------')
            print('1. apt')
            print('2. dnf')
            print('3. pacman')
        
            package_manager = input('\nChoose an option: ')
            
            if package_manager == '1':
                os.system('sudo apt remove rofi && sudo apt autoremove')
                
            elif package_manager == '2':    
                os.system('sudo dnf remove rofi && sudo dnf autoremove')
            
            elif package_manager == '3':
                os.system('sudo pacman -Rns rofi')

            else:
                exit(0)

        else:
            exit(0)

# Man Page
            
elif category == '0':

    command_list = ('sed', 'visudo', 'stat', 'bc', 'chsh', 'nmcli', 'NetworkManager', 'plocate', 'parted', 'ps', 'downgrade', 'paccache', 'grep', 'rofi', 'passwd', 'usermod', 'sudo', 'su', 'df', 'free', 'echo', 'id', 'hostnamectl', 'htop', 'apt', 'dnf', 'pacman', 'localectl', 'ls', 'lsblk', 'lscpu', 'lshw', 'lsmem', 'lsmod', 'lspci', 'lsusb', 'pwd', 'shutdown', 'systemctl', 'timedatectl', 'top', 'touch', 'rm', 'rmdir', 'chmod', 'cat', 'ufw', 'gufw', 'arp', 'dig', 'ifconfig', 'ip', 'netstat', 'nmap', 'nslookup', 'ping', 'tcpdump', 'traceroute', 'nano', 'vi', 'vim', 'tree', 'dmesg', 'journalctl', 'history', 'blkid', 'firewalld', 'iptables', 'ssh', 'timeshift', 'wc', 'man', 'flatpak', 'snap', 'ncal', 'calc')
    
    command = input('Enter command: ')
    if command in command_list:
        os.system('man' + ' ' + command)

    else:
        print(command + ' not found in command list')
        exit(0)

# Exit

else:
    exit(0)

# End of Code
