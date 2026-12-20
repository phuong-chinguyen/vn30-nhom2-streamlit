"""Vỏ Streamlit cho web tư vấn VN30 (MFF4031, Nhóm 2).

Toàn bộ giao diện và tính toán nằm trong VN30.html, được dựng từ gói nộp
(5_Ma_nguon: python run.py) và đã đối chiếu 52 cấu hình với lõi Python.
Tệp này chỉ hiển thị trang đó trên Streamlit Community Cloud.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Robo-advisor VN30: tư vấn theo khẩu vị rủi ro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Bỏ lề và thanh tiêu đề mặc định để trang chiếm trọn màn hình
st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header[data-testid="stHeader"], footer {display: none;}
      /* Cho trang VN30 cao đúng bằng màn hình và tự cuộn bên trong,
         để khung nhập bên trái ghim lại khi xem kết quả bên phải */
      html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {overflow: hidden !important;}
      .block-container > div, [data-testid="stVerticalBlock"] {gap: 0 !important;}
      iframe {border: 0; display: block; width: 100% !important; height: 100vh !important; height: 100dvh !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

TRANG = Path(__file__).with_name("VN30.html")
components.html(TRANG.read_text(encoding="utf-8"), height=900, scrolling=True)
