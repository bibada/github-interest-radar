# GitHub Interest Radar — Tu selección semanal

**Tus intereses, tu próximo descubrimiento de código abierto.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

Descubre proyectos de GitHub con actividad reciente que coincidan con tus temas y genera una selección semanal en Markdown, HTML y JSON. Ejecútalo localmente o deja que GitHub Actions recopile y guarde los resultados en tu repositorio.

**Python 3.11+ · Sin dependencias de terceros en tiempo de ejecución · Windows / macOS / Linux · MIT**

[Leer la última selección real](../reports/latest.md) · [Ver una demostración](../examples/demo-report.md)

## Qué ofrece

- Filtros por tema, palabras clave, lenguaje principal, Stars mínimas y actividad reciente.
- Eliminación de duplicados y selección por turnos entre temas.
- Enlaces originales, descripciones sin traducir y motivos en el idioma de la interfaz.
- Búsqueda, filtros y favoritos locales en el informe HTML.
- Variaciones de Stars con su intervalo real de observación, sin estimaciones en la primera ejecución.

## Pruébalo

Instala Python 3.11+ y Git y ejecuta:

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

En Windows también puedes abrir demo.bat. Las Stars, fechas e identificadores de la demostración son sintéticos; los enlaces apuntan a proyectos reales. El historial de demostración está separado y no representa la popularidad actual.

**La documentación y el informe HTML interactivo están disponibles en ocho idiomas.** El selector superior cambia también los motivos de selección, las fechas y los números. El navegador recuerda la elección cuando puede guardarla. Las descripciones, los títulos personalizados y los nombres de temas personalizados conservan su texto original. Los mensajes del terminal y los informes Markdown siguen en chino.

[Selección real en línea](https://bibada.github.io/github-interest-radar/) · [Demo interactiva](https://bibada.github.io/github-interest-radar/demo.html) · [Configuración de publicación, en inglés](ONLINE.md)

La página real muestra una captura fechada; la demo identifica sus datos sintéticos. Búsqueda, filtros, favoritos e idioma funcionan en el navegador, sin un token del visitante ni nuevas búsquedas en la API de GitHub.

## Crea tu propia selección

Sustituye todo el contenido de config.json por este ejemplo o modifica los campos correspondientes del archivo existente:

```json
{
  "title": "Mi selección de GitHub",
  "interests": [
    {
      "name": "Herramientas de IA",
      "query": "topic:ai"
    },
    {
      "name": "Herramientas de desarrollo",
      "query": "topic:developer-tools"
    },
    {
      "name": "Automatización",
      "query": "topic:automation"
    }
  ],
  "language": "",
  "min_stars": 100,
  "active_days": 90,
  "max_items": 10,
  "candidates_per_interest": 30,
  "exclude_seen": false,
  "exclude_repos": []
}
```

language filtra el lenguaje de programación principal, como Python; no cambia el idioma de la interfaz. Usa exclude_seen: true para omitir proyectos ya presentados.

```console
python radar.py --open
```

## Archivos de salida

| Archivo | Uso |
| --- | --- |
| `reports/latest.md` | Última selección para leer en GitHub |
| `reports/latest.html` | Informe descargable con búsqueda, filtros y favoritos |
| `reports/latest.json` | Datos estructurados para otras herramientas |
| `data/history.json` | Observaciones de Stars e identificadores de proyectos ya presentados |

Los favoritos se guardan solo en el navegador actual. No se sincronizan con las Stars de GitHub ni con otros dispositivos; el navegador puede limitar su persistencia al abrir archivos locales.

## Automatiza la selección

1. Haz un fork del repositorio y edita config.json.
2. Abre Actions → Weekly Interest Radar; habilita los workflows del fork si se solicita y elige Run workflow.
3. El workflow utiliza el GITHUB_TOKEN de GitHub y guarda los informes y el historial mediante commits.

Programado cada lunes a las 01:17 UTC, equivalentes a las 09:17 UTC+8. GitHub puede retrasar las ejecuciones y las políticas del repositorio o la protección de ramas pueden bloquear los commits automáticos.

Los candidatos proceden de GitHub Search. Se obtiene solo la primera página ordenada por actualización de cada tema; no es la lista oficial de Trending. La puntuación considera las Stars totales, los push recientes y la coincidencia con los temas, y después se alternan los temas. Las variaciones muestran el intervalo realmente comparado.

## Más información y participación

[Método completo de selección, en inglés](../README.md#how-selection-works) · [Guía completa, en chino](guide.zh-CN.md)

Son bienvenidas las mejoras de traducción, los informes de errores reproducibles y las contribuciones pequeñas.

[Guía de contribución](../CONTRIBUTING.md) · [Informar de un problema o proponer una idea](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). El código tiene licencia MIT. Los proyectos referenciados y sus metadatos conservan sus respectivas licencias.
