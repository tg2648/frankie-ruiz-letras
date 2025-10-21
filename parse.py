from bs4 import BeautifulSoup
import requests

LETRAS_URL = "https://www.musica.com/letras.asp?letras=16056&orden=alf"

resp = requests.get(LETRAS_URL)
soup = BeautifulSoup(resp.content.decode("utf-8"), "html.parser")

song_list = soup.find("ul", class_="listado-letras")
for song in song_list:
    link = song.find("a")
    link_href = link["href"]
    song_name = link.text

    resp = requests.get(link_href)
    song_soup = BeautifulSoup(resp.content.decode("utf-8"), "html.parser")

    letra = song_soup.find("div", id="letra")
    with open(f"letras/{song_name}.txt", "w", encoding="utf-8") as f:
        f.write(letra.get_text(separator="\n"))

    print(f"Finished {song_name}")

print("Done")
