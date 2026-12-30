# GitHub Interest Radar — Seu resumo semanal

**Seus interesses, sua próxima descoberta de código aberto.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

Descubra projetos do GitHub com atividade recente que correspondam aos seus temas e gere um resumo semanal em **Markdown, HTML e JSON**. Execute localmente ou deixe o GitHub Actions coletar e salvar os resultados no seu repositório.

**Python 3.11+ · Sem dependências de terceiros em tempo de execução · Windows / macOS / Linux · MIT**

[Ler o resumo real mais recente](../reports/latest.md) · [Ver a demonstração](../examples/demo-report.md)

## Recursos

- Filtre por tema, palavras-chave, linguagem principal, mínimo de Stars e atividade recente.
- Remova duplicatas e alterne entre os temas durante a seleção.
- Mantenha links de origem e descrições originais, com justificativas no idioma da interface.
- Pesquise, filtre e salve favoritos locais no relatório HTML.
- Veja a variação de Stars com o intervalo real de observação, sem estimativas na primeira execução.

## Experimente

Instale Python 3.11+ e Git e execute:

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

No Windows, também é possível abrir `demo.bat`. Stars, datas e IDs da demonstração são sintéticos; os links apontam para projetos reais. A demonstração usa um histórico separado e não representa a popularidade atual.

**A documentação e o relatório HTML interativo estão disponíveis em oito idiomas.** O seletor no topo também altera justificativas, datas e números. O navegador lembra a escolha quando o armazenamento está disponível. Descrições, títulos personalizados e nomes de temas personalizados mantêm o texto original. As mensagens do terminal e os relatórios Markdown continuam em chinês.

[Resumo real on-line](https://bibada.github.io/github-interest-radar/) · [Demo interativa](https://bibada.github.io/github-interest-radar/demo.html) · [Configuração de publicação, em inglês](ONLINE.md)

A página real mostra uma coleta com data; a demo identifica os dados sintéticos. Busca, filtros, favoritos e idioma funcionam no navegador, sem token do visitante nem novas buscas na API do GitHub.

## Gere seu próprio resumo

Substitua todo o conteúdo de `config.json` pelo exemplo abaixo ou edite os campos correspondentes no arquivo existente:

```json
{
  "title": "Meu resumo do GitHub",
  "interests": [
    {"name": "Ferramentas de IA", "query": "topic:ai"},
    {"name": "Ferramentas de desenvolvimento", "query": "topic:developer-tools"},
    {"name": "Automação", "query": "topic:automation"}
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

`language` filtra a linguagem de programação principal, como Python; não define o idioma da interface. Use `exclude_seen: true` para ignorar projetos já apresentados.

```console
python radar.py --open
```

## Arquivos gerados

| Arquivo | Uso |
| --- | --- |
| `reports/latest.md` | Resumo mais recente para leitura no GitHub |
| `reports/latest.html` | Relatório para baixar, pesquisar, filtrar e salvar favoritos |
| `reports/latest.json` | Dados estruturados para outras ferramentas |
| `data/history.json` | Observações de Stars e IDs de projetos já apresentados |

Os favoritos ficam apenas no navegador atual. Eles não são sincronizados com as Stars do GitHub nem com outros dispositivos; o navegador pode limitar a persistência ao abrir arquivos locais.

## Automatize a rotina semanal

1. Faça um fork deste repositório e edite `config.json`.
2. Abra **Actions → Weekly Interest Radar**; habilite os workflows do fork se solicitado e escolha **Run workflow**.
3. O workflow usa o `GITHUB_TOKEN` fornecido pelo GitHub e faz commits dos relatórios e do histórico.

A execução está agendada para segunda-feira às **01:17 UTC / 09:17 UTC+8**. O GitHub pode atrasar tarefas, e políticas do repositório ou proteção de branches podem bloquear os commits automáticos.

Os candidatos vêm do GitHub Search. Apenas a primeira página, ordenada por atualização, é coletada para cada tema; esta não é a lista oficial de Trending. A pontuação considera Stars acumuladas, pushes recentes e correspondência aos temas, antes de alternar entre eles. As variações indicam o intervalo realmente comparado.

## Detalhes e contribuições

[Método completo de seleção, em inglês](../README.md#how-selection-works) · [Guia completo, em chinês](guide.zh-CN.md)

Melhorias nas traduções, relatos de erros reproduzíveis e pequenas contribuições são bem-vindos.

[Guia de contribuição](../CONTRIBUTING.md) · [Relatar um problema ou sugerir uma ideia](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). Os projetos referenciados e seus metadados continuam sujeitos às respectivas licenças.
