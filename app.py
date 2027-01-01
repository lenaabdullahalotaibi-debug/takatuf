# -*- coding: utf-8 -*-
import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date
from io import BytesIO

import arabic_reshaper
from bidi.algorithm import get_display

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

# =========================================================
# TAKATUF | تكاتف
# =========================================================

st.set_page_config(
    page_title="تكاتف | منصة تنسيق التطوع",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

GREEN = "#123B2B"
DARK = "#0B241B"
GOLD = "#C9A96E"
CREAM = "#F7F6F1"
LIGHT = "#E9EEE8"
MUTED = "#718078"
RED = "#B94B4B"

# =========================================================
# التصميم والاستجابة للجوال والآيباد
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Amiri:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans Arabic', sans-serif !important;
    direction: rtl;
}

.stApp {
    background: #F7F6F1;
    color: #183D2E;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

header, footer, #MainMenu {
    visibility: hidden;
}

/* رأس المنصة */
.hero {
    background: linear-gradient(115deg, #0B241B, #174B36);
    color: white;
    border-radius: 22px;
    padding: 25px 38px;
    margin-bottom: 22px;
    min-height: 145px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
    gap: 20px;
}

.brand {
    font-family: 'Amiri', serif;
    font-size: 48px;
    font-weight: 700;
    line-height: 1.2;
}

.brand-sub {
    color: #D9C69F;
    font-size: 14px;
    margin-top: 7px;
}

.hero-note {
    text-align: left;
    color: #E5E9E4;
    font-size: 13px;
    line-height: 2;
    z-index: 2;
}

/* العناوين */
.section-title {
    color: #153B2C;
    font-size: 25px;
    font-weight: 700;
    margin: 22px 0 5px;
}

.section-sub {
    color: #596B60;
    font-size: 13px;
    margin-bottom: 18px;
}

/* البطاقات */
.metric {
    background: white;
    border: 1px solid #E6E8E1;
    border-radius: 17px;
    padding: 18px;
    min-height: 125px;
    box-shadow: 0 3px 14px rgba(20,45,30,.035);
}

.metric-label {
    color: #53665A;
    font-size: 13px;
    margin-bottom: 12px;
}

.metric-value {
    color: #123B2B;
    font-size: 31px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

.metric-foot {
    color: #68766D;
    font-size: 11px;
    margin-top: 8px;
}

.panel {
    background: white;
    border: 1px solid #E7E9E3;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 18px;
}

.panel-title {
    color: #183D2E;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 5px;
}

.panel-sub {
    color: #596B60;
    font-size: 12px;
    margin-bottom: 15px;
}

.tag {
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    background: #EAF1EA;
    color: #28563E;
    font-size: 11px;
    margin-left: 5px;
    margin-bottom: 5px;
}

.small-muted {
    color: #596B60;
    font-size: 12px;
}

/* =====================================================
   التبويبات - إصلاح الألوان والمسافات
   ===================================================== */

div[data-testid="stTabs"] {
    width: 100%;
    direction: rtl;
}

/* شريط التبويبات */
div[data-testid="stTabs"] [data-baseweb="tab-list"],
div[data-testid="stTabs"] [role="tablist"] {
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-start !important;
    align-items: center !important;
    gap: 25px !important;
    width: 100% !important;
    overflow-x: auto !important;
    overflow-y: hidden !important;
    white-space: nowrap !important;
    padding: 12px 8px 10px !important;
    border-bottom: 1px solid #D9E1D9 !important;
    scrollbar-width: thin;
    scrollbar-color: #AAB8AC transparent;
}

/* كل تبويب */
div[data-testid="stTabs"] button[role="tab"],
div[data-testid="stTabs"] button[data-baseweb="tab"] {
    flex: 0 0 auto !important;
    width: auto !important;
    min-width: max-content !important;
    padding: 12px 18px !important;
    margin: 0 !important;
    border-radius: 10px 10px 0 0 !important;
    background: transparent !important;
    color: #123B2B !important;
    opacity: 1 !important;
    white-space: nowrap !important;
    font-family: 'IBM Plex Sans Arabic', sans-serif !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    transition: color 0.2s ease, background 0.2s ease;
}

/* إجبار جميع العناصر الداخلية على اللون الداكن */
div[data-testid="stTabs"] button[role="tab"] *,
div[data-testid="stTabs"] button[data-baseweb="tab"] *,
div[data-testid="stTabs"] button[role="tab"] p,
div[data-testid="stTabs"] button[role="tab"] span {
    color: #123B2B !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* عند مرور المؤشر */
div[data-testid="stTabs"] button[role="tab"]:hover {
    background: #E9EEE8 !important;
    color: #123B2B !important;
}

/* التبويب النشط */
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"],
div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
    background: #E9EEE8 !important;
    color: #B94B4B !important;
    opacity: 1 !important;
    border-radius: 10px 10px 0 0 !important;
}

/* النص داخل التبويب النشط */
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] *,
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] p,
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] span {
    color: #B94B4B !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* خط التحديد أسفل التبويب النشط */
div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    background-color: #B94B4B !important;
    height: 3px !important;
}

/* إخفاء أي مؤشر افتراضي قد يسبب تعارضًا */
div[data-testid="stTabs"] [data-baseweb="tab-border"] {
    background-color: #D9E1D9 !important;
}

/* النصوص العامة */
.stMarkdown,
.stText,
label,
[data-testid="stWidgetLabel"] p {
    color: #183D2E;
}

/* حقول الإدخال */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    color: #183D2E !important;
    background-color: #FFFFFF !important;
}

/* القوائم المنسدلة */
div[data-baseweb="popover"] *,
div[data-baseweb="menu"] * {
    color: #183D2E !important;
}

/* الجداول */
div[data-testid="stDataFrame"] {
    direction: rtl;
    width: 100%;
    max-width: 100%;
}

