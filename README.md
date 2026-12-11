# kaggle-maquina-gratis

[![Kaggle grátis, medido: descubra qual máquina grátis cabe na sua tarefa](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**330 GB de graça? Em parte. São duas máquinas, não uma. Meça a sua antes de usar.** Um vídeo diz que o Google dá de graça, no Kaggle, um computador com 330 GB de RAM e 96 núcleos e também uma opção com duas placas de vídeo. Pelas fontes que li, esses números são de sessões diferentes: os 330 GB são do computador hospedeiro da sessão com TPU, e as duas placas de vídeo (T4) vêm com cerca de 29 GB de RAM. O kit Kaggle grátis, medido é para quem tem uma tarefa pesada (modelo de IA aberto, horas de áudio, planilha enorme) e quer saber qual máquina grátis cabe nela: um pedido pronto faz a sua IA dizer isso, e um medidor de poucas linhas mostra o que a sua sessão tem de verdade. O pedido funciona em qualquer chat de IA; o medidor usa só o Python do notebook.

> Todos os números vêm de fontes secundárias lidas em 10/12/2026. A página oficial do Kaggle (kaggle.com/docs/notebooks) depende de JavaScript e não pôde ser lida por este kit: confira lá e na tela de aceleradores do seu notebook.

## 📖 Guia de uso

Guia completo (sem nada técnico): **https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/**

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis (o README, o PROMPT.md e o verifica.py). Me explique em linguagem simples o que é o kit e o que o medidor mostra. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois me diga como colar o código do verifica.py numa célula de um notebook do Kaggle e como comparar o resultado com os números do guia.
```

Quer só o pedido, sem instalar nada? Ele está no [PROMPT.md](PROMPT.md): cole no chat da sua IA, preenchendo a sua tarefa. Um exemplo preenchido está em [exemplos/preenchido.md](exemplos/preenchido.md).

## O que ele não faz

- O medidor ainda não foi rodado dentro de um notebook do Kaggle: só foi testado localmente (9 testes).
- Não garante que os números de hoje serão os de amanhã: a oferta grátis muda.
- Não garante que a sua tarefa cabe: diz o que as fontes sustentam e manda testar em pequeno.
- Não leu a documentação oficial do Kaggle: os números são de fontes secundárias (aifree.dev, fastero.com, thedatascientist.com, agentdeals.dev, aiagentskit.com e um artigo no Medium), que divergem em alguns pontos (tempo ocioso, hardware do TPU, aposentadoria da placa P100).
- Não cria conta no Kaggle nem sobe dados. Dado privado ou de terceiros não deve subir sem permissão; leia os termos do Kaggle.

## Os números do kit (fontes secundárias, 10/12/2026)

| Sessão | RAM | Núcleos | Duração | Cota por semana |
|---|---|---|---|---|
| CPU | cerca de 30 GB | 4 | até 12 h | sem número firme |
| 2 GPUs T4 (cerca de 16 GB cada) | cerca de 29 GB | 4 | até 12 h | cerca de 30 h |
| TPU (hospedeiro) | cerca de 330 GB | 96 | até 9 h | cerca de 20 h |

Disco: cerca de 20 GB guardados em `/kaggle/working` (o que não for salvo some no fim da sessão). GPU, TPU e internet pedem conta com telefone confirmado.

## As três visões do projeto

- **Roadmap (entender):** o guia, em PT/EN/ES.
- **Playbook (construir do zero):** ainda não existe `PLAYBOOK.md`. Faltaria só se alguém quisesse montar o medidor do zero; hoje o `verifica.py` já é o passo a passo. **Falta.**
- **Kit (repo funcional):** este repositório, com o pedido, o medidor, o exemplo e os testes.

---

## Instalação técnica

### Pré-requisitos

- Python 3 (só a biblioteca padrão; nenhuma dependência). Num notebook do Kaggle, o Python já vem instalado.
- Testado em Linux com Python 3.12, em 10/12/2026. Não foi testado dentro de um notebook do Kaggle.

### Baixar

```bash
git clone https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis.git
cd kaggle-maquina-gratis
```

### Medir a máquina

```bash
python3 verifica.py
```

**Ainda não foi rodado dentro de um notebook do Kaggle:** só foi testado no computador de quem fez o kit. A forma de uso abaixo é a pretendida, não confirmada. Num notebook do Kaggle, cole o conteúdo do `verifica.py` numa célula e execute (ou use `!python3 verifica.py` depois de enviar o arquivo). Saída de verdade, no computador onde o kit foi construído (não é uma máquina do Kaggle):

```text
RAM total: 118.6 GB
Núcleos de processador: 20
Disco em /home/nmaldaner/projetos/kaggle-maquina-gratis: 634.4 GB livres de 3755.0 GB
GPUs: nenhuma encontrada
Sinal de TPU no ambiente: não
Conclusão: parece uma sessão só com processador (CPU)
```

O medidor lê `/proc/meminfo` (RAM), os núcleos disponíveis ao processo, o disco de `/kaggle/working` (ou da pasta atual fora do Kaggle), as placas de vídeo pelo `nvidia-smi` e variáveis de ambiente de TPU. Não baixa nada e não usa internet. A conclusão "parece host de TPU" aparece quando a RAM é de 200 GB ou mais com 64 núcleos ou mais, ou quando há variável de TPU no ambiente.

### Rodar os testes

```bash
python3 -I -m unittest discover -s tests
```

9 testes: leitura de memória, leitura das placas de vídeo (duas T4, vazio e lixo), as conclusões (TPU, 2 GPUs, 1 GPU, CPU) e a execução completa.

## O processo, do início ao fim

1. 🧠 **Você descreve a tarefa** e cola o pedido do [PROMPT.md](PROMPT.md) na sua IA (ou o pedido do guia).
2. 🤖 **A IA responde** se cabe, em qual máquina (CPU, 2 GPUs T4 ou TPU), quais são os limites e o roteiro do primeiro notebook, sem mudar nada antes do seu sim.
3. 🧠 **Você cria o notebook no Kaggle** e escolhe a aceleradora na tela do notebook.
4. ⚙️ **O medidor foi feito para rodar** numa célula (ainda não testado no Kaggle): `python3 verifica.py` mostra RAM, núcleos, disco e placas de vídeo.
5. 🧠 **Você compara** com os números do guia e com a tela de aceleradores. Se forem outros, vale o que a máquina mostrou.
6. 🧠 **Você roda uma versão pequena** da tarefa e salva com "Save Version" antes de rodar o resto.

## Limites desta versão

- Sem leitura da documentação oficial (página renderizada por JavaScript).
- O medidor não foi executado dentro de um notebook do Kaggle; os testes são locais.
- Vídeo explicativo: ainda não publicado (entra no guia depois).

---

[Guia](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/) · [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis)
