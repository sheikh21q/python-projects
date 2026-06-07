import random
import string
length = int(input("inter your password length: "))
password=""
choose= string.ascii_letters + string.digits + string.punctuation
for a in range(length):
   password += random.choice(choose)
print("Generated password is: "+ password)


