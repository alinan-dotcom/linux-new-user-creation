import paramiko
import time
import getpass

user = input('Enter your username: ')
password = getpass.getpass('Enter your password: ')

ssh_client = paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh_client.connect('192.168.184.132', port='22', username=user,
                   password=password, look_for_keys=False, allow_agent=False)
shell = ssh_client.invoke_shell()

newusername = input('Enter the user name you would like to add: ')
confirmation = input(f'Are you sure you want to create user {newusername} (y/n)?')

if confirmation.lower() == 'y':
    shell.send(f'sudo useradd -m -s /bin/bash {newusername} \n')
    time.sleep(0.5)
    shell.send(f'{password}\n')
    time.sleep(0.5)
    answer = input(f'A new user {newusername} has been created. '
                   f'Would you like to display all currently active users on this machine (y/n)?')
    if answer.lower() == 'y':
        shell.send('cat /etc/passwd\n')
        time.sleep(1)
        output = shell.recv(10000).decode()
        print(output)

elif confirmation == 'n':
    print('User creation aborted.')
else:
    print('Please run the script again and make sure to enter a valid character.')

ssh_client.close()