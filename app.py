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
HTML_FILE = Path(__file__).parent / "triangle-O-zyoont.html"
html_content = HTML_FILE.read_text(encoding="utf-8")

# 앱 내부에서 자체 스크롤/헤더를 모두 처리하므로
# 페이지 여백을 최소화하고 넉넉한 높이로 임베드합니다.
components.html(html_content, height=900, scrolling=True)
