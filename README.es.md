# kaggle-maquina-gratis

[![Kaggle gratis, puesto a prueba: descubre qué máquina gratuita sirve para tu tarea](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**¿330 GB gratis? En parte. Son dos máquinas, no una. Mide la tuya antes de usarla.** Un video dice que Google ofrece gratis en Kaggle una computadora con 330 GB de RAM y 96 núcleos, además de una opción con dos tarjetas gráficas. Según las fuentes que leí, esas cifras corresponden a sesiones distintas: los 330 GB son de la computadora anfitriona de la sesión con TPU, y las dos tarjetas gráficas (T4) vienen con unos 29 GB de RAM. El kit Kaggle gratis, puesto a prueba es para quien tiene una tarea exigente (un modelo de IA abierto, horas de audio, una hoja de cálculo enorme) y quiere saber qué máquina gratuita le sirve: una petición lista para usar hace que tu IA te lo diga, y un medidor de pocas líneas muestra los recursos que tiene realmente tu sesión. La petición funciona en cualquier chat de IA; el medidor solo usa el Python del notebook.

> Todas las cifras provienen de fuentes secundarias consultadas el 10/12/2026. La página oficial de Kaggle (kaggle.com/docs/notebooks) depende de JavaScript y este kit no pudo leerla: comprueba las cifras allí y en la pantalla de aceleradores de tu notebook.

## 📖 Guía de uso

Guía completa (sin tecnicismos): **https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/es/**

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega esto:

```text
Lee el repositorio https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis (el README, PROMPT.md y verifica.py). Explícame en lenguaje sencillo qué es el kit y qué muestra el medidor. No instales ni cambies nada hasta que te dé el visto bueno. Cuando te lo dé: descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que se han superado. Después dime cómo pegar el código de verifica.py en una celda de un notebook de Kaggle y cómo comparar el resultado con las cifras de la guía.
```

¿Solo quieres la petición, sin instalar nada? Está en [PROMPT.md](PROMPT.md) (en portugués): pégala en el chat de tu IA y añade los detalles de tu tarea. En [exemplos/preenchido.md](exemplos/preenchido.md) (en portugués) hay un ejemplo completo.

## Qué no hace

- El medidor aún no se ha ejecutado dentro de un notebook de Kaggle: solo se probó localmente (9 pruebas).
- No garantiza que las cifras de hoy sean las de mañana: la oferta gratuita cambia.
- No garantiza que la máquina pueda con tu tarea: indica qué respaldan las fuentes y te pide que hagas una prueba a pequeña escala.
- No consultó la documentación oficial de Kaggle: las cifras provienen de fuentes secundarias (aifree.dev, fastero.com, thedatascientist.com, agentdeals.dev, aiagentskit.com y un artículo en Medium), que discrepan en algunos puntos (tiempo de inactividad, hardware de la TPU y retirada de la tarjeta P100).
- No crea una cuenta en Kaggle ni sube datos. No subas datos privados o de terceros sin permiso; lee las condiciones de Kaggle.

## Las cifras del kit (fuentes secundarias, 10/12/2026)

| Sesión | RAM | Núcleos | Duración | Cuota semanal |
|---|---|---|---|---|
| CPU | unos 30 GB | 4 | hasta 12 h | sin cifra confirmada |
| 2 GPU T4 (unos 16 GB cada una) | unos 29 GB | 4 | hasta 12 h | unas 30 h |
| TPU (anfitrión) | unos 330 GB | 96 | hasta 9 h | unas 20 h |

Disco: unos 20 GB de almacenamiento en `/kaggle/working` (lo que no guardes se pierde al terminar la sesión). Para usar GPU, TPU e internet necesitas una cuenta con el número de teléfono verificado.

## Las tres perspectivas del proyecto

- **Roadmap (entender):** la guía, en PT/EN/ES.
- **Playbook (construir desde cero):** todavía no existe `PLAYBOOK.md`. Solo haría falta si alguien quisiera montar el medidor desde cero; por ahora, `verifica.py` ya sirve de guía paso a paso. **Pendiente.**
- **Kit (repositorio funcional):** este repositorio, con la petición, el medidor, el ejemplo y las pruebas.

---

## Instalación técnica

### Requisitos previos

- Python 3 (solo la biblioteca estándar; sin dependencias). En un notebook de Kaggle, Python ya viene instalado.
- Probado en Linux con Python 3.12 el 10/12/2026. No se ha probado dentro de un notebook de Kaggle.

### Descargar

```bash
git clone https://github.com/linnoff88-dev/arckhe-kaggle-maquina-gratis.git
cd kaggle-maquina-gratis
```

### Medir la máquina

```bash
python3 verifica.py
```

**Aún no se ha ejecutado dentro de un notebook de Kaggle:** solo se probó en la computadora de quien hizo el kit. El uso de abajo es el previsto, no confirmado. En un notebook de Kaggle, pega el contenido de `verifica.py` en una celda y ejecútalo (o usa `!python3 verifica.py` después de subir el archivo). Salida real de la computadora donde se creó el kit (no es una máquina de Kaggle):

```text
RAM total: 118.6 GB
Núcleos de processador: 20
Disco em /home/nmaldaner/projetos/kaggle-maquina-gratis: 634.4 GB livres de 3755.0 GB
GPUs: nenhuma encontrada
Sinal de TPU no ambiente: não
Conclusão: parece uma sessão só com processador (CPU)
```

El medidor imprime sus resultados en portugués.

El medidor consulta `/proc/meminfo` (RAM), los núcleos disponibles para el proceso, el espacio en disco de `/kaggle/working` (o de la carpeta actual fuera de Kaggle), las tarjetas gráficas mediante `nvidia-smi` y las variables de entorno de TPU. No descarga nada ni usa internet. La conclusión «parece un anfitrión de TPU» aparece cuando hay al menos 200 GB de RAM y 64 núcleos, o cuando existe una variable de entorno de TPU.

### Ejecutar las pruebas

```bash
python3 -I -m unittest discover -s tests
```

9 pruebas: lectura de la memoria, detección de tarjetas gráficas (dos T4, salida vacía y salida inválida), conclusiones (TPU, 2 GPU, 1 GPU, CPU) y ejecución completa.

## El proceso, de principio a fin

1. 🧠 **Describes la tarea** y pegas la petición de [PROMPT.md](PROMPT.md) (en portugués) en tu IA (o usas la petición de la guía).
2. 🤖 **La IA responde** si la tarea es viable, en qué máquina (CPU, 2 GPU T4 o TPU), cuáles son los límites y qué pasos seguir para el primer notebook, sin cambiar nada hasta que le des el visto bueno.
3. 🧠 **Creas el notebook en Kaggle** y eliges el acelerador en la pantalla del notebook.
4. ⚙️ **El medidor está hecho para ejecutarse** en una celda (aún no probado en Kaggle): `python3 verifica.py` muestra la RAM, los núcleos, el espacio en disco y las tarjetas gráficas.
5. 🧠 **Comparas el resultado** con las cifras de la guía y con la pantalla de aceleradores. Si las cifras difieren, toma las que mostró la máquina.
6. 🧠 **Ejecutas una versión pequeña** de la tarea y la guardas con "Save Version" antes de ejecutar el resto.

## Límites de esta versión

- La documentación oficial quedó sin consultar (la página se renderiza con JavaScript).
- El medidor no se ejecutó dentro de un notebook de Kaggle; las pruebas se hicieron en local.
- Video explicativo: pendiente de publicación (se añadirá a la guía más adelante).

---

[Guía](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis/guia/es/) · [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-kaggle-maquina-gratis)