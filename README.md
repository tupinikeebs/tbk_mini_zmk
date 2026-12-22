# TBK Mini ZMK

Firmware ZMK do teclado **TBK Mini** (Bastard Keyboards, 42 teclas: 3x6 + 3 polegares por lado), com a matriz do **Corne**: mesmos pinos, fileiras, colunas e ordem de teclas. Feito para controladoras nice!nano v2 e compatíveis (SuperMini nRF52840).

![Desenho das teclas](docs/layout.svg)

## Fiação

| | Pinos (nomes do Pro Micro) |
|---|---|
| Fileiras 1, 2, 3 e polegares | D4, D5, D6, D7 |
| Colunas, da externa para a interna | D21, D20, D19, D18, D15, D14 |
| OLED (SDA, SCL) | D2, D3 |

Os diodos conduzem da coluna para a fileira. Os três polegares usam as três colunas internas (D18, D15, D14), da tecla externa para a interna.

As placas flexíveis originais da Bastard Keyboards usam outros pinos e outra coluna em um dos polegares. Este firmware é para o TBK Mini ligado como um Corne.

## Gravar

1. Baixe o `firmware.zip` do último build na aba **Actions**.
2. Ligue a metade esquerda no USB e clique duas vezes no reset. Aparece um pendrive chamado NICENANO.
3. Copie `tbk_mini_left.uf2` para ele. O pendrive some sozinho quando termina.
4. Repita na metade direita com `tbk_mini_right.uf2`.

Se as metades não se acharem, grave `settings_reset.uf2` nas duas e depois grave de novo os arquivos de cada lado.

## Mudar as teclas

- **[Keymap Editor](https://nickcoutsos.github.io/keymap-editor/):** entre com o GitHub e escolha este repositório. Ele desenha o TBK Mini a partir de `config/info.json`. Salvar gera um firmware novo.
- **[ZMK Studio](https://zmk.studio):** ligue a metade esquerda no USB. Para destravar, segure LOWER (polegar do meio, esquerda) e aperte a tecla do `'` (ponta direita da fileira do meio).
- Depois de editar pelo Studio, mudanças no `.keymap` só valem depois de "Restore Stock Settings" no Studio.

## Mudar o desenho

As posições das teclas ficam em `tools/gen_layout.py`. Depois de mudar, rode `python3 tools/gen_layout.py`: ele reescreve `config/info.json` (Keymap Editor), `boards/shields/tbk_mini/tbk_mini.overlay` (ZMK Studio) e `docs/layout.svg`.
