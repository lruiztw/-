# Open Cloud Launcher (Minecraft)

Launcher modular de Minecraft diseñado por **Open Cloud** con enfoque en estética moderna, claridad visual y alto rendimiento.

## Características

- Login premium Microsoft/Xbox (flujo preparado para device code OAuth).
- Modo offline con nickname.
- Perfiles múltiples por usuario.
- Selector de versiones: vanilla, Forge, Fabric.
- Auto-update contra GitHub (mods, config, datapacks, resourcepacks, shaderpacks).
- Validación SHA256 por archivo.
- Rollback de versión.
- Detección de Java 17/21 y bootstrap de instalación.
- UI dark mode con estado de descarga, progreso y ajustes.

## Arquitectura

- **Backend (Python 3.11+)**: servicios modulares desacoplados.
- **UI (PySide6/Qt)**: interfaz moderna y reactiva.
- **Integración GitHub**: consumo de API de releases/contents + manifest versionado.

### Módulos principales

- `auth`: login premium/offline.
- `profiles`: persistencia de perfiles.
- `updater`: comparación local/remoto, delta update, rollback.
- `github`: cliente API GitHub.
- `security`: hash SHA256 y validación de integridad.
- `java`: detección y validación de runtime Java.
- `core`: orquestación de launch, settings y logs.

## Estructura del proyecto

```txt
opencloud-launcher/
├─ backend/
│  └─ opencloud_launcher/
├─ ui/
│  ├─ main_window.py
│  └─ styles.qss
├─ installer/
│  ├─ install.sh
│  └─ install.ps1
├─ repo-template/
│  ├─ mods/
│  ├─ config/
│  ├─ datapacks/
│  ├─ resourcepacks/
│  ├─ shaderpacks/
│  ├─ versions.json
│  └─ manifest.json
└─ README.md
```

## Inicio rápido

```bash
cd opencloud-launcher
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m backend.opencloud_launcher.main
```

## Repositorio de modpack en GitHub

El launcher asume una estructura de repo como la carpeta `repo-template/`.

- `manifest.json`: versión global, canal y hash por archivo.
- `versions.json`: historial para rollback.

## Seguridad

- Todo archivo descargado se valida con SHA256 declarado en `manifest.json`.
- Si falla hash: se descarta, reintenta y deja trazabilidad en logs.

## Notas

Este proyecto es un **código base conceptual** listo para extenderse a producción (autenticación MSAL completa, ejecución real de Minecraft y empaquetado binario).
