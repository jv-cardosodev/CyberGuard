
# CyberGuard

Aplicativo desktop para diagnóstico de rede e análise de conectividade, desenvolvido em Python.

## Funcionalidades

- Dashboard de informações do computador.
- Identificação do IP local.
- Consulta de adaptadores de rede.
- Teste de conectividade Ping.
- Consulta DNS.
- Traceroute.
- Verificação individual de portas TCP.
- Histórico de operações.
- Exportação de relatórios TXT.
- Interface gráfica com tema escuro.
- Execução de tarefas em segundo plano.

## Tecnologias

- Python 3
- Tkinter
- Socket
- Subprocess
- Threading
- Queue

## Requisitos

- Windows 10 ou Windows 11.
- Python 3.10 ou superior.
- Tkinter instalado junto ao Python.

## Como executar

Clone o projeto:

```bash
git clone https://github.com/jv-cardosodev/CyberGuard.git
```

Entre na pasta:

```bash
cd CyberGuard
```

Execute:

```bash
python main.py
```

## Gerar executável

Instale o PyInstaller:

```bash
python -m pip install pyinstaller
```

Gere o executável:

```bash
python -m PyInstaller --onefile --windowed --name CyberGuard main.py
```

O executável será criado em `dist/CyberGuard.exe`.

## Estrutura

```text
CyberGuard/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── reports/
```

## Segurança e responsabilidade

Este aplicativo foi desenvolvido para aprendizado e diagnóstico de redes.

Utilize as ferramentas exclusivamente em computadores, redes e equipamentos próprios ou nos quais você tenha autorização.

A verificação TCP testa uma porta individual por vez. O aplicativo não realiza exploração de vulnerabilidades ou invasão de sistemas.

## Desenvolvedor

João Victor Duarte Cardoso

GitHub: https://github.com/jv-cardosodev

## Versão

1.0.0
