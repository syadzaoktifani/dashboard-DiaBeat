import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Konfigurasi Halaman ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard Analisis Risiko Diabetes",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Serif+Display&display=swap');

/* ── Root & Global ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* ── Group ID Banner ── */
.group-banner {
    background: linear-gradient(135deg, #0A2342 0%, #1A4A7A 60%, #1E6091 100%);
    border-radius: 0 0 16px 16px;
    padding: 10px 28px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: -1rem -1rem 0 -1rem;
    box-shadow: 0 4px 20px rgba(10, 35, 66, 0.25);
}
.group-badge {
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 8px;
    padding: 6px 18px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.group-badge-label {
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.55);
    font-weight: 500;
}
.group-badge-id {
    font-size: 17px;
    font-weight: 600;
    color: #FFFFFF;
    letter-spacing: 1px;
}
.banner-tagline {
    font-size: 11.5px;
    color: rgba(255,255,255,0.5);
    letter-spacing: 0.5px;
}

/* ── Page Header ── */
.page-header {
    padding: 2rem 0 1.2rem 0;
}
.page-header h1 {
    font-family: 'DM Serif Display', serif;
    font-size: 2rem;
    font-weight: 400;
    color: #0A2342;
    margin: 0;
    line-height: 1.2;
}
.page-header p {
    font-size: 14px;
    color: #5E7A99;
    margin: 0.4rem 0 0 0;
    font-weight: 400;
}

/* ── Divider ── */
.section-divider {
    height: 1px;
    background: linear-gradient(to right, #1E6091 0%, rgba(30,96,145,0.1) 100%);
    margin: 0.5rem 0 1.8rem 0;
    border: none;
}

/* ── KPI Cards ── */
.kpi-wrap {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E5EDF6;
    padding: 1.2rem 1.4rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(10, 35, 66, 0.06);
}
.kpi-wrap::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--accent-color, #1E6091);
    border-radius: 14px 14px 0 0;
}
.kpi-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #7A9BB8;
    font-weight: 500;
    margin-bottom: 8px;
}
.kpi-value {
    font-size: 28px;
    font-weight: 600;
    color: #0A2342;
    line-height: 1;
}
.kpi-sub {
    font-size: 12px;
    color: #A0BBC9;
    margin-top: 6px;
}

/* ── Section Labels ── */
.section-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: #1E6091;
    font-weight: 600;
    margin-bottom: 4px;
}
.section-title {
    font-family: 'DM Serif Display', serif;
    font-size: 1.15rem;
    font-weight: 400;
    color: #0A2342;
    margin: 0 0 4px 0;
}
.section-desc {
    font-size: 13px;
    color: #7A9BB8;
    margin: 0 0 1rem 0;
    line-height: 1.5;
}

/* ── Chart Containers ── */
.chart-card {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E5EDF6;
    padding: 1.4rem 1.5rem;
    box-shadow: 0 2px 12px rgba(10, 35, 66, 0.05);
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0A2342 !important;
    border-right: none;
}
[data-testid="stSidebar"] * {
    color: rgba(255,255,255,0.85) !important;
}
[data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] {
    background-color: rgba(30,96,145,0.6) !important;
}
[data-testid="stSidebar"] label {
    font-size: 11px !important;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: rgba(255,255,255,0.45) !important;
    font-weight: 500;
}
[data-testid="stSidebar"] .sidebar-title {
    font-family: 'DM Serif Display', serif;
    font-size: 1.3rem;
    font-weight: 400;
    color: #FFFFFF !important;
    margin-bottom: 1.4rem;
}

/* ── Plotly chart background ── */
.js-plotly-plot .plotly .bg {
    fill: transparent !important;
}

/* ── Info box ── */
.info-box {
    background: #EEF5FB;
    border-left: 3px solid #1E6091;
    border-radius: 0 8px 8px 0;
    padding: 10px 14px;
    font-size: 13px;
    color: #2A5278;
}
</style>
""", unsafe_allow_html=True)


# ── GROUP ID BANNER ───────────────────────────────────────────────────────────
st.markdown("""
<div class="group-banner">
    <div class="group-badge">
        <div>
            <div class="group-badge-label">ID Kelompok</div>
            <div class="group-badge-id">CC26-PSU012</div>
        </div>
    </div>
    <div class="banner-tagline">Analisis Risiko Diabetes · Proyek Capstone · 2026</div>
