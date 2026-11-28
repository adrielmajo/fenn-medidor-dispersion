# 🎯 Medidor de dispersión: plugin para Fenn

Mide cuántas veces saltas de una app a otra: de «foco total» a «modo ardilla», con tu racha de foco.

*[Read in English](README.md)*

La interfaz está en español e inglés: sigue el idioma de Windows y se cambia con los botones
**English / Español** al pie de la página del plugin.

Plugin para la notch de [Fenn](https://fenn.click) (Windows). Id del plugin: `vd-foco`.

## Qué hace

No mide **cuánto** tiempo pasas en cada app, sino **cómo** trabajas: cuántas veces cambias de ventana.

| Cambios en 10 min | Estado |
|---|---|
| menos de 10 | 🟢 **FOCO TOTAL** |
| 10 – 24 | 🔵 **CONCENTRADO** |
| 25 – límite | 🟠 **DISPERSO** |
| a partir del límite (40) | 🔴 **MODO ARDILLA** |

- **Tile**: un anillo con los cambios de los últimos 10 minutos y tu racha de foco actual.
- **Página**: estado, cambios por minuto de la última hora, en qué app estás y desde cuándo,
  **mejor racha del día** (a qué hora y en qué app), cambios de hoy y dónde más tiempo pasas.
- **Aviso**: si llegas al límite, la notch se abre con un toque amable (como mucho una vez cada 15 min).

## Detalles

- **Racha de foco**: tiempo seguido con 6 cambios o menos cada 5 minutos. Se corta si te dispersas o te vas más de 5 min.
- Límite del aviso: 25, 40 o 60 cambios. Los avisos se pueden apagar.
- No cuenta la barra de tareas, el menú Inicio ni la propia Fenn.

## Requisitos

- Windows 10 u 11 con [Fenn](https://fenn.click) 0.6 o posterior.
- [Python 3.8+](https://www.python.org/downloads/windows/) disponible como `python` en el PATH.
- Nada más: solo usa la biblioteca estándar de Python.

## Instalación

**Desde Fenn (recomendado)**

1. En Fenn, abre la sección de **Plugins** y elige instalar desde un enlace de GitHub.
2. Pega la dirección de este repositorio: `https://github.com/adrielmajo/fenn-medidor-dispersion`.
3. Acepta el aviso: los plugins se ejecutan con tus permisos, como cualquier programa.

**A mano**

1. Descarga el ZIP de la última versión (**Releases**) o pulsa **Code → Download ZIP**.
2. Copia la carpeta en `%APPDATA%\Fenn\plugins\vd-foco` (el nombre de la carpeta tiene que ser `vd-foco`).
3. Fenn la detecta sola en unos segundos. Si no, reinícialo.

Para desinstalar, borra `%APPDATA%\Fenn\plugins\vd-foco` y sus datos en `%APPDATA%\Fenn\plugin-data\vd-foco`.

## Archivos

| Archivo | Para qué |
|---|---|
| `LICENSE` | GNU GPL v3.0 |
| `README.es.md` | Este documento |
| `README.md` | Este documento en inglés |
| `THIRD-PARTY-NOTICES.txt` | Licencia MIT del SDK `fenn.py` |
| `fenn.py` | SDK de plugins de Fenn para Python (MIT) |
| `i18n.py` | Textos de la interfaz en inglés y español |
| `main.py` | El plugin (lógica y vistas de la notch) |
| `plugin.toml` | Manifiesto que lee Fenn (nombre, icono, comando, tamaño) |
| `win.py` | Utilidades de Windows con ctypes (ventanas, inactividad, portapapeles, papelera) |

## Privacidad

Solo guarda nombres de apps y contadores, en tu PC. No hay conexiones de red.

## Licencia

Código bajo **GNU GPL v3.0** (ver [LICENSE](LICENSE)). El archivo `fenn.py` es el SDK de plugins de Fenn,
distribuido bajo licencia MIT (ver [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)).

Plugin no oficial: no está afiliado a Fenn ni a sus autores.
