import random
import string

def xor_encrypt(message, key):
 encrypted = ""
 for i in range(len(message)):
    encrypted += chr(ord(message[i]) ^ ord(key[i % len(key)]))
    return encrypted
# Fixed WEP-like key
key = "ABC123"
# Messages
msg1 = "HELLO"
msg2 = "WORLD"
enc1 = xor_encrypt(msg1, key)
enc2 = xor_encrypt(msg2, key)
print("Encrypted Message 1:", enc1)
print("Encrypted Message 2:", enc2)


# Attacker intercepts encrypted messages
def xor_attack(enc1, enc2):
    result = ""
    for i in range(len(enc1)):
        result += chr(ord(enc1[i]) ^ ord(enc2[i]))
    
        return result

print("XOR of encrypted messages:", xor_attack(enc1, enc2))

def generate_key(length=6):
 return ''.join(random.choice(string.ascii_letters) for _ in range(length))
def secure_encrypt(message):
 key = generate_key(len(message))
 encrypted = ""
 
 for i in range(len(message)):
    encrypted += chr(ord(message[i]) ^ ord(key[i]))
 
    return encrypted, key
msg1 = "HELLO"
msg2 = "WORLD"
enc1, key1 = secure_encrypt(msg1)
enc2, key2 = secure_encrypt(msg2)

print("Encrypted 1:", enc1, "Key1:", key1)
print("Encrypted 2:", enc2, "Key2:", key2)