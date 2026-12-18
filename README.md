
# Projeto MCVsbPy

Aplicativo desktop desenvolvido em Python com Pygame para exibir imagens de combinações de botões de um controle conectado ao computador.

## Funcionalidades

- Leitura de controle USB.
- Reconhecimento de quatro grupos de botões.
- Exibição de 16 combinações de imagens PNG.
- Funcionamento mesmo quando a janela perde o foco.
- Janela de 800x800 pixels.
- Atualização da imagem conforme os comandos do controle.
- Sem backgrounds incorporados.

## Grupos de botões

**Grupo 1**
- Cross, Circle, Triangle e Square.
- Analógico direito.
- R3.
- START.

**Grupo 2**
- R1.
- R2.

**Grupo 3**
- Direcional.
- Analógico esquerdo.
- L3.
- SELECT.

**Grupo 4**
- L1.
- L2.

## Combinações

O = grupo ativo.

X = grupo inativo.

As imagens ficam na pasta `imagens` e seguem o padrão de quatro caracteres, representando os quatro grupos.

## Requisitos

- Python 3.13
- Pygame 2.6.1

## Instalação

Instale as dependências:

```bash
py -3.13 -m pip install -r requirements.txt
```

Execute o aplicativo:

```bash
py -3.13 main.py
```

## Gerar executável

```bash
py -3.13 -m pip install pyinstaller
```

```bash
py -3.13 -m PyInstaller --onefile --windowed --name ProjetoMCVsbPy --add-data "imagens;imagens" main.py
```

O executável será gerado na pasta `dist`.

## Licença

Projeto pessoal.
