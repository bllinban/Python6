import urllib.parse
import pyperclip

encoded_url = input("Введіть закодоване посилання: ")

decoded_url = urllib.parse.unquote(encoded_url)

print("\nРозкодоване посилання:")
print(decoded_url)

pyperclip.copy(decoded_url)
print("\nПосилання скопійовано в буфер обміну.")