div[data-testid="stDataFrame"] * {
    font-family: 'IBM Plex Sans Arabic', sans-serif !important;
}

/* الرسوم البيانية */
div[data-testid="stPlotlyChart"] {
    width: 100%;
    max-width: 100%;
}

hr {
    border-color: #DCE3DC;
}

/* رسائل التنبيه */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* الأزرار */
.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    border-radius: 10px !important;
    font-family: 'IBM Plex Sans Arabic', sans-serif !important;
    font-weight: 600 !important;
    min-height: 42px;
}

/* شاشات التابلت */
@media (max-width: 900px) {
    .block-container {
        padding-left: 1.2rem;
        padding-right: 1.2rem;
        padding-top: 1rem;
    }

    .hero {
        padding: 22px;
    }

    .brand {
        font-size: 40px;
    }

    .section-title {
        font-size: 22px;
    }

    div[data-testid="stTabs"] [data-baseweb="tab-list"],
    div[data-testid="stTabs"] [role="tablist"] {
        gap: 20px !important;
    }
}

/* شاشات الجوال */
@media (max-width: 600px) {
    .block-container {
        padding-left: 0.8rem !important;
        padding-right: 0.8rem !important;
        padding-top: 0.7rem !important;
        padding-bottom: 2rem !important;
    }

    .hero {
        flex-direction: column;
        align-items: flex-start;
        padding: 20px;
        min-height: auto;
        border-radius: 16px;
        gap: 12px;
    }

    .brand {
        font-size: 39px;
    }

    .brand-sub {
        font-size: 12px;
    }

    .hero-note {
        text-align: right;
        font-size: 12px;
        line-height: 1.8;
    }

    .section-title {
        font-size: 20px;
        margin-top: 18px;
    }

    .section-sub {
        font-size: 12px;
        line-height: 1.8;
    }

    .metric {
        padding: 13px;
        min-height: 105px;
        border-radius: 13px;
    }

    .metric-label {
        font-size: 11px;
        margin-bottom: 8px;
    }

    .metric-value {
        font-size: 23px;
    }

    .metric-foot {
        font-size: 10px;
    }

    .panel {
        padding: 13px;
        border-radius: 14px;
    }

    .panel-title {
        font-size: 15px;
    }

    .panel-sub {
        font-size: 11px;
    }

    /* تبويبات الجوال */
    div[data-testid="stTabs"] [data-baseweb="tab-list"],
    div[data-testid="stTabs"] [role="tablist"] {
        justify-content: flex-start !important;
        gap: 18px !important;
        padding: 10px 5px !important;
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
    }

    div[data-testid="stTabs"] button[role="tab"],
    div[data-testid="stTabs"] button[data-baseweb="tab"] {
        flex: 0 0 auto !important;
        min-width: max-content !important;
        padding: 10px 14px !important;
        font-size: 13px !important;
    }

    .stButton button,
    .stDownloadButton button {
        width: 100%;
        font-size: 13px !important;
    }

    div[data-testid="stDataFrame"] {
        overflow-x: auto;
    }

    div[data-testid="stPlotlyChart"] {
        overflow-x: auto;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# البيانات التجريبية
# =========================================================

def create_demo_data():

    volunteers = pd.DataFrame([
        ["V001", "سارة العتيبي", "أخصائية إسعاف", "الإسعافات الأولية", "جدة", "متاح", 4, "0551000001"],
        ["V002", "نورة الحربي", "تمريض", "الرعاية الصحية", "مكة المكرمة", "متاح", 5, "0551000002"],
        ["V003", "ريم القحطاني", "إدارة صحية", "التنظيم والإدارة", "الطائف", "غير متاح", 3, "0551000003"],
        ["V004", "هند الزهراني", "طب", "الرعاية الصحية", "جدة", "متاح", 5, "0551000004"],
        ["V005", "لينا الغامدي", "إسعافات أولية", "الإسعافات الأولية", "مكة المكرمة", "متاح", 4, "0551000005"],
        ["V006", "أمل الشهري", "إدارة أعمال", "التنظيم والإدارة", "جدة", "متاح", 3, "0551000006"],
        ["V007", "شهد المالكي", "تمريض", "الرعاية الصحية", "الطائف", "متاح", 4, "0551000007"],
        ["V008", "دانة المطيري", "دعم ميداني", "الدعم الميداني", "جدة", "متاح", 2, "0551000008"],
        ["V009", "عبير السلمي", "طب", "الرعاية الصحية", "مكة المكرمة", "غير متاح", 5, "0551000009"],
        ["V010", "جود الشريف", "إسعافات أولية", "الإسعافات الأولية", "الطائف", "متاح", 4, "0551000010"],
        ["V011", "مي العتيبي", "تنظيم", "التنظيم والإدارة", "مكة المكرمة", "متاح", 3, "0551000011"],
        ["V012", "رغد الحارثي", "دعم ميداني", "الدعم الميداني", "جدة", "متاح", 2, "0551000012"],
        ["V013", "غادة الزهراني", "تمريض", "الرعاية الصحية", "جدة", "متاح", 5, "0551000013"],
        ["V014", "هيا الحربي", "إسعافات أولية", "الإسعافات الأولية", "مكة المكرمة", "متاح", 4, "0551000014"],
        ["V015", "منى الثقفي", "تنظيم", "التنظيم والإدارة", "الطائف", "متاح", 3, "0551000015"],
        ["V016", "دلال الغامدي", "دعم ميداني", "الدعم الميداني", "جدة", "متاح", 2, "0551000016"],
        ["V017", "شوق المطيري", "تمريض", "الرعاية الصحية", "مكة المكرمة", "متاح", 5, "0551000017"],
        ["V018", "أريج المالكي", "إسعافات أولية", "الإسعافات الأولية", "جدة", "متاح", 4, "0551000018"],
        ["V019", "بسمة الشريف", "تنظيم", "التنظيم والإدارة", "الطائف", "متاح", 3, "0551000019"],
        ["V020", "مها الحربي", "دعم ميداني", "الدعم الميداني", "مكة المكرمة", "متاح", 2, "0551000020"],
    ], columns=[
        "الرقم", "اسم المتطوع", "التخصص", "المهارة",
        "المدينة", "التوفر", "مستوى الخبرة", "رقم التواصل"
    ])

    opportunities = pd.DataFrame([
        ["O001", "نقطة إسعافية ميدانية", "الإسعافات الأولية", "جدة", 6, "عالية", "2027-01-10", "08:00 - 16:00"],
        ["O002", "دعم العيادة المتنقلة", "الرعاية الصحية", "مكة المكرمة", 5, "عالية", "2027-01-12", "16:00 - 22:00"],
        ["O003", "تنظيم فعالية مجتمعية", "التنظيم والإدارة", "الطائف", 4, "متوسطة", "2027-01-14", "16:00 - 22:00"],
        ["O004", "دعم الاستجابة الميدانية", "الدعم الميداني", "جدة", 5, "عالية", "2027-01-15", "08:00 - 16:00"],
        ["O005", "التوعية الصحية", "الرعاية الصحية", "مكة المكرمة", 3, "متوسطة", "2027-01-18", "09:00 - 14:00"],
        ["O006", "نقطة إسعافية ميدانية", "الإسعافات الأولية", "الطائف", 4, "عالية", "2027-01-20", "16:00 - 22:00"],
        ["O007", "تنظيم الحشود والبوابات", "التنظيم والإدارة", "جدة", 5, "متوسطة", "2027-01-22", "16:00 - 23:00"],
        ["O008", "دعم ميداني", "الدعم الميداني", "مكة المكرمة", 3, "متوسطة", "2027-01-24", "08:00 - 16:00"],
    ], columns=[
        "رقم الفرصة", "اسم الفرصة", "المهارة المطلوبة", "المدينة",
        "العدد المطلوب", "الأولوية", "التاريخ", "الفترة"
    ])

    return volunteers, opportunities


if "volunteers" not in st.session_state:
    st.session_state.volunteers, st.session_state.opportunities = create_demo_data()

if "assignments" not in st.session_state:
    st.session_state.assignments = pd.DataFrame(columns=[
        "رقم الفرصة", "اسم الفرصة", "اسم المتطوع",
        "المهارة", "المدينة", "التاريخ", "الفترة",
        "درجة المطابقة", "حالة الترشيح"
    ])

volunteers = st.session_state.volunteers
opportunities = st.session_state.opportunities


# =========================================================
# الوظائف المساعدة
# =========================================================

def metric_card(label, value, foot=""):
    st.markdown(f"""
    <div class="metric">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-foot">{foot}</div>
    </div>
    """, unsafe_allow_html=True)


def section(title, subtitle=""):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )
    if subtitle:
        st.markdown(
            f'<div class="section-sub">{subtitle}</div>',
            unsafe_allow_html=True
        )


def panel_title(title, subtitle=""):
    st.markdown(f"""
    <div class="panel-title">{title}</div>
    <div class="panel-sub">{subtitle}</div>
    """, unsafe_allow_html=True)


def has_schedule_conflict(person_name, opportunity):
    assignments = st.session_state.assignments

    if assignments.empty:
        return False

    same_person = assignments[
        assignments["اسم المتطوع"] == person_name
    ]

    conflict = same_person[
        (same_person["التاريخ"].astype(str) == str(opportunity["التاريخ"])) &
        (same_person["الفترة"] == opportunity["الفترة"]) &
        (same_person["حالة الترشيح"] == "معتمد")
    ]

    return not conflict.empty


def match_volunteers(opportunity, volunteer_df):

    results = []

    for _, person in volunteer_df.iterrows():

        score = 0
        reasons = []

        skill_match = person["المهارة"] == opportunity["المهارة المطلوبة"]
        available = person["التوفر"] == "متاح"
        city_match = person["المدينة"] == opportunity["المدينة"]

        conflict = has_schedule_conflict(
            person["اسم المتطوع"], opportunity
        )

        if skill_match:
            score += 50
            reasons.append("تطابق المهارة")

        if available:
            score += 25
            reasons.append("متاح للعمل")

        if city_match:
            score += 15
            reasons.append("من المدينة نفسها")

        experience = int(person["مستوى الخبرة"])
        score += min(experience * 2, 10)

        if experience >= 4:
            reasons.append("خبرة مناسبة")

        if not available:
            status = "غير مرشح"
            reasons.append("غير متاح")

        elif conflict:
            status = "غير مرشح"
            reasons.append("لديه تعارض في الموعد")

        elif not skill_match:
            status = "غير مرشح"
            reasons.append("المهارة غير مطابقة")

        else:
            status = "مرشح"

        results.append({
            "اسم المتطوع": person["اسم المتطوع"],
            "التخصص": person["التخصص"],
            "المهارة": person["المهارة"],
            "المدينة": person["المدينة"],
            "التوفر": person["التوفر"],
            "الخبرة": experience,
            "درجة المطابقة": min(score, 100),
            "حالة الترشيح": status,
            "أسباب الترشيح": "، ".join(reasons)
        })

    result = pd.DataFrame(results)

    return result.sort_values(
        ["حالة الترشيح", "درجة المطابقة"],
        ascending=[True, False]
    )


def make_forecast(required_people, event_type, duration):

    type_factor = {
        "فعالية مجتمعية": 1.00,
        "فعالية رياضية": 1.20,
        "فعالية جماهيرية كبيرة": 1.45,
        "مبادرة صحية": 1.10,
        "مهمة ميدانية": 1.15,
        "أخرى": 1.00
    }

    duration_factor = {
        "أقل من 4 ساعات": 1.00,
        "4 إلى 8 ساعات": 1.10,
        "أكثر من 8 ساعات": 1.20
    }

    estimated = int(np.ceil(
        int(required_people) *
        type_factor[event_type] *
        duration_factor[duration]
    ))

    return estimated, estimated - int(required_people)


# =========================================================
# PDF: دعم Windows وStreamlit Cloud
# =========================================================

def find_arabic_font():

    possible_fonts = [
        r"C:\\Windows\\Fonts\\arial.ttf",
        "/usr/share/fonts/truetype/msttcorefonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
    ]

    for font in possible_fonts:
        if os.path.exists(font):
            return font

    return None


def find_arabic_bold_font():

    possible_fonts = [
        r"C:\\Windows\\Fonts\\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ]

    for font in possible_fonts:
        if os.path.exists(font):
            return font

    return None


def arabic_text(value):

    if pd.isna(value):
        text_value = ""
    else:
        text_value = str(value)

    reshaped = arabic_reshaper.reshape(text_value)
    return get_display(reshaped)


def create_takatuf_pdf(dataframe, report_name):

    font_path = find_arabic_font()
    bold_font_path = find_arabic_bold_font()

    if not font_path:
        raise FileNotFoundError(
            "لم يتم العثور على خط يدعم العربية في بيئة التشغيل."
        )

    if "TakatufArabic" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(
            TTFont("TakatufArabic", font_path)
        )

    if bold_font_path:

        if "TakatufArabic-Bold" not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(
                TTFont("TakatufArabic-Bold", bold_font_path)
            )

        bold_font = "TakatufArabic-Bold"

    else:
        bold_font = "TakatufArabic"

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    title_style = ParagraphStyle(
        "TakatufTitle",
        fontName=bold_font,
        fontSize=24,
        leading=32,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#123B2B"),
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "TakatufSubtitle",
        fontName="TakatufArabic",
        fontSize=11,
        leading=18,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#718078")
    )

    report_style = ParagraphStyle(
        "ReportName",
        fontName=bold_font,
        fontSize=16,
        leading=24,
        alignment=TA_RIGHT,
        textColor=colors.HexColor("#123B2B"),
        spaceAfter=8
    )

    story = []

    story.append(
        Paragraph(arabic_text("تكاتف"), title_style)
    )

    story.append(
        Paragraph(
            arabic_text("تنسيق أذكى، لخدمة أعظم"),
            subtitle_style
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(arabic_text(report_name), report_style)
    )

    story.append(
        Paragraph(
            arabic_text(f"تاريخ إصدار التقرير: {date.today()}"),
            subtitle_style
        )
    )

    story.append(Spacer(1, 20))

    headers = [
        arabic_text(column)
        for column in dataframe.columns
    ]

    table_data = [headers]

    for _, row in dataframe.iterrows():

        formatted_row = []

        for value in row:

            if pd.isna(value):
                formatted_row.append("")
            else:
                formatted_row.append(arabic_text(value))

        table_data.append(formatted_row)

    if not dataframe.empty:

        table = Table(
            table_data,
            repeatRows=1,
            hAlign="RIGHT"
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123B2B")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, -1), "TakatufArabic"),
            ("FONTNAME", (0, 0), (-1, 0), bold_font),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("ALIGN", (0, 0), (-1, -1), "RIGHT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#DCE3DC")),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [colors.white, colors.HexColor("#F2F5F1")]
            ),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6)
        ]))

        story.append(table)

    else:

        story.append(
            Paragraph(
                arabic_text("لا توجد بيانات في هذا التقرير."),
                subtitle_style
            )
        )

    doc.build(story)

    buffer.seek(0)
    return buffer


