# Pedido pronto: a minha tarefa cabe no Kaggle grátis?

Cole no chat da sua IA (ChatGPT, Claude ou outra), preenchendo a linha "Minha tarefa":

```
Quero saber se a minha tarefa cabe na máquina grátis do Kaggle (kaggle.com, notebooks). Responda em linguagem simples, sem jargão.

Minha tarefa: <descreva o que quer fazer; por exemplo: rodar um modelo de IA aberto, transcrever horas de áudio, abrir uma planilha enorme>
O que eu tenho hoje: <computador, memória se souber, se tem placa de vídeo>

Regras:
1. Diga em uma frase se cabe, se cabe com ressalva ou se não cabe.
2. Escolha UMA aceleradora e diga por quê: só processador (CPU), 2 GPUs T4, ou TPU. TPU só serve para código escrito para ela (JAX, TensorFlow ou PyTorch/XLA); se a minha tarefa não é isso, não indique TPU.
3. Use só estes números, que são de fontes secundárias lidas em 10/12/2026 e podem ter mudado: CPU com cerca de 30 GB de RAM e 4 núcleos; 2 GPUs T4 (cerca de 16 GB cada) com cerca de 29 GB de RAM e 4 núcleos, sessão de até 12 h e cota de cerca de 30 h por semana; TPU com sessão de até 9 h e cota de cerca de 20 h por semana, e um computador hospedeiro com cerca de 330 GB de RAM e 96 núcleos (isso é do TPU, não das GPUs); disco de cerca de 20 GB para guardar o que fica. Diga que eu devo conferir tudo na tela de aceleradores do meu notebook no Kaggle.
4. Liste os limites que se aplicam à minha tarefa: cota semanal, sessão que acaba, o que não foi salvo some, conta com telefone verificado para GPU, TPU e internet, termos de uso do Kaggle, dados privados ou sensíveis (não suba).
5. Monte o roteiro do meu primeiro notebook em 5 passos curtos: criar o notebook, escolher a aceleradora, rodar o verifica.py (ou colar o código dele numa célula) para medir a máquina, rodar uma versão pequena da tarefa, salvar com "Save Version".
6. Não invente número, preço, cota nem recurso. Se faltar informação, pergunte antes.
7. NÃO crie conta, NÃO instale nada e NÃO mude nada no meu computador antes de eu dizer sim.
```

Para medir a máquina de verdade, rode o [verifica.py](verifica.py) (veja o README). Um exemplo preenchido está em [exemplos/](exemplos/).