</div>
""", unsafe_allow_html=True)


# ── LOAD DATA ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('cleaned_diabetes_belumEncoding.csv')
    return df

df = load_data()


# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-title">🩺 Filter Data</div>', unsafe_allow_html=True)
    st.markdown("---")

    gender_filter = st.multiselect(
        "Pilih Gender",
        options=df["Gender"].unique(),
        default=df["Gender"].unique()
    )

    min_age, max_age = int(df["Age"].min()), int(df["Age"].max())
    age_filter = st.slider(
        "Rentang Usia",
        min_value=min_age,
        max_value=max_age,
        value=(min_age, max_age)
    )

    activity_filter = st.multiselect(
        "Aktivitas Fisik",
        options=df["Physical Activity"].unique(),
        default=df["Physical Activity"].unique()
    )

    st.markdown("---")
    st.markdown(
        '<div style="font-size:11px; color:rgba(255,255,255,0.3); line-height:1.6;">'
        'Gunakan filter di atas untuk mengeksplorasi subset data pasien secara interaktif.'
        '</div>',
        unsafe_allow_html=True
    )


# ── FILTER DATA ───────────────────────────────────────────────────────────────
df_filtered = df[
    (df["Gender"].isin(gender_filter)) &
    (df["Age"].between(age_filter[0], age_filter[1])) &
    (df["Physical Activity"].isin(activity_filter))
]


# ── MAIN HEADER ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>Dashboard Analisis Risiko Diabetes</h1>
    <p>Visualisasi interaktif untuk menjawab pertanyaan bisnis terkait faktor risiko diabetes pada populasi pasien.</p>
</div>
<hr class="section-divider">
""", unsafe_allow_html=True)


# ── KPI METRICS ───────────────────────────────────────────────────────────────
total_patients = len(df_filtered)
diabetic_count = len(df_filtered[df_filtered["Outcome"] == "diabetic"])
pct_diabetic   = (diabetic_count / total_patients * 100) if total_patients > 0 else 0
avg_glucose    = df_filtered["Glucose"].mean() if total_patients > 0 else 0
avg_bmi        = df_filtered["BMI"].mean() if total_patients > 0 else 0

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-wrap" style="--accent-color:#1E6091;">
        <div class="kpi-label">Total Pasien</div>
        <div class="kpi-value">{total_patients:,}</div>
        <div class="kpi-sub">dalam dataset terfilter</div>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-wrap" style="--accent-color:#D64045;">
        <div class="kpi-label">Persentase Diabetik</div>
        <div class="kpi-value">{pct_diabetic:.1f}%</div>
        <div class="kpi-sub">{diabetic_count:,} pasien terdiagnosis</div>
    </div>""", unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-wrap" style="--accent-color:#2E8B57;">
        <div class="kpi-label">Rata-rata Glukosa</div>
        <div class="kpi-value">{avg_glucose:.1f}</div>
        <div class="kpi-sub">mg/dL</div>
    </div>""", unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-wrap" style="--accent-color:#D4832A;">
        <div class="kpi-label">Rata-rata BMI</div>
        <div class="kpi-value">{avg_bmi:.1f}</div>
        <div class="kpi-sub">kg/m²</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<div style='margin-top:2rem;'></div>", unsafe_allow_html=True)


# ── CHART PALETTE ─────────────────────────────────────────────────────────────
PALETTE = {"diabetic": "#D64045", "non-diabetic": "#1E6091"}

CHART_LAYOUT = dict(
    font_family="DM Sans, sans-serif",
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=10, r=10, t=30, b=10),
    legend=dict(
        orientation="h",
        yanchor="bottom", y=1.02,
        xanchor="right",  x=1,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=12)
    ),
    colorway=list(PALETTE.values()),
)


