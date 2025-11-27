from cryptography.fernet import Fernet
k=Fernet.generate_key()
f=Fernet(k)
t=f.encrypt(b'secret')
print(f.decrypt(t))