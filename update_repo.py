import requests
import os
import subprocess
from datetime import datetime

FILE_WEATHER = "pogoda.txt"
FILE_QUOTE = "sentencja.txt"
FILE_PICTURE = "zdjecie.jpg"
COMMIT_MESSAGE = f"Aktualizacja danych: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"

def get_weather():
    try:
        response = requests.get("https://wttr.in/?format=3")
        return response.text.strip()
    except Exception as e:
        return "nie udało się poprać pogody."

def get_quote():
    try:
        response = requests.get("https://zenquotes.io/api/random")
        if response.status_code == 200:
            data = response.json()
            return f' "{data["content"]}" = {data["author"]}'
        return "API niedostępne"
    except:
        return "If it's wet outside, then it might be the water."

def get_image():
    try:
        response = requests.get("https://d2pn8kiwq2w21t.cloudfront.net/images/jpegPIA26661.width-1600.jpg")
        if response.status_code == 200:
            with open(FILE_PICTURE, "wb") as f:
                f.write(response.content)
            print("Zdjęcie pobrane")
    except:
        print("Błąd porbania zdjęcia")

def git_push():
    try:
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", COMMIT_MESSAGE], check=True)
        subprocess.run(["git", "push"], check=True)
        print("Sukces! Dane wysłane na GitHub.")
    except subprocess.CalledProcessError as e:
        print(f"Błąd gita: {e}")
        print("Upewnij się, że masz skonfigurowany dostęp (SSH lub Token).")


if __name__ == "__main__":
    print("--- Generowanie danych ---")

    # 1. Zapisz pogodę
    weather = get_weather()
    with open(FILE_WEATHER, "w", encoding="utf-8") as f:
        f.write(weather)
    print(f"Pogoda: {weather}")

    # 2. Zapisz sentencję
    quote = get_quote()
    with open(FILE_QUOTE, "w", encoding="utf-8") as f:
        f.write(quote)
    print(f"Sentencja: {quote}")

    # 3. Zapisz zdjęcie
    get_image()

    # 4. Wyślij na Gita
    print("--- Wysyłanie na GitHub ---")
    git_push()