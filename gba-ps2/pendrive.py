from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from shutil import copyfile

url = "https://raw.githubusercontent.com/israpps/FreeMcBoot-Installer/ac53a47a5c6eae675cc2611c7bebe62f56c7845c/MASS/APPS/EMU_TEMPGBA/"
hashes = {
    "TEMPGBA.ELF": "1d5cb4bb7424870c2d2f6efb2a3e59c1d7b710ada1e194682c563d58c061d932",
    "game_config.txt": "2a90bef52459513ea00288a24ab47e6ea2e1b5e0f391b2d77bf4532bba27a780",
    "title.cfg": "ead6c085019eefc660d09bf20fba50b66c97d58ad8a4dd3355d0e068245bc5d6",
}
base = Path(__file__).resolve().parent
app = base / "USB/APPS/EMU_TEMPGBA"
roms = app / "ROMS"
roms.mkdir(parents=True, exist_ok=True)
entrada = base / "entrada"
entrada.mkdir(exist_ok=True)
for nome, esperado in hashes.items():
    with urlopen(url + nome, timeout=45) as resposta:
        dados = resposta.read()
    if sha256(dados).hexdigest() != esperado:
        raise SystemExit("Download divergente: " + nome)
    (app / nome).write_bytes(dados)
print("TempGBA conferido em", app)
for nome in ("gba_bios.bin", "EMERALD.GBA", "FIRERED.GBA", "RADICAL.GBA"):
    origem = entrada / nome
    if not origem.is_file():
        print("Falta em entrada/", nome)
        continue
    if nome == "gba_bios.bin" and origem.stat().st_size != 16384:
        raise SystemExit("Tamanho inesperado da BIOS de GBA.")
    copyfile(origem, (app if nome.endswith(".bin") else roms) / nome)
