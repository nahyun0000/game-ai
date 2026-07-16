이도🎈 Blank app template

A simple Streamlit app template for you to modify!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://blank-app-template.streamlit.app/)

### How to run it on your own machine

Prerequisite: install `uv` if you don't already have it.

```
$ curl -LsSf https://astral.sh/uv/install.sh | sh
```

1. Sync the dependencies

   ```
   $ uv sync
   ```

2. Run the app

   ```
   $ uv run streamlit run streamlit_app.py
   ```

---

## 체스 AI 앱 사용법

필요 조건: Python 3.8+ (환경에 따라 조정), `streamlit` 및 `python-chess` 설치

간단 실행 방법:

```bash
pip install streamlit python-chess
streamlit run streamlit_app.py
```

앱에서 난이도(`Easy`, `Medium`, `Hard`)를 선택하고 플레이어 색상을 고른 뒤 수를 입력하면 AI가 응답합니다. 수 입력 예시: `e2e4` 또는 `Nf3`.

