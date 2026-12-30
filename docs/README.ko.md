# GitHub Interest Radar — 관심사에 맞는 주간 다이제스트

**관심사를 다음 오픈 소스 발견으로 이어 보세요.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

관심 주제와 맞는 최근 활동 중인 GitHub 프로젝트를 찾아 **Markdown, HTML, JSON** 주간 다이제스트를 만듭니다. 로컬에서 실행하거나 GitHub Actions로 매주 수집한 결과를 저장소에 자동 커밋할 수 있습니다.

**Python 3.11+ · 외부 런타임 의존성 없음 · Windows / macOS / Linux · MIT**

[실제 데이터로 만든 최신 다이제스트](../reports/latest.md) · [데모 보기](../examples/demo-report.md)

## 주요 기능

- 주제, 키워드, 주요 프로그래밍 언어, 최소 Star 수, 최근 활동으로 필터링합니다.
- 주제 사이의 중복을 제거하고 각 주제에서 번갈아 프로젝트를 선정합니다.
- 원본 링크와 소개, 선택한 화면 언어의 선정 이유를 제공합니다.
- HTML 보고서에서 검색, 주제 필터, 브라우저 내 즐겨찾기를 지원합니다.
- 실제 관측 간격과 함께 Star 변화를 표시하며 첫 실행에서는 증가량을 추정하지 않습니다.

## 빠르게 체험하기

Python 3.11+와 Git을 설치한 뒤 실행하세요.

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Windows에서는 `demo.bat`을 열어도 됩니다. 데모의 Star 수, 날짜, 저장소 ID는 합성 데이터이며 링크는 실제 프로젝트로 연결됩니다. 데모 이력은 별도로 저장되고 현재 인기도를 나타내지 않습니다.

**문서와 인터랙티브 HTML 보고서는 8개 언어로 제공됩니다.** 페이지 상단에서 언어를 바꾸면 선정 이유, 날짜, 숫자 표시도 바뀝니다. 브라우저 저장소를 사용할 수 있으면 선택을 기억합니다. 프로젝트 소개, 사용자 지정 제목과 주제명은 원문을 유지합니다. CLI 메시지와 Markdown 보고서는 여전히 중국어입니다.

[실제 데이터 온라인 보고서](https://bibada.github.io/github-interest-radar/) · [인터랙티브 데모](https://bibada.github.io/github-interest-radar/demo.html) · [배포 설정 안내, 영어](ONLINE.md)

실제 보고서는 수집 시간을 표시하며 데모는 합성 데이터임을 명시합니다. 검색, 필터, 즐겨찾기, 언어 변경은 브라우저 안에서 처리됩니다. 방문자의 토큰이나 새로운 GitHub API 검색은 필요하지 않습니다.

## 나만의 다이제스트 만들기

`config.json` 전체를 아래 예제로 바꾸거나 기존 파일의 해당 항목을 수정하세요.

```json
{
  "title": "나의 GitHub 다이제스트",
  "interests": [
    {"name": "AI 도구", "query": "topic:ai"},
    {"name": "개발 도구", "query": "topic:developer-tools"},
    {"name": "자동화", "query": "topic:automation"}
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

`language`는 Python 같은 주요 프로그래밍 언어를 필터링하며 화면 언어를 정하는 설정이 아닙니다. `exclude_seen`을 true로 지정하면 이전에 소개한 프로젝트를 제외합니다.

```console
python radar.py --open
```

## 출력 파일

| 파일 | 용도 |
| --- | --- |
| `reports/latest.md` | GitHub에서 바로 읽는 최신 다이제스트 |
| `reports/latest.html` | 다운로드 후 검색, 필터, 즐겨찾기 사용 |
| `reports/latest.json` | 다른 도구에서 활용할 구조화된 데이터 |
| `data/history.json` | Star 관측 이력과 이미 소개한 프로젝트 ID |

즐겨찾기는 현재 브라우저에만 저장됩니다. GitHub Star나 다른 기기와 동기화되지 않으며 로컬 파일에서는 브라우저가 저장을 제한할 수 있습니다.

## 매주 자동 실행하기

1. 이 저장소를 Fork하고 `config.json`을 수정하세요.
2. **Actions → Weekly Interest Radar**에서 필요한 경우 Fork의 워크플로를 활성화한 뒤 **Run workflow**를 선택하세요.
3. GitHub에서 제공하는 `GITHUB_TOKEN`으로 보고서와 관측 이력을 자동 커밋합니다.

매주 월요일 **01:17 UTC, 한국 시간으로 10:17**에 실행하도록 예약되어 있습니다. GitHub에서 실행이 지연되거나 저장소 정책과 브랜치 보호로 자동 커밋이 차단될 수 있습니다.

후보는 GitHub Search에서 가져오며 각 주제에서 업데이트순 첫 페이지만 수집합니다. 공식 Trending 목록이 아닙니다. 누적 Star, 최근 push, 주제 일치도를 반영하고 주제별로 번갈아 선정합니다. Star 변화에는 실제 비교 간격을 표시합니다.

## 상세 안내와 참여

[자세한 선정 방법, 영어](../README.md#how-selection-works) · [전체 사용 안내, 중국어](guide.zh-CN.md)

번역 개선, 재현 가능한 버그 보고, 범위가 작은 개선 제안을 환영합니다.

[기여 안내](../CONTRIBUTING.md) · [문제 보고 또는 기능 제안](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). 참조한 프로젝트와 메타데이터에는 각각의 라이선스가 적용됩니다.
