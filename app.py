import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="중2 수학: 삼각형의 외심 탐구",
    page_icon="📐",
    layout="wide",
)

# streamlit은 정적 HTML을 직접 서빙하지 않으므로,
# 같은 폴더의 HTML 파일을 읽어와 iframe 컴포넌트로 임베드합니다.
# 파일 이름(대소문자/하이픈 등)이 정확히 일치하지 않아도 되도록,
# 같은 폴더에서 .html 파일을 자동으로 찾습니다.
APP_DIR = Path(__file__).parent
PREFERRED_NAME = "triangle-O-zyoont.html"

html_path = APP_DIR / PREFERRED_NAME
if not html_path.exists():
    candidates = sorted(APP_DIR.glob("*.html"))
    if candidates:
        html_path = candidates[0]
    else:
        st.error(
            "HTML 파일을 찾을 수 없습니다.\n\n"
            f"현재 app.py가 있는 폴더: `{APP_DIR}`\n\n"
            f"그 안의 파일 목록: {[p.name for p in APP_DIR.iterdir()]}\n\n"
            "→ triangle-O-zyoont.html 파일이 app.py와 '같은 폴더'에 "
            "GitHub 저장소에 올라가 있는지 확인해주세요."
        )
        st.stop()

html_content = html_path.read_text(encoding="utf-8")

# 앱 내부에서 자체 스크롤/헤더를 모두 처리하므로
# 페이지 여백을 최소화하고 넉넉한 높이로 임베드합니다.
components.html(html_content, height=900, scrolling=True)
