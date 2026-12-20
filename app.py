"""Vỏ Streamlit cho web tư vấn VN30 (MFF4031, Nhóm 2).

Toàn bộ giao diện và tính toán nằm trong VN30.html, được dựng từ gói nộp
(5_Ma_nguon: python run.py) và đã đối chiếu 52 cấu hình với lõi Python.
Tệp này chỉ hiển thị trang đó trên Streamlit Community Cloud.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Robo-advisor VN30 · Tư vấn theo khẩu vị rủi ro",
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
      iframe {border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

TRANG = Path(__file__).with_name("VN30.html")
components.html(TRANG.read_text(encoding="utf-8"), height=3300, scrolling=True)
