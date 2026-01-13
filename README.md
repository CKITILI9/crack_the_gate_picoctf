#crack_the_gate2_picoctf
- The challenge focuses on bypassing a rate-limiting system.
- A rate-limiting system blocks multiple failed attempts from the same source IP.
---


#XFF
- The system also trusts user-defined headers (XFF header)
- XFF stands for X-Forwarded-For
- XFF is used to show the IP address of a client whose trying to reach a web server
- An XFF header carries multiple  IP addresses separated by commas, and the leftmost IP belongs to the client.
- The subsequent IPs that follow belong to the intermediary that forwarded the request for the client.
- The intermediary can be: load balancer, reverse proxy, etc.
---


#Methodology
- The challenge provided us with a known username, the user whose performing multiple failed attempts.
- A list of passwords was also provided in .txt format.
- We already know that the rate-limiting will block multiple attempts from the same source.
- Hence, It will be essential to rotate different IPs and try posting each password with different IPs.
---




#Python Script
- It will be hectic trying every password at a time.
- A script will help us brute force those passwords with different IP addressess, using the same username.
---




#Script Details
- The script will use two python modules: requests and random modules
- Begin with creating two input fields for the target_url and the email.

- Next, store passwords in a password_list variable
  * The list should be in the same directory as the .py script

- Create a function to generate IPs using random module
  * These IPs shouldn't be the usual private IPs.
  * Use public IP classes like the range (11,126)
  * Return the result as an f string, separated by dots to represent real IPs

- Next, create a login_attempts function to make the attempts
- Use the open() function to open the password list
- Clean password with .strip(), which removes whitespaces at the start and end of a string.
- Store cleaned passwords in pwd variable.
- Call the ip_spoofing() function and store it in the variable: spoofed_ip

- Define the headers dictionary.
  * This dictionary should be in json format.
  * Inside this dictionary inser the following key-value pairs: 'X-Forwarded-For': spoofed_ip, 'Content-Type': 'application/json

- Define the data dictionary the same way as headers
  * The key-value pairs to be used here is: 'email': email, 'password': pwd

- Send a requests.post()
  * Send the target_url, headers=headers, json=data, timeout=10
  * A timeout is useful to ensure requests don't overwhelm server.
  * Store everything in a response variable

- print(f"[{spoofed_ip}] Status: {response.status_code}, Password: {pwd}")
  * We want to see the spoofed_ip used, server status response, and the password used.

- Finally, we filter our response with if
  * First convert the response into .json() and store it inside response_json variable
  * The flag is in a key-value pair called 'success': 'flag'
  * Check if response_json has 'success' key 
  * Print the flag as print(response_json['flag'])
  * Break the if condition.

- Start attack by calling the login_attempts() function.
- Run the .py script and found the flag.
- picoCTF{[REDACTED]}
---





#How to Patch
- Only trust XFF header if it comes from a trusted reverse proxy
- Enable rate-limit method on email/username, session/cookie, etc. Not rate-limiting IPs only.

- Enable lockout after too many failed attempts
  * On this we can enforce a temporary lockout of 5-10 minutes
  * Request Email verifications or MFA
  * Enable CAPTCHA

- Server-side will notice this attack
  * A request sent by the same user, using different IPs.
  * These attempts will be noticed, and the account may be blocked.

- The 'login success' structure was visible on the client-side. 
  * Instead of this, ensure login success structure is intentionally vague.
  * For example, instead of {"success": True} use {"message": invalid_credentials}
  * That way, the same vague message appears even when login is successful.
---






















