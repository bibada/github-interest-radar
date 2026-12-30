# GitHub Interest Radar — Dein wöchentlicher Überblick

**Deine Interessen. Deine nächste Open-Source-Entdeckung.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

Finde zuletzt aktive GitHub-Projekte zu deinen Themen und erstelle einen wöchentlichen Überblick in Markdown, HTML und JSON. Das Python-Werkzeug läuft lokal oder sammelt und speichert die Ergebnisse per GitHub Actions in deinem Repository.

**Python 3.11+ · Keine externen Laufzeitabhängigkeiten · Windows / macOS / Linux · MIT**

[Aktuellen Bericht mit echten Daten lesen](../reports/latest.md) · [Demobericht ansehen](../examples/demo-report.md)

## Funktionen

- Nach Themen, Suchbegriffen, primärer Programmiersprache, Mindestzahl an Stars und Aktivität filtern.
- Doppelte Projekte entfernen und Themen bei der Auswahl abwechseln.
- Quelllinks, Originalbeschreibungen und Auswahlbegründungen in der gewählten Oberflächensprache anzeigen.
- Im HTML-Bericht suchen, nach Themen filtern und lokale Favoriten speichern.
- Star-Veränderungen mit dem tatsächlichen Beobachtungszeitraum anzeigen; beim ersten Lauf nichts hochrechnen.

## Direkt ausprobieren

Installiere Python 3.11+ und Git und führe diese Befehle aus:

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Unter Windows lässt sich auch demo.bat öffnen. Stars, Daten und Repository-IDs der Demo sind synthetisch; die Links führen zu echten Projekten. Die Demo nutzt einen getrennten Verlauf und bildet keine aktuelle Beliebtheit ab.

**Die Dokumentation und der interaktive HTML-Bericht sind in acht Sprachen verfügbar.** Die Sprachauswahl oben ändert auch Begründungen, Datumsangaben und Zahlen. Der Browser merkt sich die Auswahl, wenn Speicher verfügbar ist. Beschreibungen, eigene Titel und eigene Themenbezeichnungen bleiben unverändert. CLI-Meldungen und Markdown-Berichte sind weiterhin auf Chinesisch.

[Aktueller Online-Bericht](https://bibada.github.io/github-interest-radar/) · [Interaktive Demo](https://bibada.github.io/github-interest-radar/demo.html) · [Veröffentlichung einrichten, auf Englisch](ONLINE.md)

Der Online-Bericht zeigt eine datierte Erfassung; die Demo kennzeichnet synthetische Daten. Suche, Filter, Favoriten und Sprache laufen im Browser. Besuchertoken oder neue GitHub-API-Suchen sind nicht erforderlich.

## Eigenen Bericht erstellen

Ersetze config.json vollständig durch dieses Beispiel oder passe die entsprechenden Felder in der bestehenden Datei an:

```json
{
  "title": "Mein GitHub-Überblick",
  "interests": [
    {
      "name": "KI-Werkzeuge",
      "query": "topic:ai"
    },
    {
      "name": "Entwicklerwerkzeuge",
      "query": "topic:developer-tools"
    },
    {
      "name": "Automatisierung",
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

language filtert die primäre Programmiersprache, etwa Python, und wählt keine Oberflächensprache. Mit exclude_seen: true werden bereits vorgestellte Projekte übersprungen.

```console
python radar.py --open
```

## Ausgabedateien

| Datei | Verwendung |
| --- | --- |
| `reports/latest.md` | Aktuellen Bericht direkt auf GitHub lesen |
| `reports/latest.html` | Herunterladen, durchsuchen, filtern und Favoriten verwalten |
| `reports/latest.json` | Strukturierte Daten für andere Werkzeuge |
| `data/history.json` | Star-Beobachtungen und IDs bereits vorgestellter Projekte |

Favoriten bleiben im aktuellen Browser. Sie werden weder mit GitHub-Stars noch mit anderen Geräten synchronisiert. Beim Öffnen lokaler Dateien kann der Browser die Speicherung einschränken.

## Wöchentlich automatisieren

1. Erstelle einen Fork des Repositorys und bearbeite config.json.
2. Öffne Actions → Weekly Interest Radar, aktiviere bei Bedarf die Workflows des Forks und wähle Run workflow.
3. Der Workflow nutzt das von GitHub bereitgestellte GITHUB_TOKEN und committet Berichte und Beobachtungen.

Geplant für Montag um 01:17 UTC beziehungsweise 09:17 UTC+8. GitHub kann Ausführungen verzögern; Repository-Regeln oder Branch-Schutz können automatische Commits verhindern.

Kandidaten stammen aus GitHub Search. Pro Thema wird nur die erste nach Aktualisierung sortierte Ergebnisseite erfasst. Dies ist keine offizielle Trending-Liste. Gesamt-Stars, kürzliche Pushes und Themenübereinstimmungen fließen in die Bewertung ein; anschließend werden die Themen abwechselnd berücksichtigt. Star-Veränderungen nennen den tatsächlichen Vergleichszeitraum.

## Details und Mitarbeit

[Auswahlverfahren im Detail, auf Englisch](../README.md#how-selection-works) · [Vollständige Anleitung, auf Chinesisch](guide.zh-CN.md)

Verbesserte Übersetzungen, reproduzierbare Fehlerberichte und kleine, klar abgegrenzte Beiträge sind willkommen.

[Leitfaden für Beiträge](../CONTRIBUTING.md) · [Problem melden oder Idee vorschlagen](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). Der Code steht unter der MIT-Lizenz. Für referenzierte Projekte und Metadaten gelten die jeweiligen Lizenzen.