# ── VISUALISASI 1 & 2 ─────────────────────────────────────────────────────────
col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown("""
    <div class="section-label">Distribusi Klinis</div>
    <div class="section-title">Kadar Glukosa: Diabetik vs Non-Diabetik</div>
    <div class="section-desc">Sebaran kadar glukosa sebagai fitur klasifikasi tingkat risiko utama.</div>
    """, unsafe_allow_html=True)

    if total_patients > 0:
        fig_glucose = px.histogram(
            df_filtered,
            x="Glucose",
            color="Outcome",
            barmode="overlay",
            nbins=40,
            color_discrete_map=PALETTE,
            labels={"Glucose": "Kadar Glukosa (mg/dL)", "Outcome": "Status"},
            opacity=0.75
        )
        fig_glucose.update_layout(
            **CHART_LAYOUT,
            yaxis_title="Jumlah Pasien",
            xaxis_title="Kadar Glukosa (mg/dL)",
            bargap=0.05,
        )
        fig_glucose.update_xaxes(showgrid=False, zeroline=False)
        fig_glucose.update_yaxes(showgrid=True, gridcolor="#EEF3F8", zeroline=False)
        st.plotly_chart(fig_glucose, use_container_width=True)
    else:
        st.markdown('<div class="info-box">ℹ️ Tidak ada data untuk ditampilkan pada filter ini.</div>', unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class="section-label">Komposisi Populasi</div>
    <div class="section-title">Status Diabetes pada Pasien Obesitas (BMI > 30)</div>
    <div class="section-desc">Proporsi diabetik pada kelompok obesitas — mendukung fitur peringatan BMI tinggi.</div>
    """, unsafe_allow_html=True)

    df_obese = df_filtered[df_filtered["BMI"] > 30]
    if not df_obese.empty:
        fig_obese = px.pie(
            df_obese,
            names="Outcome",
            color="Outcome",
            color_discrete_map=PALETTE,
            hole=0.55
        )
        fig_obese.update_traces(
            textposition='outside',
            textinfo='percent+label',
            marker=dict(line=dict(color='#FFFFFF', width=2)),
            textfont=dict(size=13, family="DM Sans, sans-serif"),
            pull=[0.04, 0]
        )
        fig_obese.update_layout(**CHART_LAYOUT)
        st.plotly_chart(fig_obese, use_container_width=True)
    else:
        st.markdown('<div class="info-box">ℹ️ Tidak ada data pasien dengan BMI > 30 pada filter ini.</div>', unsafe_allow_html=True)


# ── VISUALISASI 3 ─────────────────────────────────────────────────────────────
st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
st.markdown("""
<div class="section-label">Analisis Komparatif</div>
<div class="section-title">Perbandingan Faktor Klinis Rata-rata</div>
<div class="section-desc">Perbandingan indikator klinis utama antara kelompok diabetik dan non-diabetik untuk mengidentifikasi faktor risiko yang paling signifikan.</div>
""", unsafe_allow_html=True)

if total_patients > 0:
    numeric_cols = ["Glucose", "BMI", "Blood Pressure", "Insulin", "Skin Thickness", "Cholesterol"]
    df_avg       = df_filtered.groupby("Outcome")[numeric_cols].mean().reset_index()
    df_avg_melted = df_avg.melt(id_vars="Outcome", var_name="Faktor Klinis", value_name="Rata-rata")

    fig_factors = px.bar(
        df_avg_melted,
        x="Faktor Klinis",
        y="Rata-rata",
        color="Outcome",
        barmode="group",
        color_discrete_map=PALETTE,
        text_auto='.1f',
        labels={"Rata-rata": "Nilai Rata-rata", "Outcome": "Status"}
    )
    fig_factors.update_traces(
        textposition="outside",
        textfont=dict(size=11, family="DM Sans, sans-serif"),
        marker_line_width=0,
    )
    fig_factors.update_layout(
        **CHART_LAYOUT,
        yaxis_title="Nilai Rata-rata",
        xaxis_title="Indikator Klinis",
        bargroupgap=0.15,
        bargap=0.3,
    )
    fig_factors.update_xaxes(showgrid=False, zeroline=False)
    fig_factors.update_yaxes(showgrid=True, gridcolor="#EEF3F8", zeroline=False)
    st.plotly_chart(fig_factors, use_container_width=True)
else:
    st.markdown('<div class="info-box">ℹ️ Tidak ada data untuk ditampilkan pada filter ini.</div>', unsafe_allow_html=True)


# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("<div style='margin-top: 3rem;'></div>", unsafe_allow_html=True)
st.markdown("""
<hr style="border:none; border-top:1px solid #E5EDF6; margin-bottom:1rem;">
<div style="text-align:center; font-size:12px; color:#A0BBC9; padding-bottom:1rem;">
    CC26-PSU012 &nbsp;·&nbsp; Dashboard Analisis Risiko Diabetes &nbsp;·&nbsp; 2026
</div>
""", unsafe_allow_html=True)