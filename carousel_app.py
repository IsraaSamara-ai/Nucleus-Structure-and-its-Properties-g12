# -*- coding: utf-8 -*-
"""
عرض الكاروسيل التعليمي داخل ستريملت
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="كاروسيل فيزياء نووية",
    page_icon="⚛️",
    layout="wide"
)

# قراءة ملف HTML
with open("carousel.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# عرض الكاروسيل بكامل ارتفاع الشاشة
components.html(
    html_content,
    height=720,
    scrolling=False
)