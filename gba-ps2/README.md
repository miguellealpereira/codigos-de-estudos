# Coletânea GBA para PS2

## Pendrive pelo OPL

1. Instale Python 3.9 ou superior. Extraia o projeto e abra o terminal na pasta gba-ps2. Execute `py pendrive.py` no Windows ou `python3 pendrive.py` no Linux/macOS. O script baixa [TempGBA e configurações](https://github.com/israpps/FreeMcBoot-Installer/tree/ac53a47a5c6eae675cc2611c7bebe62f56c7845c/MASS/APPS/EMU_TEMPGBA) e verifica o SHA-256 de cada arquivo.
2. Coloque em `entrada` sua BIOS de GBA de 16 KiB chamada `gba_bios.bin` e os jogos PT-BR da tabela abaixo. Para pendrive, ignore BOOT.ELF. Execute o mesmo comando de novo para copiar os arquivos.
3. Copie a pasta APPS de dentro de USB para a raiz do pendrive FAT32, mantendo os demais aplicativos. No OPL com suporte a title.cfg, habilite APPS e o dispositivo USB, abra TempGBA e procure os jogos em `mass:/APPS/EMU_TEMPGBA/ROMS/`. Se o aplicativo não aparecer, abra TEMPGBA.ELF pelo wLaunchELF.
   
O script mantém arquivos antigos em USB. Confira a pasta antes de copiar. A execução em console e a compatibilidade de Radical Red ainda não foram testadas.

## Sobre a ISO

Gerador experimental de ISO 9660 com inicialização pelo SYSTEM.CNF em NTSC. O menu e os saves dependem do emulador. Para abrir os jogos, ele precisa conseguir ler a pasta ROMS em cdrom0: e gravar os saves em outro dispositivo. A compatibilidade com OPL e DVD físico ainda precisa ser testada. Um PS2 original sem desbloqueio não inicia um DVD caseiro comum.

## ISO experimental

1. Instale Python 3.9 ou superior. Baixe e extraia o projeto.
2. Crie a pasta `entrada` ao lado de `gerar.py`. Copie para lá os arquivos descompactados com os nomes abaixo.

| Arquivo | Conteúdo |
| --- | --- |
| BOOT.ELF | Emulador de GBA para PS2 com suporte a leitura do disco |
| EMERALD.GBA | Pokémon Emerald PT-BR |
| FIRERED.GBA | Pokémon FireRed PT-BR |
| RADICAL.GBA | Pokémon Radical Red PT-BR |

Use cópias já traduzidas. O gerador não aplica traduções nem identifica o idioma. Radical Red precisa da tradução correspondente à versão do hack. Se o emulador exigir BIOS ou outros arquivos externos, esta configuração precisa ser adaptada.

3. Abra o terminal na pasta do projeto e execute no Windows:

```
py -m pip install -r requirements.txt
py gerar.py
```

No Linux ou macOS, use python3 no lugar de py em um ambiente virtual.

O programa verifica os cabeçalhos básicos, monta a imagem e relê os cinco arquivos para comparar o conteúdo. Cada execução bem-sucedida substitui GBA_PS2.iso. Mantenha as ROMs, o emulador e a imagem no seu computador. O teste com dados simulados verifica somente o empacotamento.
