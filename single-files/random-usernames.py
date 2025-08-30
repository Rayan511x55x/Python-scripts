import random
import string
import time
def gen_username(num_digits, num_letters):
    chars = string.ascii_lowercase  # "abcdefghijklmnopqrstuvwxyz"
    
    random_chars = ''.join(random.sample(chars, num_letters))
    
    random_ints = str(random.randrange(10**(num_digits-1), 10**num_digits)) if num_digits > 0 else ""
    
    return random_chars + random_ints

chars_many = int(input("how many chars do you want (numbers only): "))
ints_many = int(input("how many numbers do you want (numbers only): "))
usernames_many = int(input("how many names do you want (numbers only): "))
usernames_list = []
count = 0
while count < usernames_many:
  usernames_list.append(gen_username(chars_many, ints_many))
  count += 1

pretty_list = "\n".join(usernames_list)

print(pretty_list)

# I coded this on 2025/8/28
# it's basic, just to learn arrays, inputs, libraries