# =========================================================
# إعدادات الرسوم البيانية
# =========================================================

def style_chart(fig, height=320):

    fig.update_layout(
        height=height,
        autosize=True,
        margin=dict(l=10, r=10, t=25, b=20),
        font=dict(
            family="Arial",
            color="#183D2E",
            size=12
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        xaxis=dict(
            automargin=True,
            tickfont=dict(color="#183D2E")
        ),
        yaxis=dict(
            automargin=True,
            tickfont=dict(color="#183D2E"),
            gridcolor="#E9EEE8"
        )
    )

    return fig


# =========================================================
# رأس المنصة
# =========================================================

st.markdown("""
<div class="hero">
    <div>
        <div class="brand">تكاتف</div>
        <div class="brand-sub">تنسيق أذكى، لخدمة أعظم</div>
    </div>
    <div class="hero-note">
        <div style="font-size:17px;font-weight:600;color:#D9C69F;">
            منصة مساندة لمنسق التطوع
        </div>
        <div>إدارة المتطوعين · مواءمة الفرص · التنبؤ بالاحتياج</div>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# التنقل
# =========================================================

pages = [
    "الرئيسية",
    "المتطوعون",
    "الفرص التطوعية",
    "التوزيع الذكي",
    "التنبؤ بالاحتياج",
    "التقارير"
]

tabs = st.tabs(pages)


# =========================================================
# 1. الرئيسية
# =========================================================

with tabs[0]:

    section(
        "مركز متابعة التطوع",
        "نظرة موحدة تساعد منسق التطوع على متابعة المتطوعين والفرص والاحتياج."
    )

    total_volunteers = len(volunteers)
    available = len(volunteers[volunteers["التوفر"] == "متاح"])
    total_opportunities = len(opportunities)
    assigned = len(st.session_state.assignments)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("إجمالي المتطوعين", total_volunteers)

    with c2:
        metric_card("المتاحون للعمل", available)

    with c3:
        metric_card("الفرص التطوعية", total_opportunities)

    with c4:
        metric_card("الترشيحات المسجلة", assigned)

    st.write("")

    left, right = st.columns(2)

    with left:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        panel_title(
            "توزيع المتطوعين حسب المهارة",
            "تكوين قاعدة المتطوعين المسجلة"
        )

        skill_data = volunteers["المهارة"].value_counts().reset_index()
        skill_data.columns = ["المهارة", "العدد"]

        fig = px.pie(
            skill_data,
            names="المهارة",
            values="العدد",
            hole=0.62,
            color_discrete_sequence=[
                "#123B2B", "#3D7656", "#C9A96E", "#9BAF9B"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            textfont=dict(color="#FFFFFF")
        )

        fig = style_chart(fig, 320)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"responsive": True, "displayModeBar": False}
        )

        st.markdown('</div>', unsafe_allow_html=True)

    with right:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        panel_title(
            "الاحتياج حسب المدينة",
            "إجمالي المقاعد المطلوبة في الفرص المسجلة"
        )

        city_data = opportunities.groupby(
            "المدينة"
        )["العدد المطلوب"].sum().reset_index()

        fig2 = px.bar(
            city_data,
            x="المدينة",
            y="العدد المطلوب",
            text="العدد المطلوب",
            color_discrete_sequence=["#174B36"]
        )

        fig2.update_traces(
            textposition="outside",
            textfont=dict(color="#183D2E")
        )

        fig2.update_layout(
            xaxis_title="",
            yaxis_title="عدد المتطوعين",
            showlegend=False
        )

        fig2 = style_chart(fig2, 320)

        st.plotly_chart(
            fig2,
            use_container_width=True,
            config={"responsive": True, "displayModeBar": False}
        )

        st.markdown('</div>', unsafe_allow_html=True)

    section(
        "متابعة الفرص",
        "ملخص الفرص المسجلة وحالة توفر المتطوعين."
    )

    display_opps = opportunities.copy()

    display_opps["حالة التغطية"] = np.where(
        display_opps["العدد المطلوب"] <= available,
        "قابل للتغطية مبدئيًا",
        "يتطلب مراجعة"
    )

    st.dataframe(
        display_opps,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "البيانات المعروضة تجريبية لأغراض توضيح النموذج الأولي."
    )


# =========================================================
# 2. المتطوعون
# =========================================================

with tabs[1]:

    section(
        "سجل المتطوعين",
        "قاعدة موحدة للمهارات والتخصصات والتوفر وبيانات التواصل."
    )

    search = st.text_input(
        "ابحثي باسم المتطوع أو التخصص أو المدينة"
    )

    filter_city = st.selectbox(
        "المدينة",
        ["جميع المدن"] + sorted(volunteers["المدينة"].unique().tolist())
    )

    filter_status = st.selectbox(
        "حالة التوفر",
        ["الكل", "متاح", "غير متاح"]
    )

    filtered = volunteers.copy()

    if search:
        filtered = filtered[
            filtered.astype(str).apply(
                lambda row: row.str.contains(
                    search, case=False, na=False
                ).any(),
                axis=1
            )
        ]

    if filter_city != "جميع المدن":
        filtered = filtered[filtered["المدينة"] == filter_city]

    if filter_status != "الكل":
        filtered = filtered[filtered["التوفر"] == filter_status]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    section("إضافة متطوع")

    with st.form("add_volunteer_form"):

        a, b = st.columns(2)

        with a:

            new_name = st.text_input("اسم المتطوع")
            new_specialty = st.text_input("التخصص")

            new_skill = st.selectbox(
                "المهارة",
                [
                    "الإسعافات الأولية",
                    "الرعاية الصحية",
                    "التنظيم والإدارة",
                    "الدعم الميداني",
                    "أخرى"
                ]
            )

            new_city = st.selectbox(
                "المدينة",
                [
                    "جدة", "مكة المكرمة", "الطائف",
                    "المدينة المنورة", "الرياض", "أخرى"
                ]
            )

        with b:

            new_status = st.selectbox(
                "التوفر", ["متاح", "غير متاح"]
            )

            new_experience = st.slider(
                "مستوى الخبرة", 1, 5, 3
            )

            new_phone = st.text_input("رقم التواصل")

        submitted = st.form_submit_button(
            "إضافة إلى السجل",
            use_container_width=True
        )

        if submitted:

            if not new_name.strip():
                st.error("يرجى إدخال اسم المتطوع.")

            else:

                new_row = pd.DataFrame([{
                    "الرقم": f"V{len(volunteers)+1:03d}",
                    "اسم المتطوع": new_name.strip(),
                    "التخصص": new_specialty,
                    "المهارة": new_skill,
                    "المدينة": new_city,
                    "التوفر": new_status,
                    "مستوى الخبرة": new_experience,
                    "رقم التواصل": new_phone
                }])

                st.session_state.volunteers = pd.concat(
                    [st.session_state.volunteers, new_row],
                    ignore_index=True
                )

                st.success("تمت إضافة المتطوع.")
                st.rerun()

    st.markdown("---")

    section("استيراد بيانات المتطوعين")

    uploaded_volunteers = st.file_uploader(
        "ارفعي ملف CSV للمتطوعين",
        type=["csv"],
        key="volunteer_upload"
    )

    if uploaded_volunteers:

        try:

            imported = pd.read_csv(
                uploaded_volunteers,
                encoding="utf-8-sig"
            )

            required_cols = [
                "الرقم", "اسم المتطوع", "التخصص", "المهارة",
                "المدينة", "التوفر", "مستوى الخبرة", "رقم التواصل"
            ]

            missing = [
                c for c in required_cols if c not in imported.columns
            ]

            if missing:
                st.error("الأعمدة الناقصة: " + "، ".join(missing))

            else:

                st.session_state.volunteers = imported[
                    required_cols
                ].copy()

                st.success("تم استيراد سجل المتطوعين.")
                st.rerun()

        except Exception as e:
            st.error(f"تعذر قراءة الملف: {e}")


# =========================================================
# 3. الفرص التطوعية
# =========================================================

with tabs[2]:

    section(
        "إدارة الفرص التطوعية",
        "تسجيل الفعاليات والمهام ومتطلباتها ومواعيد تنفيذها."
    )

    st.dataframe(
        opportunities,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    section("تسجيل فرصة جديدة")

    with st.form("add_opportunity_form"):

        x1, x2 = st.columns(2)

        with x1:

            opportunity_name = st.text_input(
                "اسم الفرصة أو المهمة"
            )

            required_skill = st.selectbox(
                "المهارة المطلوبة",
                [
                    "الإسعافات الأولية",
                    "الرعاية الصحية",
                    "التنظيم والإدارة",
                    "الدعم الميداني",
                    "أخرى"
                ]
            )

            opportunity_city = st.selectbox(
                "موقع التنفيذ",
                [
                    "جدة", "مكة المكرمة", "الطائف",
                    "المدينة المنورة", "الرياض", "أخرى"
                ]
            )

            required_count = st.number_input(
                "عدد المتطوعين المطلوب",
                min_value=1,
                max_value=10000,
                value=5
            )

        with x2:

            priority = st.selectbox(
                "الأولوية",
                ["عالية", "متوسطة", "منخفضة"]
            )

            opportunity_date = st.date_input(
                "تاريخ التنفيذ",
                value=date.today()
            )

            shift = st.selectbox(
                "الفترة",
                [
                    "08:00 - 16:00",
                    "16:00 - 22:00",
                    "09:00 - 14:00",
                    "22:00 - 06:00",
                    "حسب الجدولة"
                ]
            )

        save_opportunity = st.form_submit_button(
            "حفظ الفرصة",
            use_container_width=True
        )

        if save_opportunity:

            if not opportunity_name.strip():
                st.error("يرجى كتابة اسم الفرصة.")

            else:

                row = pd.DataFrame([{
                    "رقم الفرصة": f"O{len(opportunities)+1:03d}",
                    "اسم الفرصة": opportunity_name.strip(),
                    "المهارة المطلوبة": required_skill,
                    "المدينة": opportunity_city,
                    "العدد المطلوب": int(required_count),
                    "الأولوية": priority,
                    "التاريخ": str(opportunity_date),
                    "الفترة": shift
                }])

                st.session_state.opportunities = pd.concat(
                    [st.session_state.opportunities, row],
                    ignore_index=True
                )

                st.success("تم تسجيل الفرصة.")
                st.rerun()

    st.markdown("---")

    section("استيراد الفرص من ملف CSV")

    uploaded_opps = st.file_uploader(
        "ارفعي ملف الفرص",
        type=["csv"],
        key="opportunity_upload"
    )

    if uploaded_opps:

        try:

            imported_opps = pd.read_csv(
                uploaded_opps,
                encoding="utf-8-sig"
            )

            required_cols = [
                "رقم الفرصة", "اسم الفرصة", "المهارة المطلوبة",
                "المدينة", "العدد المطلوب", "الأولوية",
                "التاريخ", "الفترة"
            ]

            missing = [
                c for c in required_cols if c not in imported_opps.columns
            ]

            if missing:
                st.error("الأعمدة الناقصة: " + "، ".join(missing))

            else:

                st.session_state.opportunities = imported_opps[
                    required_cols
                ].copy()

                st.success("تم استيراد الفرص.")
                st.rerun()

        except Exception as e:
            st.error(f"تعذر قراءة الملف: {e}")


# =========================================================
# 4. التوزيع الذكي
# =========================================================

with tabs[3]:

    section(
        "التوزيع الذكي",
        "ترشيح المتطوعين للفرص بناءً على المهارة والتوفر والموقع والخبرة."
    )

    if opportunities.empty or volunteers.empty:

        st.warning("أضيفي بيانات المتطوعين والفرص أولًا.")

    else:

        selected_opp_id = st.selectbox(
            "اختاري الفرصة المطلوب تغطيتها",
            opportunities["رقم الفرصة"].tolist(),
            format_func=lambda x: (
                opportunities.loc[
                    opportunities["رقم الفرصة"] == x,
                    "اسم الفرصة"
                ].iloc[0]
            )
        )

        selected_opp = opportunities[
            opportunities["رقم الفرصة"] == selected_opp_id
        ].iloc[0]

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        a, b, c, d = st.columns(4)

        with a:
            metric_card("المهارة المطلوبة", selected_opp["المهارة المطلوبة"])

        with b:
            metric_card("موقع الفرصة", selected_opp["المدينة"])

        with c:
            metric_card("العدد المطلوب", int(selected_opp["العدد المطلوب"]))

        with d:
            metric_card("تاريخ التنفيذ", selected_opp["التاريخ"])

        st.markdown('</div>', unsafe_allow_html=True)

        candidates = match_volunteers(
            selected_opp,
            volunteers
        )

        section(
            "نتائج المطابقة",
            "توضح القائمة حالة كل متطوع وسبب ترشيحه أو استبعاده."
        )

        eligible = candidates[
            candidates["حالة الترشيح"] == "مرشح"
        ].copy()

        not_eligible = candidates[
            candidates["حالة الترشيح"] == "غير مرشح"
        ].copy()

        x, y, z = st.columns(3)

        with x:
            metric_card("إجمالي المتطوعين", len(candidates))

        with y:
            metric_card("المرشحون", len(eligible))

        with z:
            metric_card("غير المرشحين", len(not_eligible))

        st.markdown("#### قائمة المرشحين")

        if eligible.empty:

            st.warning(
                "لا يوجد متطوعون مستوفون لمتطلبات الفرصة حاليًا."
            )

        else:

            st.dataframe(
                eligible,
                use_container_width=True,
                hide_index=True
            )

            number_needed = int(selected_opp["العدد المطلوب"])
            suggested = eligible.head(number_needed)

            section(
                "مقترح التوزيع",
                "اختاري المرشحين الذين ترغبين في اعتماد ترشيحهم."
            )

            st.dataframe(
                suggested[
                    [
                        "اسم المتطوع",
                        "المهارة",
                        "المدينة",
                        "درجة المطابقة",
                        "أسباب الترشيح"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            if len(suggested) < number_needed:
                st.warning(
                    f"عدد المرشحين المتاحين {len(suggested)} من "
                    f"أصل {number_needed}. يلزم البحث عن متطوعين إضافيين."
                )

            selected_names = st.multiselect(
                "حددي المتطوعين المراد اعتماد ترشيحهم",
                options=eligible["اسم المتطوع"].tolist(),
                default=suggested["اسم المتطوع"].tolist(),
                key=f"selected_{selected_opp_id}"
            )

            if st.button(
                "اعتماد الترشيحات المحددة",
                type="primary",
                use_container_width=True
            ):

                if not selected_names:

                    st.warning("اختاري متطوعًا واحدًا على الأقل.")

                else:

                    selected_rows = eligible[
                        eligible["اسم المتطوع"].isin(selected_names)
                    ]

                    existing_names = st.session_state.assignments[
                        (st.session_state.assignments["رقم الفرصة"] == selected_opp_id) &
                        (st.session_state.assignments["حالة الترشيح"] == "معتمد")
                    ]["اسم المتطوع"].tolist()

                    new_rows = []

                    for _, person in selected_rows.iterrows():

                        if person["اسم المتطوع"] in existing_names:
                            continue

                        new_rows.append({
                            "رقم الفرصة": selected_opp_id,
                            "اسم الفرصة": selected_opp["اسم الفرصة"],
                            "اسم المتطوع": person["اسم المتطوع"],
                            "المهارة": person["المهارة"],
                            "المدينة": person["المدينة"],
                            "التاريخ": str(selected_opp["التاريخ"]),
                            "الفترة": selected_opp["الفترة"],
                            "درجة المطابقة": person["درجة المطابقة"],
                            "حالة الترشيح": "معتمد"
                        })

                    if new_rows:

                        st.session_state.assignments = pd.concat(
                            [
                                st.session_state.assignments,
                                pd.DataFrame(new_rows)
                            ],
                            ignore_index=True
                        )

                        st.success(
                            f"تم اعتماد {len(new_rows)} ترشيح بنجاح."
                        )

                        st.rerun()

                    else:
                        st.info("المتطوعون المحددون مسجلون مسبقًا.")

        with st.expander("عرض المتطوعين غير المرشحين"):

            if not not_eligible.empty:

                st.dataframe(
                    not_eligible[
                        [
                            "اسم المتطوع",
                            "المهارة",
                            "التوفر",
                            "درجة المطابقة",
                            "حالة الترشيح",
                            "أسباب الترشيح"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.success("جميع المتطوعين مؤهلون للترشيح.")

    st.markdown("---")

    section(
        "سجل الترشيحات المعتمدة",
        "المتطوعون الذين اختار المنسق اعتماد ترشيحهم."
    )

    if st.session_state.assignments.empty:
        st.caption("لا توجد ترشيحات معتمدة حتى الآن.")

    else:

        st.dataframe(
            st.session_state.assignments,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# 5. التنبؤ بالاحتياج
# =========================================================

with tabs[4]:

    section(
        "التنبؤ بالاحتياج",
        "تقدير عدد المتطوعين اللازمين لدعم التخطيط المسبق للفعاليات والمهام."
    )

    st.markdown("""
    <div class="panel">
        <div class="panel-title">تقدير الاحتياج التطوعي</div>
        <div class="panel-sub">
        أدخلي بيانات الفعالية للحصول على تقدير أولي لعدد المتطوعين المطلوب.
        </div>
        <div class="small-muted">
        يمكن استخدام هذه الخاصية مع مختلف الفعاليات والمبادرات والمهام الميدانية.
        </div>
    </div>
    """, unsafe_allow_html=True)

    p1, p2 = st.columns(2)

    with p1:

        event_name = st.text_input(
            "اسم الفعالية أو المهمة",
            "فعالية ميدانية"
        )

        event_type = st.selectbox(
            "طبيعة الفعالية",
            [
                "فعالية مجتمعية",
                "فعالية رياضية",
                "فعالية جماهيرية كبيرة",
                "مبادرة صحية",
                "مهمة ميدانية",
                "أخرى"
            ]
        )

        forecast_city = st.selectbox(
            "المدينة",
            [
                "جدة", "مكة المكرمة", "الطائف",
                "المدينة المنورة", "الرياض", "أخرى"
            ],
            key="forecast_city"
        )

    with p2:

        forecast_date = st.date_input(
            "موعد التنفيذ",
            value=date.today(),
            key="forecast_date"
        )

        base_need = st.number_input(
            "العدد الأساسي المتوقع",
            min_value=1,
            max_value=10000,
            value=20
        )

        duration = st.selectbox(
            "مدة الفعالية",
            [
                "أقل من 4 ساعات",
                "4 إلى 8 ساعات",
                "أكثر من 8 ساعات"
            ]
        )

    if st.button(
        "احتساب الاحتياج",
        type="primary",
        use_container_width=True
    ):

        estimate, reserve = make_forecast(
            base_need,
            event_type,
            duration
        )

        st.session_state.last_forecast = {
            "اسم الفعالية": event_name,
            "النوع": event_type,
            "المدينة": forecast_city,
            "التاريخ": str(forecast_date),
            "العدد الأساسي": int(base_need),
            "التقدير": estimate,
            "الاحتياط": reserve
        }

    if "last_forecast" in st.session_state:

        f = st.session_state.last_forecast

        st.markdown("---")
        section("نتيجة التقدير")

        fc1, fc2, fc3 = st.columns(3)

        with fc1:
            metric_card(
                "العدد الأساسي",
                f["العدد الأساسي"],
                "مدخل المنسق"
            )

        with fc2:
            metric_card(
                "الاحتياج التقديري",
                f["التقدير"],
                "التقدير بعد عوامل التخطيط"
            )

        with fc3:
            metric_card(
                "هامش الاحتياط",
                f["الاحتياط"],
                "للتعامل مع تغيرات الاحتياج"
            )

        fig = px.bar(
            x=["العدد الأساسي", "الاحتياج التقديري"],
            y=[f["العدد الأساسي"], f["التقدير"]],
            text=[f["العدد الأساسي"], f["التقدير"]],
            color_discrete_sequence=["#174B36"]
        )

        fig.update_traces(
            textposition="outside",
            textfont=dict(color="#183D2E")
        )

        fig.update_layout(
            xaxis_title="",
            yaxis_title="عدد المتطوعين",
            showlegend=False
        )

        fig = style_chart(fig, 320)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"responsive": True, "displayModeBar": False}
        )

        st.success(
            f"الاحتياج التقديري لفعالية {f['اسم الفعالية']} "
            f"في {f['المدينة']} هو {f['التقدير']} متطوعًا."
        )

        st.caption(
            "ملاحظة: هذا تقدير تخطيطي أولي بمعاملات افتراضية، "
            "وليس تنبؤًا إحصائيًا مدربًا على بيانات تاريخية فعلية."
        )

    st.markdown("---")

    section(
        "التوزيع الجغرافي للفرص",
        "عرض مواقع الفرص التطوعية المسجلة."
    )

    city_coords = {
        "جدة": (21.4858, 39.1925),
        "مكة المكرمة": (21.3891, 39.8579),
        "الطائف": (21.2703, 40.4158),
        "المدينة المنورة": (24.5247, 39.5692),
        "الرياض": (24.7136, 46.6753)
    }

    map_df = opportunities.copy()

    map_df["lat"] = map_df["المدينة"].map(
        lambda x: city_coords.get(x, (np.nan, np.nan))[0]
    )

    map_df["lon"] = map_df["المدينة"].map(
        lambda x: city_coords.get(x, (np.nan, np.nan))[1]
    )

    map_df = map_df.dropna(subset=["lat", "lon"])

    if not map_df.empty:

        st.map(
            map_df.rename(
                columns={"lat": "latitude", "lon": "longitude"}
            ),
            latitude="latitude",
            longitude="longitude",
            size="العدد المطلوب"
        )

    else:
        st.info("لا توجد مواقع مدعومة لعرضها على الخريطة.")


# =========================================================
# 6. التقارير
# =========================================================

with tabs[5]:

    section(
        "التقارير والمؤشرات",
        "ملخصات قابلة للتصدير لدعم المتابعة واتخاذ القرار."
    )

    report_type = st.selectbox(
        "نوع التقرير",
        [
            "تقرير المتطوعين",
            "تقرير الفرص التطوعية",
            "تقرير الترشيحات",
            "تقرير شامل"
        ]
    )

    if report_type == "تقرير المتطوعين":
        report_df = volunteers.copy()

    elif report_type == "تقرير الفرص التطوعية":
        report_df = opportunities.copy()

    elif report_type == "تقرير الترشيحات":
        report_df = st.session_state.assignments.copy()

    else:

        report_df = pd.concat(
            [
                volunteers.assign(**{"نوع السجل": "متطوع"}),
                opportunities.assign(**{"نوع السجل": "فرصة"})
            ],
            ignore_index=True,
            sort=False
        )

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    section("تصدير التقرير")

    col_pdf, col_csv = st.columns(2)

    with col_pdf:

        try:

            pdf_file = create_takatuf_pdf(
                report_df,
                report_type
            )

            st.download_button(
                "📄 تنزيل التقرير بصيغة PDF",
                data=pdf_file,
                file_name="Takatuf_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"تعذر إنشاء ملف PDF: {e}")

    with col_csv:

        csv_data = report_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "📊 تنزيل التقرير بصيغة CSV",
            data=csv_data,
            file_name="Takatuf_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.markdown("---")

    section("مؤشرات الأداء")

    total_volunteers = len(volunteers)

    available = len(
        volunteers[volunteers["التوفر"] == "متاح"]
    )

    available_pct = (
        round(available / total_volunteers * 100, 1)
        if total_volunteers else 0
    )

    m1, m2, m3 = st.columns(3)

    with m1:
        metric_card(
            "نسبة التوفر",
            f"{available_pct}%",
            "من إجمالي المتطوعين"
        )

    with m2:
        metric_card(
            "الترشيحات المعتمدة",
            len(st.session_state.assignments),
            "ضمن سجل الترشيحات"
        )

    with m3:
        metric_card(
            "الفرص المسجلة",
            len(opportunities),
            "ضمن قاعدة الفرص"
        )

    st.markdown("---")

    st.markdown("""
    <div class="panel">
        <div class="panel-title">تكاتف | تنسيق أذكى، لخدمة أعظم</div>
        <div class="panel-sub">
        منصة مساندة لمنسقي التطوع، تجمع بيانات المتطوعين والفرص،
        وتدعم مواءمة المهارات والتوفر مع متطلبات العمل الميداني.
        </div>
        <span class="tag">إدارة المتطوعين</span>
        <span class="tag">التوزيع الذكي</span>
        <span class="tag">التنبؤ بالاحتياج</span>
        <span class="tag">التقارير</span>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# التذييل
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#596B60;font-size:12px;padding:10px;">
    تكاتف · تنسيق أذكى، لخدمة أعظم
</div>
""", unsafe_allow_html=True)
