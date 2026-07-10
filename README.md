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

Los pesos preentrenados, checkpoints y audio generado necesarios para reproducir completamente
los experimentos se encuentran en el entorno JupyterHub de la UPM
(`/home/jovyan/David_TFM_Pataka/`). Este repositorio documenta el código y los resultados
agregados derivados de dichos experimentos.

Dependencias: ver `src/QGAN/QVocoder/requirements_final.txt` como referencia parcial.
*(Pendiente: generar un `requirements.txt` / `environment.yml` consolidado para el proyecto completo.)*

## Cita

Si utilizas este código, por favor cita el TFM correspondiente (UPM, MUIA, 2026).
