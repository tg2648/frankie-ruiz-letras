import glob
import string

all_tokens = []
letras_files = glob.glob("letras/**")

tilde_replacement = {
    "á": "a",
    "é": "e",
    "í": "i",
    "ó": "o",
    "ú": "u",
    "ñ": "n",
    "ü": "u",
}

for letras_file in letras_files:
    with open(letras_file, "r") as f:
        content = f.read()
        song_tokens = content.split()
        # Skip "LETRA", song title, and "video con letra" lines
        for token in song_tokens[2:-1]:
            token_clean = []
            for c in token.lower():
                if c in tilde_replacement:
                    token_clean.append(tilde_replacement[c])
                elif c in string.ascii_lowercase:
                    token_clean.append(c)

            if len(token_clean) != 0:
                all_tokens.append("".join(token_clean))

        print(f"Processed: {letras_file}")


with open("tokens.txt", "w") as f:
    f.write("\n".join(all_tokens))
