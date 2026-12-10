# Exemplo preenchido (resposta ilustrativa)

Este arquivo mostra como o pedido do [PROMPT.md](../PROMPT.md) fica preenchido e o tipo de resposta que se espera. A resposta abaixo foi escrita à mão para ilustrar o formato, não é saída de uma IA, e os números são os de fontes secundárias lidas em 10/12/2026.

## O que a pessoa preencheu

- **Minha tarefa:** transcrever 6 horas de áudio de entrevistas com um modelo de voz aberto.
- **O que eu tenho hoje:** notebook antigo, 8 GB de RAM, sem placa de vídeo.

## A resposta esperada

1. **Cabe, com ressalva.** Transcrever com um modelo aberto cabe numa GPU grátis. A ressalva é a cota semanal e o tempo da sessão.
2. **Aceleradora: 2 GPUs T4.** Modelos de voz abertos rodam em GPU comum; TPU exige código escrito para ela, e não é o caso.
3. **Por quê:** a sessão com GPU dura até 12 h e tem cota de cerca de 30 h por semana (fonte secundária, 10/12/2026), bem mais que as 6 horas de áudio, se o modelo transcrever mais rápido que o tempo real. Confira na tela de aceleradores.
4. **Limites que se aplicam:** precisa de conta com telefone verificado para GPU e internet; o que não for salvo some no fim da sessão; entrevista com dado pessoal de terceiros não deve subir sem permissão.
5. **Roteiro do primeiro notebook:** (1) criar o notebook; (2) escolher "GPU T4 x2" e ligar a internet; (3) rodar o `verifica.py` e conferir RAM, núcleos e GPUs; (4) transcrever 5 minutos de áudio de teste; (5) salvar com "Save Version" e só então rodar o resto.

## O que a pessoa faz depois

Só diz "sim" se o roteiro fizer sentido. Antes do sim, a IA não cria conta nem instala nada.
