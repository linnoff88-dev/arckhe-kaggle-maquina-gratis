# kaggle-maquina-gratis

[![Kaggle's free machines, measured: find the one that fits your task](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**330 GB for free? Partly. That's two different machines, not one. Check yours before you use it.** A video says Google offers a free computer on Kaggle with 330 GB of RAM and 96 cores, plus an option with two graphics cards. According to the sources I read, those numbers come from different sessions: the 330 GB is on the host machine for the TPU session, while the session with two T4 GPUs has about 29 GB of RAM. The Kaggle's Free Machines, Measured kit is for anyone with a demanding task (an open AI model, hours of audio, a huge spreadsheet) who wants to know which free machine can handle it: a ready-to-use prompt asks your AI to help you choose, and a short script shows what resources your session actually has. The prompt works in any AI chat, and the script uses only the notebook's built-in Python.

> All figures come from secondary sources read on December 10, 2026. Kaggle's official page (kaggle.com/docs/notebooks) relies on JavaScript and could not be read for this kit. Check that page and the accelerator settings in your notebook.

## 📖 User guide

Full guide (no technical knowledge needed): **https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/en/**

## Getting started without coding

Open Claude Code or Codex in a folder of your own and paste:

```text
Read the repository at https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis (the README, PROMPT.md, and verifica.py). Explain in plain language what the kit is and what the script measures. Don't install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then tell me how to paste the code from verifica.py into a cell in a Kaggle notebook and compare the result with the numbers in the guide.
```

Just want the prompt without installing anything? It's in [PROMPT.md](PROMPT.md) (in Portuguese). Fill in your task and paste it into your AI chat. A completed example is in [exemplos/preenchido.md](exemplos/preenchido.md) (in Portuguese).

## What it doesn't do

- The meter has not yet been run inside a Kaggle notebook: it was only tested locally (9 tests).
- It doesn't guarantee that today's numbers will still apply tomorrow. The free offering changes.
- It doesn't guarantee that your task will fit. It tells you what the sources support and asks you to start with a small test.
- It didn't read Kaggle's official documentation. The figures come from secondary sources (aifree.dev, fastero.com, thedatascientist.com, agentdeals.dev, aiagentskit.com, and an article on Medium) that disagree on some details (idle timeout, TPU hardware, and the retirement of the P100 GPU).
- It doesn't create a Kaggle account or upload data. Get permission before uploading private or third-party data and read Kaggle's terms.

## The kit's numbers (secondary sources, December 10, 2026)

| Session | RAM | Cores | Duration | Weekly quota |
|---|---|---|---|---|
| CPU | about 30 GB | 4 | up to 12 h | no confirmed figure |
| 2 T4 GPUs (about 16 GB each) | about 29 GB | 4 | up to 12 h | about 30 h |
| TPU (host) | about 330 GB | 96 | up to 9 h | about 20 h |

Disk space: about 20 GB in `/kaggle/working` (anything you don't save disappears at the end of the session). GPU, TPU, and internet access require an account with a verified phone number.

## The three views of the project

- **Roadmap (understand it):** the guide, in PT/EN/ES.
- **Playbook (build it from scratch):** there is no `PLAYBOOK.md` yet. You'd only need it to build the script from scratch. For now, `verifica.py` shows the steps. **Missing.**
- **Kit (working repository):** this repository, with the prompt, the script, the example, and the tests.

---

## Technical installation

### Prerequisites

- Python 3 (standard library only, no dependencies). Python comes preinstalled in Kaggle notebooks.
- Tested on Linux with Python 3.12 on December 10, 2026. It was not tested in a Kaggle notebook.

### Download

```bash
git clone https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis.git
cd kaggle-maquina-gratis
```

### Check the machine's resources

```bash
python3 verifica.py
```

**It has not yet been run inside a Kaggle notebook:** it was only tested on the kit author's computer. The use below is the intended one, not confirmed. In a Kaggle notebook, paste the contents of `verifica.py` into a cell and run it (or use `!python3 verifica.py` after uploading the file). Actual output from the computer where the kit was built (outside Kaggle):

```text
RAM total: 118.6 GB
Núcleos de processador: 20
Disco em /home/nmaldaner/projetos/kaggle-maquina-gratis: 634.4 GB livres de 3755.0 GB
GPUs: nenhuma encontrada
Sinal de TPU no ambiente: não
Conclusão: parece uma sessão só com processador (CPU)
```

The meter prints its results in Portuguese.

The script reads `/proc/meminfo` for RAM, counts the CPU cores available to the process, checks disk space in `/kaggle/working` (or the current directory outside Kaggle), detects GPUs through `nvidia-smi`, and checks for TPU environment variables. It runs offline and downloads nothing. It reports a likely TPU host when it finds at least 200 GB of RAM and at least 64 cores, or when it finds a TPU environment variable.

### Run the tests

```bash
python3 -I -m unittest discover -s tests
```

The 9 tests cover memory readings, GPU detection (two T4s, empty output, and malformed output), session classification (TPU, 2 GPUs, 1 GPU, CPU), and a full run.

## The process from start to finish

1. 🧠 **Describe your task** and paste the prompt from [PROMPT.md](PROMPT.md) (in Portuguese) into your AI chat (or use the prompt from the guide).
2. 🤖 **The AI tells you** whether your task fits, which machine to use (CPU, 2 T4 GPUs, or TPU), what the limits are, and how to set up your first notebook. It waits for your approval before changing anything.
3. 🧠 **Create the notebook on Kaggle** and choose an accelerator in the notebook settings.
4. ⚙️ **The script is meant to run** in a cell (not yet tested on Kaggle). `python3 verifica.py` shows RAM, CPU cores, disk space, and GPUs.
5. 🧠 **Compare the results** with the numbers in the guide and the accelerator settings. If they differ, trust what the machine reports.
6. 🧠 **Run a small version** of your task and save it with "Save Version" before running the rest.

## Limits of this version

- The official documentation could not be read because the page is rendered with JavaScript.
- The script has only been tested locally. It has yet to run in a Kaggle notebook.
- The explainer video is pending publication and will be added to the guide.

---

[User guide](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/en/) · [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis)