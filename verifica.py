#!/usr/bin/env python3
"""Mede a máquina onde roda: RAM, núcleos, disco, GPUs e se parece host de TPU.

Uso (no seu computador ou numa célula de notebook do Kaggle):
    python3 verifica.py

Só biblioteca padrão. Não baixa nada, não usa internet. Imprime o que a máquina
tem de verdade, para você comparar com o que um vídeo promete.
"""
import os
import shutil
import subprocess
import sys


def parse_meminfo(texto):
    """Lê o texto de /proc/meminfo e devolve a RAM total em GB (1 GB = 1024**3 bytes)."""
    for linha in texto.splitlines():
        if linha.startswith("MemTotal:"):
            partes = linha.split()
            kb = int(partes[1])
            return round(kb * 1024 / 1024**3, 1)
    return None


def parse_nvidia_smi(texto):
    """Lê a saída de `nvidia-smi --query-gpu=name,memory.total --format=csv,noheader,nounits`.

    Devolve uma lista de (nome, memória em GB).
    """
    gpus = []
    for linha in texto.strip().splitlines():
        if "," not in linha:
            continue
        nome, mem = linha.rsplit(",", 1)
        try:
            gb = round(int(mem.strip()) / 1024, 1)
        except ValueError:
            continue
        gpus.append((nome.strip(), gb))
    return gpus


def classifica(ram_gb, nucleos, gpus, tpu_no_ambiente=False):
    """Diz em uma frase que tipo de máquina é, pelos números medidos."""
    if tpu_no_ambiente or (ram_gb is not None and ram_gb >= 200 and nucleos >= 64):
        return "parece o computador hospedeiro de uma sessão com TPU (muita RAM e muitos núcleos)"
    if len(gpus) >= 2:
        return "parece uma sessão com %d GPUs (RAM e núcleos de máquina comum)" % len(gpus)
    if len(gpus) == 1:
        return "parece uma sessão com 1 GPU"
    return "parece uma sessão só com processador (CPU)"


def ler_ram():
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            return parse_meminfo(f.read())
    except OSError:
        return None


def ler_nucleos():
    try:
        return len(os.sched_getaffinity(0))
    except AttributeError:
        return os.cpu_count() or 0


def ler_disco():
    pasta = "/kaggle/working" if os.path.isdir("/kaggle/working") else os.getcwd()
    uso = shutil.disk_usage(pasta)
    return pasta, round(uso.free / 1024**3, 1), round(uso.total / 1024**3, 1)


def ler_gpus():
    if not shutil.which("nvidia-smi"):
        return []
    try:
        saida = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=20, check=False,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    return parse_nvidia_smi(saida)


def tem_tpu():
    chaves = ("TPU_NAME", "COLAB_TPU_ADDR", "TPU_WORKER_ID", "XRT_TPU_CONFIG")
    return any(os.environ.get(c) for c in chaves)


def main():
    ram = ler_ram()
    nucleos = ler_nucleos()
    pasta, livre, total = ler_disco()
    gpus = ler_gpus()
    tpu = tem_tpu()
    print("RAM total: %s GB" % (ram if ram is not None else "não consegui ler"))
    print("Núcleos de processador: %d" % nucleos)
    print("Disco em %s: %s GB livres de %s GB" % (pasta, livre, total))
    if gpus:
        for i, (nome, gb) in enumerate(gpus):
            print("GPU %d: %s, %s GB" % (i, nome, gb))
    else:
        print("GPUs: nenhuma encontrada")
    print("Sinal de TPU no ambiente: %s" % ("sim" if tpu else "não"))
    print("Conclusão: %s" % classifica(ram, nucleos, gpus, tpu))
    return 0


if __name__ == "__main__":
    sys.exit(main())
