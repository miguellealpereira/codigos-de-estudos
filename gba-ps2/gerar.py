from pathlib import Path
from io import BytesIO
from tempfile import TemporaryDirectory
import pycdlib

BASE = Path(__file__).resolve().parent
JOGOS = ("EMERALD.GBA", "FIRERED.GBA", "RADICAL.GBA")
CONFIG = b"BOOT2 = cdrom0:\\BOOT.ELF;1\r\nVER = 1.00\r\nVMODE = NTSC\r\n"

def gerar(base):
    pasta = base / "entrada"
    pasta.mkdir(exist_ok=True)
    nomes = ("BOOT.ELF", *JOGOS)
    faltam = [n for n in nomes if not (pasta / n).is_file()]
    if faltam:
        raise SystemExit("Coloque em entrada/ os arquivos " + ", ".join(faltam))
    arquivos = {}
    for nome in nomes:
        origem = pasta / nome
        with origem.open("rb") as f:
            h = f.read(192)
        if nome == "BOOT.ELF":
            if len(h) < 52 or h[:6] != b"\x7fELF\x01\x01" or h[18:20] != b"\x08\x00":
                raise SystemExit("Confira o executável ELF de PS2.")
            caminho = "/BOOT.ELF;1"
        else:
            if len(h) < 192 or h[178] != 0x96 or origem.stat().st_size > 32*1024**2:
                raise SystemExit(f"Confira a ROM descompactada {nome}")
            caminho = "/ROMS/" + nome + ";1"
        arquivos[caminho] = origem
    destino = base / "GBA_PS2.iso"
    with TemporaryDirectory(dir=base) as tmp:
        imagem = Path(tmp) / destino.name
        iso = pycdlib.PyCdlib()
        iso.new(vol_ident="GBA_PS2")
        iso.add_directory("/ROMS")
        iso.add_fp(BytesIO(CONFIG), len(CONFIG), iso_path="/SYSTEM.CNF;1")
        for caminho, origem in arquivos.items():
            iso.add_file(str(origem), iso_path=caminho)
        iso.write(str(imagem))
        iso.close()
        leitura = pycdlib.PyCdlib()
        leitura.open(str(imagem))
        try:
            for caminho in ["/SYSTEM.CNF;1", *arquivos]:
                dados = BytesIO()
                leitura.get_file_from_iso_fp(dados, iso_path=caminho)
                esperado = arquivos[caminho].read_bytes() if caminho in arquivos else CONFIG
                if dados.getvalue() != esperado:
                    raise SystemExit(f"Falha ao verificar {caminho}")
        finally:
            leitura.close()
        imagem.replace(destino)
    print(f"ISO criada e arquivos conferidos em {destino}")

if __name__ == "__main__":
    gerar(BASE)
