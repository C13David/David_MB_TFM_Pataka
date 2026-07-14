# TFM: Implementación y comparación de vocoders neuronales para la generación condicionada de voz sintética en sujetos sanos y pacientes con enfermedad de Parkinson

**Autor:** David Martín-Ortega Bustamante
**Programa:** Máster Universitario en Inteligencia Artificial (MUIA), UPM
**Tutor:** Alfonso Mateos Caballero — **Co-tutor:** Carlos Javier Pérez

## Descripción

Este repositorio contiene la implementación experimental del Trabajo Fin de Máster que compara
cuatro vocoders neuronales — **BigVSAN**, **QGAN (V2)**, **BridgeVoC** y **RNDVoC** — para la
reconstrucción de habla en tareas de diadococinesia (DDK) /pa-ta-ka/ en español, evaluados sobre
dos corpus clínicos: **PC-GITA** (10 HC + 10 PD) y **NeuroVoz** (6 HC + 6 PD). El eje experimental
central es la comparación entre entrenamiento desde cero (*scratch*) y transferencia *zero-shot*,
evaluada mediante las métricas PESQ, MCD, LSD y STOI.

## ⚠️ Qué NO contiene este repositorio (y por qué)

Por motivos de **privacidad de datos clínicos** y de **tamaño**, este repositorio **no incluye**:

- Audio original ni generado/reconstruido (`.wav`) de ningún sujeto de PC-GITA o NeuroVoz.
- Checkpoints/pesos entrenados de los modelos (`.ckpt`, `.pt`, y los `g_*`/`do_*` de BigVSAN/QGAN).
- Pesos preentrenados descargados de los repositorios oficiales.
- Logs de entrenamiento (TensorBoard).

Estos artefactos están disponibles únicamente en el entorno JupyterHub de la UPM utilizado durante
el desarrollo del TFM, y no se redistribuyen públicamente. Los identificadores de sujetos que
aparecen en los `filelists/` y `manifests/` (p. ej. `AVPEPUDEAC0001`, `HC_PATAKA_0036`) son códigos
de corpus, no datos de identificación personal; su inclusión en PC-GITA está autorizada
explícitamente por el acuerdo de uso de datos (DUA) del corpus.

## Qué SÍ contiene

- Código de entrenamiento, inferencia y evaluación para los cuatro vocoders.
- Notebooks de preparación de datos (normalización DDK, resampling).
- Filelists (splits train/val por corpus y grupo).
- Resultados agregados: manifests, tablas y figuras (`src/Version final/`).
- Métricas por grupo (HC/PD), agregadas — no por sujeto individual con datos sensibles cruzados.

## Estructura

```
preparacion_data/     Notebooks de normalización y resampling de audio DDK
src/
  BigVSAN/             Código, configs, filelists, scripts de entrenamiento/inferencia
  BridgeVoC/           Código, filelists, métricas; repo_oficial/ vendorizado (ver atribución)
  QGAN/                Código de entrenamiento (variante V2, ~0.29M parámetros)
  RNDVoC/              Código, filelists; repo_oficial/ vendorizado (ver atribución)
  Version final/       Manifests, tablas, figuras y notebook de resultados finales
```

## Atribución de código de terceros

### BridgeVoC
Basado en el código oficial de **BridgeVoC: Revitalizing Neural Vocoder from a Restoration
Perspective** (Andong Li, Tong Lei, Rilin Chen, Kai Li, Meng Yu, Xiaodong Li, Dong Yu,
Chengshi Zheng), IJCAI 2025 / extensión enviada a IEEE TPAMI.
Repositorio: https://github.com/Andong-Li-speech/BridgeVoC
Ver `src/BridgeVoC/repo_oficial/LICENSE` para los términos de la licencia original.

### RNDVoC
Basado en el código oficial de **RNDVoC** (Andong Li et al.), commit `f219eb5`.
Repositorio: https://github.com/Andong-Li-speech/RNDVoC
Licencia: **MIT** (ver `src/RNDVoC/repo_oficial/LICENSE`).
Adaptado por David Martín-Ortega para este TFM (scripts de entrenamiento/inferencia
ajustados a los corpus PC-GITA y NeuroVoz; sin modificaciones sustanciales de la arquitectura).

## Reproducibilidad

Este repositorio contiene el código y los resultados agregados. Para reproducir los experimentos
completos son necesarios tres tipos de elementos externos, no incluidos por privacidad y tamaño:

### 1. Corpus clínicos
- **PC-GITA**: solicitar acceso a través del acuerdo de uso de datos (DUA) correspondiente a la
  Universidad de Antioquia / grupo GITA. Los identificadores de sujeto usados en este repo
  (`filelists/pc_gita/`) siguen la nomenclatura oficial del corpus (`AVPEPUDEAC####`).
- **NeuroVoz**: solicitar acceso según el procedimiento del proveedor del corpus. Los
  identificadores usados en este repo (`HC_PATAKA_####`, `PD_PATAKA_####`) son códigos internos
  de este TFM, no los identificadores originales del corpus.

Una vez obtenido el audio, debe organizarse siguiendo la estructura esperada por los notebooks de
`preparacion_data/` (normalización DDK y resampling específico por vocoder).

### 2. Pesos preentrenados de los vocoders base
- **BigVSAN**: checkpoints oficiales (1M y 10M pasos, 24 kHz) disponibles en Zenodo, ver el
  repositorio oficial de BigVSAN para el enlace vigente.
- **BridgeVoC**: pesos preentrenados publicados en el repositorio oficial
  (https://github.com/Andong-Li-speech/BridgeVoC), sección de pesos/checkpoints.
- **RNDVoC**: pesos preentrenados publicados en el repositorio oficial
  (https://github.com/Andong-Li-speech/RNDVoC).
- **QGAN**: no parte de pesos preentrenados externos; se entrena desde cero (`scratch`) sobre los
  corpus clínicos con la configuración `config2_smalldata.json`.

Colocar los pesos descargados en las carpetas `pretrained/` correspondientes de cada vocoder
(excluidas de este repo vía `.gitignore`).

### 3. Checkpoints entrenados en este TFM
Los checkpoints resultantes del entrenamiento/fine-tuning sobre PC-GITA y NeuroVoz (carpetas
`runs/`, `fine_tuning/`, `inference_ckpts/`) se conservan en el entorno JupyterHub de la UPM
(`/home/jovyan/David_TFM_Pataka/`) y no se redistribuyen públicamente por tratarse de modelos
derivados de datos clínicos.

### Pasos generales para reproducir un experimento
1. Obtener y organizar el corpus correspondiente (ver punto 1).
2. Descargar los pesos preentrenados del vocoder base cuando aplique (ver punto 2).
3. Ejecutar el notebook/script de preparación de datos en `preparacion_data/`.
4. Ejecutar el script de entrenamiento correspondiente, por ejemplo:
   `src/BigVSAN/scripts/train_bigvsan_pcgita_hc.sh`
5. Ejecutar el script de inferencia equivalente, por ejemplo:
   `src/BigVSAN/scripts/infer_bigvsan_pcgita_hc.sh`
6. Calcular métricas con los scripts de `metrics/` o los notebooks `Metricas.ipynb` /
   `Resultados_finales.ipynb`.

Dependencias: ver `src/QGAN/QVocoder/requirements_final.txt` como referencia parcial.
*(Pendiente: generar un `requirements.txt` / `environment.yml` consolidado para el proyecto completo.)*

## Cita

Si utilizas este código, por favor cita el trabajo.
