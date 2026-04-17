import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import io
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ReconciliApp · Comptabilité",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg:         #070b14;
    --bg2:        #0d1117;
    --panel:      #0f1623;
    --panel2:     #141c2e;
    --sb-bg:      #1a2540;
    --border:     #1d2d4a;
    --border2:    #2a3f62;
    --accent:     #3b82f6;
    --accent-h:   #60a5fa;
    --violet:     #8b5cf6;
    --violet-h:   #a78bfa;
    --green:      #10b981;
    --red:        #ef4444;
    --amber:      #f59e0b;
    --text:       #f1f5f9;
    --text2:      #cbd5e1;
    --muted:      #8ba3c7;
    --muted2:     #5a7499;
    --font:       'Plus Jakarta Sans', sans-serif;
    --mono:       'JetBrains Mono', monospace;
    --glow-blue:  0 0 28px rgba(59,130,246,0.2);
    --radius:     14px;
    --radius-sm:  9px;
}

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: var(--font) !important;
}

#MainMenu, footer, header { visibility: hidden; }

.block-container {
    padding: 1.5rem 2.5rem 2rem !important;
    max-width: 1440px !important;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track {
    background: rgba(26,37,64,0.6);
    border-radius: 6px;
}
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #3b82f6, #8b5cf6);
    border-radius: 6px;
    border: 2px solid rgba(13,17,23,0.7);
    min-height: 40px;
}
::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #60a5fa, #a78bfa);
    border-width: 1px;
}
::-webkit-scrollbar-thumb:active {
    background: linear-gradient(180deg, #2563eb, #7c3aed);
}
::-webkit-scrollbar-corner { background: transparent; }

/* ── SIDEBAR ─────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: var(--sb-bg) !important;
    border-right: 1px solid var(--border2) !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }
[data-testid="stSidebar"] * { color: var(--text2) !important; }

/* ── FILE UPLOADER ──────────────────────────────────────── */
[data-testid="stFileUploader"] {
    background: rgba(59,130,246,0.04) !important;
    border: 2px dashed rgba(59,130,246,0.3) !important;
    border-radius: var(--radius-sm) !important;
    transition: all 0.25s ease !important;
    padding: 0.3rem !important;
}
[data-testid="stFileUploader"]:hover {
    background: rgba(59,130,246,0.08) !important;
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: transparent !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > span {
    font-size: 0.78rem !important;
    color: var(--muted) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > small {
    font-size: 0.68rem !important;
    color: var(--muted2) !important;
}

/* ── TABS ────────────────────────────────────────────────── */
[data-testid="stTabs"] {
    border-bottom: 1px solid var(--border) !important;
    margin-bottom: 1.5rem !important;
}
[data-testid="stTabs"] button {
    font-family: var(--font) !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    color: var(--muted) !important;
    letter-spacing: 0.02em !important;
    padding: 0.6rem 1rem !important;
    transition: color 0.15s !important;
}
[data-testid="stTabs"] button:hover { color: var(--text2) !important; }
[data-testid="stTabs"] button[aria-selected="true"] {
    color: var(--accent-h) !important;
    border-bottom: 2px solid var(--accent) !important;
    background: rgba(59,130,246,0.06) !important;
}

/* ── METRICS ─────────────────────────────────────────────── */
[data-testid="metric-container"] {
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius) !important;
    padding: 0.9rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
    overflow: visible !important;
}
[data-testid="metric-container"]:hover {
    border-color: var(--border2) !important;
    box-shadow: var(--glow-blue) !important;
}
[data-testid="stMetricValue"] {
    font-family: var(--mono) !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    color: #e2e8f0 !important;
    white-space: nowrap !important;
    overflow: visible !important;
    line-height: 1.4 !important;
}
[data-testid="stMetricLabel"] {
    font-family: var(--font) !important;
    font-size: 0.64rem !important;
    font-weight: 700 !important;
    color: #94a3b8 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
    white-space: nowrap !important;
    overflow: visible !important;
}
[data-testid="stMetricDelta"] {
    font-family: var(--mono) !important;
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    white-space: nowrap !important;
}

/* ── DATAFRAME ───────────────────────────────────────────── */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    overflow: hidden !important;
    background: var(--panel) !important;
}

/* ── BUTTONS ─────────────────────────────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: var(--radius-sm) !important;
    font-family: var(--font) !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.04em !important;
    padding: 0.55rem 1.4rem !important;
    box-shadow: 0 4px 18px rgba(59,130,246,0.28) !important;
    transition: opacity 0.2s, transform 0.15s !important;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}
.stDownloadButton > button {
    background: transparent !important;
    color: var(--accent-h) !important;
    border: 1.5px solid var(--accent) !important;
    border-radius: var(--radius-sm) !important;
    font-family: var(--font) !important;
    font-weight: 600 !important;
    transition: background 0.2s, box-shadow 0.2s !important;
}
.stDownloadButton > button:hover {
    background: rgba(59,130,246,0.09) !important;
    box-shadow: var(--glow-blue) !important;
}

/* ── SELECTBOX ───────────────────────────────────────────── */
[data-baseweb="select"] > div {
    background: var(--panel2) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text) !important;
}

/* ── ALERTS ──────────────────────────────────────────────── */
.stAlert { border-radius: var(--radius-sm) !important; font-size: 0.85rem !important; }

/* ─────────────────────────────────────────────────────────── */
/* CUSTOM COMPONENTS                                           */
/* ─────────────────────────────────────────────────────────── */

.hero-wrap {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    margin-bottom: 1.8rem;
    padding-bottom: 1.2rem;
    border-bottom: 1px solid var(--border);
}
.hero-title {
    font-family: var(--font);
    font-size: 1.9rem;
    font-weight: 800;
    background: linear-gradient(100deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.03em;
    line-height: 1.15;
}
.hero-sub {
    font-size: 0.85rem;
    color: var(--muted);
    margin-top: 0.35rem;
    font-weight: 400;
}

.badge {
    display: inline-flex;
    align-items: center;
    font-family: var(--mono);
    font-size: 0.68rem;
    font-weight: 500;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 2px;
    letter-spacing: 0.03em;
}
.badge-blue   { background: rgba(59,130,246,0.12);  color: #60a5fa; border: 1px solid rgba(59,130,246,0.2); }
.badge-amber  { background: rgba(245,158,11,0.12);  color: #fbbf24; border: 1px solid rgba(245,158,11,0.2); }
.badge-green  { background: rgba(16,185,129,0.12);  color: #34d399; border: 1px solid rgba(16,185,129,0.2); }
.badge-red    { background: rgba(239,68,68,0.12);   color: #f87171; border: 1px solid rgba(239,68,68,0.2); }
.badge-violet { background: rgba(139,92,246,0.12);  color: #a78bfa; border: 1px solid rgba(139,92,246,0.2); }

.card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.3rem 1.5rem;
    margin-bottom: 0.8rem;
}
.card-accent {
    background: linear-gradient(135deg, rgba(59,130,246,0.06), rgba(139,92,246,0.06));
    border-color: rgba(59,130,246,0.28);
    box-shadow: var(--glow-blue);
}

.section-title {
    font-family: var(--font);
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: var(--muted);
    margin-bottom: 0.7rem;
    display: flex;
    align-items: center;
    gap: 6px;
}
.section-title::before {
    content: '';
    display: inline-block;
    width: 3px;
    height: 11px;
    background: linear-gradient(180deg, #3b82f6, #8b5cf6);
    border-radius: 2px;
}

/* SIDEBAR HEADER */
.sb-header {
    padding: 1.2rem 1.2rem 1rem;
    border-bottom: 1px solid var(--border2);
}
.sb-dev {
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted2);
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 5px;
}
.sb-dev::before {
    content: '';
    display: inline-block;
    width: 14px;
    height: 1px;
    background: var(--border2);
}
.sb-logo-name {
    font-family: var(--font);
    font-size: 1.15rem;
    font-weight: 800;
    background: linear-gradient(90deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.02em;
}
.sb-logo-version {
    font-size: 0.65rem;
    color: var(--muted2);
    margin-top: 2px;
    letter-spacing: 0.05em;
}

/* FILE STATUS */
.file-status {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.76rem;
    padding: 0.4rem 0.75rem;
    border-radius: 7px;
    margin-bottom: 4px;
    font-family: var(--font);
    font-weight: 500;
}
.file-ok   { background: rgba(16,185,129,0.1); color: #34d399; border: 1px solid rgba(16,185,129,0.2); }
.file-wait { background: rgba(100,116,139,0.08); color: var(--muted); border: 1px solid rgba(100,116,139,0.15); }

/* PROGRESS */
.progress-wrap {
    background: rgba(10,15,25,0.4);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.9rem 1rem;
    margin: 0.8rem 0;
}
.progress-label {
    font-size: 0.66rem;
    font-weight: 700;
    color: var(--muted2);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.55rem;
}
.progress-steps { display: flex; gap: 5px; }
.p-step {
    flex: 1;
    height: 4px;
    border-radius: 2px;
    background: var(--border2);
    transition: background 0.4s;
}
.p-step.done { background: linear-gradient(90deg, #3b82f6, #8b5cf6); }
.progress-text { font-size: 0.7rem; color: var(--muted2); margin-top: 0.45rem; }

/* RULE CHIPS */
.rule-chip {
    display: inline-flex;
    align-items: center;
    background: rgba(10,15,25,0.5);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 3px 9px;
    font-size: 0.68rem;
    color: var(--muted);
    margin: 2px;
    font-family: var(--mono);
}

/* ONBOARDING STEP CARD */
.ob-step {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.2rem;
    height: 100%;
    transition: border-color 0.2s, box-shadow 0.2s;
}
.ob-step:hover {
    border-color: rgba(59,130,246,0.4);
    box-shadow: var(--glow-blue);
}
.ob-step-done {
    border-color: rgba(16,185,129,0.35) !important;
    background: rgba(16,185,129,0.04) !important;
}
.ob-num {
    width: 30px; height: 30px;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.75rem; font-weight: 800;
    color: white;
    margin-bottom: 0.85rem;
}
.ob-name { font-weight: 700; font-size: 0.9rem; color: #f1f5f9; margin-bottom: 0.3rem; }
.ob-desc { font-size: 0.76rem; color: var(--muted); line-height: 1.55; }
.ob-cols { font-family: var(--mono); font-size: 0.65rem; color: var(--muted2); margin-top: 0.3rem; }

/* UPLOAD ZONE LABEL */
.upload-label {
    display: flex;
    align-items: center;
    gap: 10px;
    background: linear-gradient(135deg, rgba(59,130,246,0.1), rgba(139,92,246,0.1));
    border: 1.5px solid rgba(59,130,246,0.35);
    border-radius: var(--radius);
    padding: 0.75rem 1rem 0.4rem;
    margin-bottom: -4px;
}
.upload-label-icon {
    font-size: 1.4rem;
    filter: drop-shadow(0 0 8px rgba(59,130,246,0.5));
}
.upload-label-text { font-weight: 700; font-size: 0.88rem; color: #f1f5f9; }
.upload-label-sub  { font-size: 0.7rem; color: var(--muted); font-family: var(--mono); }

/* RAPPORT COMPTABLE */
.rapport-section {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
}
.rapport-h1 {
    font-size: 1.1rem; font-weight: 800; color: #f1f5f9;
    margin-bottom: 0.3rem; display: flex; align-items: center; gap: 8px;
}
.rapport-h2 {
    font-size: 0.88rem; font-weight: 700; color: #60a5fa;
    margin: 1rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.06em;
}
.rapport-p { font-size: 0.84rem; color: #8ba3c7; line-height: 1.75; margin-bottom: 0.5rem; }
.rapport-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.5rem 0; border-bottom: 1px solid var(--border);
    font-size: 0.83rem;
}
.rapport-row:last-child { border-bottom: none; }
.rapport-key { color: #8ba3c7; }
.rapport-val { color: #f1f5f9; font-family: var(--mono); font-weight: 600; }
.rapport-val-red { color: #f87171; font-family: var(--mono); font-weight: 700; }
.rapport-val-grn { color: #34d399; font-family: var(--mono); font-weight: 700; }
.rapport-table {
    width: 100%; border-collapse: collapse; font-size: 0.8rem; margin-top: 0.5rem;
}
.rapport-table th {
    text-align: left; padding: 0.5rem 0.8rem;
    background: rgba(59,130,246,0.08); color: #60a5fa;
    font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.08em;
    border-bottom: 1px solid var(--border);
}
.rapport-table td {
    padding: 0.45rem 0.8rem; color: #8ba3c7;
    border-bottom: 1px solid rgba(29,45,74,0.5);
    font-family: var(--mono);
}
.rapport-table tr:last-child td { border-bottom: none; }
.rapport-highlight { background: rgba(239,68,68,0.06); }
.recom-item {
    display: flex; gap: 10px; align-items: flex-start;
    padding: 0.6rem 0; border-bottom: 1px solid rgba(29,45,74,0.4);
    font-size: 0.83rem; color: #8ba3c7;
}
.recom-item:last-child { border-bottom: none; }
.recom-num {
    min-width: 22px; height: 22px;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 0.65rem; font-weight: 800; color: white; margin-top: 1px;
}

.divider { border: none; border-top: 1px solid var(--border); margin: 1rem 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Plus Jakarta Sans, sans-serif', color='#8ba3c7', size=11),
    title_font=dict(family='Plus Jakarta Sans, sans-serif', color='#e2e8f0', size=13),
    legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#1d2d4a', borderwidth=1,
                font=dict(size=11, color='#8ba3c7')),
    xaxis=dict(gridcolor='#1a2540', zerolinecolor='#1a2540', showline=False, tickfont=dict(size=10)),
    yaxis=dict(gridcolor='#1a2540', zerolinecolor='#1a2540', showline=False, tickfont=dict(size=10)),
    margin=dict(l=10, r=10, t=44, b=10),
    hoverlabel=dict(bgcolor='#0f1623', bordercolor='#1d2d4a', font=dict(size=12, color='#f1f5f9')),
)

PROD_COLORS = {
    'GLI': '#3b82f6', 'MRH': '#8b5cf6',
    'MRI': '#14b8a6', 'MRP': '#f59e0b', 'PNO': '#ef4444',
}
PRODUITS = ['GLI', 'MRH', 'MRI', 'MRP', 'PNO']


def fmt_eur(v):
    try:
        return f"€{v:,.0f}".replace(",", " ")
    except Exception:
        return "—"


def extract_produit(ref):
    try:
        code = str(ref).split('-')[1]
        for p in PRODUITS:
            if code.startswith(p):
                return p
        return code
    except Exception:
        return None


def process_data(snap, bo, sage):
    snap_prod = snap.groupby('Produit')['Prime Anonym'].sum().reset_index()
    snap_prod.columns = ['Produit', 'Prime_Snapshot']
    snap_cont = snap.groupby(['Ref Contrats anonymisés', 'Produit'])['Prime Anonym'].sum().reset_index()
    snap_cont.columns = ['Contrat', 'Produit', 'Prime_Snapshot']

    bo = bo.copy()
    annul = bo['description'].str.startswith('Annulation', na=False)
    bo['amount_signed'] = bo['amount anonym']
    bo.loc[annul, 'amount_signed'] *= -1
    bo['Produit'] = bo['policy_internal_ref anonym'].apply(extract_produit)

    bo_prod = bo.groupby('Produit')['amount_signed'].sum().reset_index()
    bo_prod.columns = ['Produit', 'Prime_BO']
    bo_cont = bo.groupby(['policy_internal_ref anonym', 'Produit'])['amount_signed'].sum().reset_index()
    bo_cont.columns = ['Contrat', 'Produit', 'Prime_BO']

    sage = sage.copy()
    sage['Prime_SAGE'] = sage['Montant signé anonymisé'] * -1
    inv_map = bo[['invoice_internal_ref anonym', 'policy_internal_ref anonym', 'Produit']].drop_duplicates('invoice_internal_ref anonym')
    sage = sage.merge(inv_map, left_on='Ref Invoice Anonymisée', right_on='invoice_internal_ref anonym', how='left')

    sage_prod = sage.groupby('Produit')['Prime_SAGE'].sum().reset_index()
    sage_cont = sage.groupby(['policy_internal_ref anonym', 'Produit'])['Prime_SAGE'].sum().reset_index()
    sage_cont.columns = ['Contrat', 'Produit', 'Prime_SAGE']

    df_prod = snap_prod.merge(bo_prod, on='Produit', how='outer').merge(sage_prod, on='Produit', how='outer').fillna(0)
    df_prod['Ecart_Snap_BO']   = df_prod['Prime_Snapshot'] - df_prod['Prime_BO']
    df_prod['Ecart_Snap_SAGE'] = df_prod['Prime_Snapshot'] - df_prod['Prime_SAGE']
    df_prod['Ecart_BO_SAGE']   = df_prod['Prime_BO']       - df_prod['Prime_SAGE']

    df_cont = snap_cont.merge(bo_cont, on=['Contrat', 'Produit'], how='outer').merge(sage_cont, on=['Contrat', 'Produit'], how='outer').fillna(0)
    df_cont['Ecart_Snap_BO']   = df_cont['Prime_Snapshot'] - df_cont['Prime_BO']
    df_cont['Ecart_Snap_SAGE'] = df_cont['Prime_Snapshot'] - df_cont['Prime_SAGE']
    df_cont['Ecart_BO_SAGE']   = df_cont['Prime_BO']       - df_cont['Prime_SAGE']

    annulations = bo[annul][['invoice_internal_ref anonym', 'policy_internal_ref anonym', 'description', 'amount_signed', 'Produit']].copy()
    annulations.columns = ['Invoice', 'Contrat', 'Description', 'Montant', 'Produit']

    return df_prod, df_cont, annulations, bo


def to_excel(df_prod, df_cont, annulations):
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine='xlsxwriter') as writer:
        df_prod.round(2).to_excel(writer, sheet_name='Par Produit', index=False)
        df_cont.round(2).to_excel(writer, sheet_name='Par Contrat', index=False)
        annulations.to_excel(writer, sheet_name='Annulations', index=False)
        wb = writer.book
        for sheet in ['Par Produit', 'Par Contrat', 'Annulations']:
            ws = writer.sheets[sheet]
            ws.set_column('A:A', 30)
            ws.set_column('B:K', 18)
    buf.seek(0)
    return buf.read()


# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE — persistence des fichiers uploadés
# ─────────────────────────────────────────────────────────────────────────────
for _k in ['snap_bytes', 'bo_bytes', 'sage_bytes']:
    if _k not in st.session_state:
        st.session_state[_k] = None

_snap_ok = st.session_state['snap_bytes'] is not None
_bo_ok   = st.session_state['bo_bytes']   is not None
_sage_ok = st.session_state['sage_bytes'] is not None
_n_ok    = sum([_snap_ok, _bo_ok, _sage_ok])

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR — sans uploaders
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-header">
        <div class="sb-dev">Développé par Achraf BEN YOUNES</div>
        <div class="sb-logo-name">⚖️ ReconciliApp</div>
        <div class="sb-logo-version">Rapprochement Comptable · v2.0</div>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        st.markdown("<div style='padding: 0 0.9rem;'>", unsafe_allow_html=True)

        # Statut des fichiers (lecture session_state uniquement)
        st.markdown(
            "<div class='section-title' style='margin-top:1rem;'>Statut des fichiers</div>",
            unsafe_allow_html=True
        )
        p1 = "done" if _snap_ok else ""
        p2 = "done" if _bo_ok   else ""
        p3 = "done" if _sage_ok else ""
        s_txt = "s" if _n_ok != 1 else ""
        st.markdown(
            f'<div class="progress-wrap">'
            f'  <div class="progress-label">Progression</div>'
            f'  <div class="progress-steps">'
            f'    <div class="p-step {p1}"></div>'
            f'    <div class="p-step {p2}"></div>'
            f'    <div class="p-step {p3}"></div>'
            f'  </div>'
            f'  <div class="progress-text">{_n_ok} / 3 fichier{s_txt} chargé{s_txt}</div>'
            f'</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<div class="file-status {"file-ok" if _snap_ok else "file-wait"}">{"✓" if _snap_ok else "○"} Snapshot</div>'
            f'<div class="file-status {"file-ok" if _bo_ok else "file-wait"}">{"✓" if _bo_ok else "○"} Comptes 700 BO</div>'
            f'<div class="file-status {"file-ok" if _sage_ok else "file-wait"}">{"✓" if _sage_ok else "○"} SAGE</div>',
            unsafe_allow_html=True
        )

        # Bouton réinitialiser (visible seulement si des fichiers sont chargés)
        if _n_ok > 0:
            st.markdown("<div style='margin-top:0.6rem;'></div>", unsafe_allow_html=True)
            if st.button("↺ Réinitialiser les fichiers", use_container_width=True):
                st.session_state['snap_bytes'] = None
                st.session_state['bo_bytes']   = None
                st.session_state['sage_bytes'] = None
                st.rerun()

        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown("<div class='section-title'>Filtres d'analyse</div>", unsafe_allow_html=True)

        prod_filter = st.multiselect(
            "Produits à analyser", PRODUITS, default=PRODUITS,
            help="Lignes de produit à inclure dans l'analyse"
        )
        seuil_ecart = st.slider(
            "Seuil d'alerte écart (€)", 0, 5000, 100, 50,
            help="Tout écart supérieur à ce montant sera signalé comme alerte"
        )

        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown("""
        <div style="padding-bottom:1rem;">
            <div class="section-title">Règles de traitement</div>
            <span class="rule-chip">BO annulations × −1</span>
            <span class="rule-chip">SAGE montants × −1</span>
            <span class="rule-chip">SAGE → contrat via BO</span>
            <span class="rule-chip">Produit ← ref contrat</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div>
        <div class="hero-title">Rapprochement Comptable</div>
        <div class="hero-sub">Comparaison Snapshot · Comptes 700 BO · SAGE — Assurance Primes</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# ONBOARDING — upload dans la zone principale
# ─────────────────────────────────────────────────────────────────────────────
if not (_snap_ok and _bo_ok and _sage_ok):

    _, center, _ = st.columns([1, 5, 1])
    with center:
        st.markdown("""
        <div style="text-align:center; padding:1.5rem 0 1rem;">
            <div style="font-size:3.4rem; margin-bottom:0.9rem;
                        filter:drop-shadow(0 0 26px rgba(59,130,246,0.5));">⚖️</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:1.7rem; font-weight:800;
                        background:linear-gradient(100deg,#60a5fa,#a78bfa);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                        letter-spacing:-0.02em; margin-bottom:0.7rem;">
                Bienvenue sur ReconciliApp
            </div>
            <div style="color:#8ba3c7; font-size:0.88rem; line-height:1.7;
                        max-width:540px; margin:0 auto 0.6rem;">
                Chargez vos <strong style="color:#8ba3c7; text-decoration:underline;
                text-decoration-color:rgba(139,92,246,0.5); text-underline-offset:3px;">
                3 fichiers Excel</strong> ci-dessous pour lancer l'analyse de rapprochement
                comptable automatique.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── CARTES D'UPLOAD ──────────────────────────────────────────────────────
    UPLOAD_DEFS = [
        ("📄", "Snapshot",        "Étape 1",
         "Export Snapshot de la base contrats — primes assurance",
         "Colonnes : Produit · Ref Contrats anonymisés · Prime Anonym",
         "snap_main", _snap_ok),
        ("📊", "Comptes 700 BO",  "Étape 2",
         "Flux de facturation Back-Office avec les annulations",
         "Colonnes : amount anonym · description · policy_internal_ref anonym",
         "bo_main", _bo_ok),
        ("📒", "SAGE",            "Étape 3",
         "Comptabilité générale — montants signés officiels",
         "Colonnes : Montant signé anonymisé · Ref Invoice Anonymisée",
         "sage_main", _sage_ok),
    ]

    u1, u2, u3 = st.columns(3, gap="medium")
    new_files = {}
    for col_w, (icon, name, step, desc, cols_hint, ukey, already) in zip([u1, u2, u3], UPLOAD_DEFS):
        with col_w:
            badge = (
                '<span class="badge badge-green">✓ Chargé</span>'
                if already else
                '<span class="badge badge-amber">En attente</span>'
            )
            # En-tête de la carte avec nom bien visible
            st.markdown(
                f'<div style="background:linear-gradient(135deg,rgba(59,130,246,0.12),rgba(139,92,246,0.1));'
                f'border:1.5px solid rgba(59,130,246,0.3); border-bottom:none;'
                f'border-radius:12px 12px 0 0; padding:1rem 1.1rem 0.7rem;">'
                f'  <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:0.5rem;">'
                f'    <div style="display:flex; align-items:center; gap:8px;">'
                f'      <span style="font-size:1.6rem; filter:drop-shadow(0 0 8px rgba(59,130,246,0.4));">{icon}</span>'
                f'      <div>'
                f'        <div style="font-size:0.65rem; color:#5a7499; font-weight:600; '
                f'text-transform:uppercase; letter-spacing:0.1em;">{step}</div>'
                f'        <div style="font-size:1rem; font-weight:800; color:#f1f5f9; '
                f'letter-spacing:-0.01em;">{name}</div>'
                f'      </div>'
                f'    </div>'
                f'    {badge}'
                f'  </div>'
                f'  <div style="font-size:0.76rem; color:#8ba3c7; line-height:1.5; margin-bottom:0.3rem;">{desc}</div>'
                f'  <div style="font-family:\'JetBrains Mono\',monospace; font-size:0.63rem; '
                f'color:#475569;">{cols_hint}</div>'
                f'</div>',
                unsafe_allow_html=True
            )
            uploaded = st.file_uploader(
                name, type=['xlsx', 'xls'], key=ukey,
                label_visibility="collapsed"
            )
            new_files[ukey] = uploaded

    # Persister les bytes dès qu'un fichier est uploadé
    if new_files.get('snap_main'):
        st.session_state['snap_bytes'] = new_files['snap_main'].read()
    if new_files.get('bo_main'):
        st.session_state['bo_bytes'] = new_files['bo_main'].read()
    if new_files.get('sage_main'):
        st.session_state['sage_bytes'] = new_files['sage_main'].read()

    # Recalcul après persistance
    _snap_ok = st.session_state['snap_bytes'] is not None
    _bo_ok   = st.session_state['bo_bytes']   is not None
    _sage_ok = st.session_state['sage_bytes'] is not None
    _n_ok    = sum([_snap_ok, _bo_ok, _sage_ok])

    if not (_snap_ok and _bo_ok and _sage_ok):
        missing = [n for n, ok in [("Snapshot", _snap_ok), ("Comptes 700 BO", _bo_ok), ("SAGE", _sage_ok)] if not ok]
        miss_html = " · ".join(
            f'<span style="color:#f87171; font-weight:600;">{m}</span>' for m in missing
        )
        st.markdown(
            f'<div style="text-align:center; font-size:0.8rem; color:#5a7499; margin-top:1rem; padding:0.8rem;">'
            f'{_n_ok}/3 fichier{"s" if _n_ok != 1 else ""} chargé{"s" if _n_ok != 1 else ""}'
            f'{"  —  " + ("manquant : " if len(missing)==1 else "manquants : ") + miss_html if missing else ""}'
            f'</div>',
            unsafe_allow_html=True
        )
        st.stop()
    else:
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# LOAD DATA depuis session_state
# ─────────────────────────────────────────────────────────────────────────────
try:
    with st.spinner("Chargement et traitement des fichiers..."):
        snap_df = pd.read_excel(io.BytesIO(st.session_state['snap_bytes']))
        bo_df   = pd.read_excel(io.BytesIO(st.session_state['bo_bytes']))
        sage_df = pd.read_excel(io.BytesIO(st.session_state['sage_bytes']))
except Exception as e:
    st.error(f"Erreur lors du chargement : {e}")
    st.info("Vérifiez que vos fichiers contiennent bien les colonnes attendues.")
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# PROCESS
# ─────────────────────────────────────────────────────────────────────────────
try:
    df_prod_full, df_cont_full, annulations, bo_enriched = process_data(snap_df, bo_df, sage_df)
except Exception as e:
    st.error(f"Erreur lors du traitement : {e}")
    st.info("Vérifiez que vos fichiers contiennent bien les colonnes attendues.")
    st.stop()

df_prod = df_prod_full[df_prod_full['Produit'].isin(prod_filter)].copy()
df_cont = df_cont_full[df_cont_full['Produit'].isin(prod_filter)].copy()

# ─────────────────────────────────────────────────────────────────────────────
# KPI ROW
# ─────────────────────────────────────────────────────────────────────────────
total_snap     = df_prod['Prime_Snapshot'].sum()
total_bo       = df_prod['Prime_BO'].sum()
total_sage     = df_prod['Prime_SAGE'].sum()
total_ecart_sb = df_prod['Ecart_Snap_BO'].sum()
total_ecart_ss = df_prod['Ecart_Snap_SAGE'].sum()
nb_contrats    = len(df_cont)
nb_alertes     = int((df_cont['Ecart_Snap_BO'].abs() > seuil_ecart).sum())
nb_annulations = len(annulations)

k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Prime Snapshot",   fmt_eur(total_snap))
k2.metric("Prime BO",         fmt_eur(total_bo),    f"{total_ecart_sb:+,.0f} €".replace(",", " "))
k3.metric("Prime SAGE",       fmt_eur(total_sage),   f"{total_ecart_ss:+,.0f} €".replace(",", " "))
k4.metric("Contrats analysés", f"{nb_contrats:,}".replace(",", " "))
k5.metric("Alertes > seuil",  f"{nb_alertes}",      delta_color="inverse")
k6.metric("Annulations BO",   f"{nb_annulations}")

st.markdown("<div style='margin-bottom:1.5rem;'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────────────────────────────────────
tabs = st.tabs(["📊 Vue d'ensemble", "🏷️ Par Produit", "📋 Par Contrat", "🚨 Anomalies", "📥 Export", "📄 Rapport Comptable"])

# ── TAB 1 ─────────────────────────────────────────────────────────────────────
with tabs[0]:
    col1, col2 = st.columns([3, 2], gap="medium")

    with col1:
        st.markdown('<div class="section-title">Primes totales par source</div>', unsafe_allow_html=True)
        fig_bar = go.Figure()
        sources  = ['Prime_Snapshot', 'Prime_BO', 'Prime_SAGE']
        labels   = ['Snapshot', 'BO', 'SAGE']
        bar_cols = ['#3b82f6', '#8b5cf6', '#14b8a6']

        for produit in df_prod['Produit']:
            row = df_prod[df_prod['Produit'] == produit].iloc[0]
            for src, lbl, col in zip(sources, labels, bar_cols):
                fig_bar.add_trace(go.Bar(
                    name=lbl, x=[produit], y=[row[src]],
                    marker_color=col, marker_line=dict(width=0),
                    legendgroup=lbl,
                    showlegend=(produit == df_prod['Produit'].iloc[0]),
                    width=0.22,
                    text=f"{row[src]/1000:.1f}k",
                    textposition='outside',
                    textfont=dict(size=9, color='#64748b'),
                ))
        fig_bar.update_layout(**PLOTLY_LAYOUT, barmode='group', height=340,
                              title='Primes par Produit & Source (€)', bargap=0.3, bargroupgap=0.06)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">Répartition Snapshot par produit</div>', unsafe_allow_html=True)
        fig_pie = go.Figure(go.Pie(
            labels=df_prod['Produit'],
            values=df_prod['Prime_Snapshot'],
            hole=0.6,
            marker=dict(
                colors=[PROD_COLORS.get(p, '#888') for p in df_prod['Produit']],
                line=dict(color='#070b14', width=3)
            ),
            textinfo='label+percent',
            textfont=dict(size=11),
            hovertemplate='<b>%{label}</b><br>%{value:,.0f} €<br>%{percent}<extra></extra>',
        ))
        fig_pie.update_layout(
            **PLOTLY_LAYOUT, height=340, title='Répartition Snapshot',
            annotations=[dict(text='Snapshot', x=0.5, y=0.5,
                              font=dict(size=12, color='#64748b'), showarrow=False)]
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    col3, col4 = st.columns(2, gap="medium")
    with col3:
        st.markdown('<div class="section-title">Écarts par source & produit</div>', unsafe_allow_html=True)
        fig_ecart = go.Figure()
        produits = df_prod['Produit'].tolist()
        fig_ecart.add_trace(go.Bar(name='Snap vs BO',   x=produits, y=df_prod['Ecart_Snap_BO'].tolist(),   marker_color='#f59e0b', marker_line=dict(width=0)))
        fig_ecart.add_trace(go.Bar(name='Snap vs SAGE', x=produits, y=df_prod['Ecart_Snap_SAGE'].tolist(), marker_color='#ef4444', marker_line=dict(width=0)))
        fig_ecart.add_trace(go.Bar(name='BO vs SAGE',   x=produits, y=df_prod['Ecart_BO_SAGE'].tolist(),   marker_color='#a78bfa', marker_line=dict(width=0)))
        fig_ecart.add_hline(y=0, line_color='#334155', line_width=1.5)
        fig_ecart.update_layout(**PLOTLY_LAYOUT, barmode='group', height=280, title='Écarts entre sources (€)')
        st.plotly_chart(fig_ecart, use_container_width=True)

    with col4:
        st.markdown('<div class="section-title">Distribution des écarts par contrat</div>', unsafe_allow_html=True)
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(x=df_cont['Ecart_Snap_BO'].clip(-5000, 5000),
                                        nbinsx=40, name='Snap vs BO', marker_color='#f59e0b',
                                        marker_line=dict(width=0), opacity=0.75))
        fig_hist.add_trace(go.Histogram(x=df_cont['Ecart_Snap_SAGE'].clip(-5000, 5000),
                                        nbinsx=40, name='Snap vs SAGE', marker_color='#ef4444',
                                        marker_line=dict(width=0), opacity=0.65))
        fig_hist.update_layout(**PLOTLY_LAYOUT, barmode='overlay', height=280,
                               title='Distribution écarts/contrat — clippé ±5 000 €')
        st.plotly_chart(fig_hist, use_container_width=True)

# ── TAB 2 ─────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.markdown('<div class="section-title">Synthèse par produit</div>', unsafe_allow_html=True)
    display_prod = df_prod.copy()
    for c in ['Prime_Snapshot', 'Prime_BO', 'Prime_SAGE', 'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']:
        display_prod[c] = display_prod[c].apply(lambda x: f"{x:,.0f} €")
    st.dataframe(display_prod.set_index('Produit'), use_container_width=True, height=220)

    st.markdown("<div style='margin-bottom:1rem;'></div>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2, gap="medium")
    with col_a:
        st.markdown('<div class="section-title">Waterfall — Écart Snapshot → BO</div>', unsafe_allow_html=True)
        fig_wf = go.Figure(go.Waterfall(
            name="Écart", orientation="v",
            x=df_prod['Produit'].tolist(), y=df_prod['Ecart_Snap_BO'].tolist(),
            connector=dict(line=dict(color="#1d2d4a", width=1)),
            increasing=dict(marker_color="#10b981"),
            decreasing=dict(marker_color="#ef4444"),
            totals=dict(marker_color="#3b82f6"),
            text=[f"{v:,.0f}€" for v in df_prod['Ecart_Snap_BO']],
            textposition="outside", textfont=dict(size=10, color='#94a3b8'),
        ))
        fig_wf.update_layout(**PLOTLY_LAYOUT, height=300, title='Écart Snapshot – BO (€)')
        st.plotly_chart(fig_wf, use_container_width=True)

    with col_b:
        st.markdown('<div class="section-title">Heatmap des écarts</div>', unsafe_allow_html=True)
        heat_data = df_prod[['Produit', 'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']].set_index('Produit')
        heat_data.columns = ['Snap vs BO', 'Snap vs SAGE', 'BO vs SAGE']
        fig_heat = go.Figure(go.Heatmap(
            z=heat_data.values, x=heat_data.columns.tolist(), y=heat_data.index.tolist(),
            colorscale=[[0, '#ef4444'], [0.5, '#0f1623'], [1, '#10b981']],
            text=[[f"{v:,.0f}€" for v in row] for row in heat_data.values],
            texttemplate="%{text}", textfont=dict(size=11, family='JetBrains Mono'),
            hovertemplate="Produit: %{y}<br>Comparaison: %{x}<br>Écart: %{z:,.0f}€<extra></extra>",
        ))
        fig_heat.update_layout(**PLOTLY_LAYOUT, height=300, title='Heatmap des écarts (€)')
        st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown('<div class="section-title">Corrélation Snapshot vs BO</div>', unsafe_allow_html=True)
    fig_sc = go.Figure()
    for p in df_prod['Produit']:
        row = df_prod[df_prod['Produit'] == p].iloc[0]
        fig_sc.add_trace(go.Scatter(
            x=[row['Prime_Snapshot']], y=[row['Prime_BO']],
            mode='markers+text', name=p, text=[p], textposition='top center',
            textfont=dict(size=10, color='#94a3b8'),
            marker=dict(size=18, color=PROD_COLORS.get(p, '#888'),
                        line=dict(width=2, color='#070b14'), opacity=0.9)
        ))
    max_v = max(df_prod['Prime_Snapshot'].max(), df_prod['Prime_BO'].max()) * 1.05
    fig_sc.add_trace(go.Scatter(x=[0, max_v], y=[0, max_v], mode='lines', name='Parité',
                                line=dict(color='#334155', dash='dash', width=1.5)))
    fig_sc.update_layout(**PLOTLY_LAYOUT, height=320,
                         title='Primes Snapshot vs BO par Produit (ligne pointillée = parité parfaite)',
                         xaxis_title='Prime Snapshot (€)', yaxis_title='Prime BO (€)')
    st.plotly_chart(fig_sc, use_container_width=True)

# ── TAB 3 ─────────────────────────────────────────────────────────────────────
with tabs[2]:
    c1, c2, c3 = st.columns([2, 2, 1])
    with c1:
        prod_sel = st.selectbox("Filtrer par produit", ['Tous'] + PRODUITS)
    with c2:
        tri_col = st.selectbox("Trier par", ['Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE', 'Prime_Snapshot'],
                               format_func=lambda x: x.replace('_', ' '))
    with c3:
        tri_asc = st.selectbox("Ordre", ['Décroissant', 'Croissant']) == 'Croissant'

    df_view = df_cont.copy()
    if prod_sel != 'Tous':
        df_view = df_view[df_view['Produit'] == prod_sel]
    df_view = df_view.sort_values(tri_col, ascending=tri_asc).reset_index(drop=True)

    st.markdown(f'<div class="section-title">Top 15 contrats — {tri_col.replace("_", " ")}</div>', unsafe_allow_html=True)
    top15 = df_view.head(15)
    fig_top = go.Figure()
    fig_top.add_trace(go.Bar(
        x=top15['Contrat'], y=top15[tri_col],
        marker_color=[PROD_COLORS.get(p, '#888') for p in top15['Produit']],
        marker_line=dict(width=0),
        text=[f"{v:,.0f}€" for v in top15[tri_col]],
        textposition='outside', textfont=dict(size=9),
    ))
    fig_top.add_hline(y=seuil_ecart, line_dash='dot', line_color='#f59e0b',
                      annotation_text=f"Seuil {seuil_ecart} €", annotation_position="top right",
                      annotation_font=dict(color='#f59e0b', size=10))
    _top_layout = {**PLOTLY_LAYOUT, 'height': 300,
                   'title': f'Top 15 contrats par {tri_col.replace("_", " ")}',
                   'xaxis': {**PLOTLY_LAYOUT['xaxis'], 'tickangle': -40, 'tickfont': dict(size=8)}}
    fig_top.update_layout(**_top_layout)
    st.plotly_chart(fig_top, use_container_width=True)

    st.markdown(f'<div class="section-title">{len(df_view)} contrats — données détaillées</div>', unsafe_allow_html=True)
    disp = df_view.head(200).copy()
    for c in ['Prime_Snapshot', 'Prime_BO', 'Prime_SAGE', 'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']:
        disp[c] = disp[c].apply(lambda x: f"{x:,.0f} €")
    st.dataframe(
        disp[['Contrat', 'Produit', 'Prime_Snapshot', 'Prime_BO', 'Prime_SAGE',
              'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']],
        use_container_width=True, height=380
    )
    if len(df_view) > 200:
        st.caption(f"Affichage limité à 200 lignes sur {len(df_view)} — affinez les filtres.")

# ── TAB 4 ─────────────────────────────────────────────────────────────────────
with tabs[3]:
    alertes = df_cont[df_cont['Ecart_Snap_BO'].abs() > seuil_ecart].sort_values(
        'Ecart_Snap_BO', key=abs, ascending=False
    )

    a1, a2, a3, a4 = st.columns(4)
    a1.metric("Contrats en alerte",  len(alertes))
    a2.metric("Écart max absolu",    fmt_eur(alertes['Ecart_Snap_BO'].abs().max()) if len(alertes) else "—")
    a3.metric("Écart total Snap-BO", fmt_eur(alertes['Ecart_Snap_BO'].sum())       if len(alertes) else "—")
    a4.metric("Produit le + impacté",alertes['Produit'].value_counts().index[0]    if len(alertes) else "—")

    st.markdown("<div style='margin-bottom:1rem;'></div>", unsafe_allow_html=True)

    col_al1, col_al2 = st.columns([3, 2], gap="medium")
    with col_al1:
        st.markdown('<div class="section-title">Amplitude des écarts — vue Bubble</div>', unsafe_allow_html=True)
        fig_bub = go.Figure()
        for p in prod_filter:
            sub = alertes[alertes['Produit'] == p]
            if len(sub) == 0:
                continue
            fig_bub.add_trace(go.Scatter(
                x=sub['Prime_Snapshot'], y=sub['Ecart_Snap_BO'], mode='markers', name=p,
                marker=dict(size=np.clip(sub['Ecart_Snap_BO'].abs() / 500 + 8, 8, 44),
                            color=PROD_COLORS.get(p, '#888'), opacity=0.8,
                            line=dict(width=1.5, color='#070b14')),
                text=sub['Contrat'],
                hovertemplate="<b>%{text}</b><br>Snapshot: %{x:,.0f} €<br>Écart: %{y:,.0f} €<extra></extra>"
            ))
        fig_bub.add_hline(y=0, line_color='#334155', line_width=1.5)
        fig_bub.update_layout(**PLOTLY_LAYOUT, height=360,
                              title='Écart Snap-BO vs Prime Snapshot (taille bulle = amplitude)',
                              xaxis_title='Prime Snapshot (€)', yaxis_title='Écart Snap-BO (€)')
        st.plotly_chart(fig_bub, use_container_width=True)

    with col_al2:
        st.markdown('<div class="section-title">Alertes par produit</div>', unsafe_allow_html=True)
        alert_by_prod = alertes.groupby('Produit').size().reset_index(name='Nb alertes')
        fig_al = go.Figure(go.Bar(
            x=alert_by_prod['Produit'], y=alert_by_prod['Nb alertes'],
            marker_color=[PROD_COLORS.get(p, '#888') for p in alert_by_prod['Produit']],
            marker_line=dict(width=0),
            text=alert_by_prod['Nb alertes'], textposition='outside',
            textfont=dict(size=11, color='#94a3b8'),
        ))
        fig_al.update_layout(**PLOTLY_LAYOUT, height=360, title='Nb contrats en alerte par produit')
        st.plotly_chart(fig_al, use_container_width=True)

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Lignes d'annulation détectées (Comptes 700 BO)</div>", unsafe_allow_html=True)
    col_an1, col_an2 = st.columns([3, 2])
    with col_an1:
        annul_by_prod = annulations.groupby('Produit')['Montant'].sum().reset_index()
        fig_ann = go.Figure(go.Bar(
            x=annul_by_prod['Produit'], y=annul_by_prod['Montant'],
            marker_color='#ef4444', marker_line=dict(width=0),
            text=[f"{v:,.0f} €" for v in annul_by_prod['Montant']], textposition='outside',
            textfont=dict(size=10, color='#94a3b8'),
        ))
        fig_ann.update_layout(**PLOTLY_LAYOUT, height=280,
                              title=f'{len(annulations)} annulations — montant par produit (€)')
        st.plotly_chart(fig_ann, use_container_width=True)
    with col_an2:
        st.dataframe(annulations[['Produit', 'Contrat', 'Montant']].head(50),
                     use_container_width=True, height=280)

    st.markdown("<div class='section-title'>Détail des contrats en alerte</div>", unsafe_allow_html=True)
    if len(alertes) == 0:
        st.success("Aucune alerte — tous les écarts sont sous le seuil défini.")
    else:
        disp_al = alertes.head(100).copy()
        for c in ['Prime_Snapshot', 'Prime_BO', 'Prime_SAGE', 'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']:
            disp_al[c] = disp_al[c].apply(lambda x: f"{x:,.0f} €")
        st.dataframe(
            disp_al[['Contrat', 'Produit', 'Prime_Snapshot', 'Prime_BO', 'Prime_SAGE',
                     'Ecart_Snap_BO', 'Ecart_Snap_SAGE', 'Ecart_BO_SAGE']],
            use_container_width=True, height=320
        )

# ── TAB 5 ─────────────────────────────────────────────────────────────────────
with tabs[4]:
    col_ex1, col_ex2 = st.columns(2, gap="large")

    with col_ex1:
        st.markdown("""
        <div class="card card-accent">
            <div class="section-title">Rapport Excel complet</div>
            <div style="color:#8ba3c7; font-size:0.84rem; line-height:1.8; margin-top:0.5rem;">
                Génère un fichier <strong style="color:#e2e8f0;">.xlsx</strong> avec 3 onglets :<br>
                <span class="badge badge-blue">Par Produit</span> synthèse des 5 produits<br>
                <span class="badge badge-violet">Par Contrat</span> détail de tous les contrats<br>
                <span class="badge badge-amber">Annulations</span> lignes BO annulées
            </div>
        </div>
        """, unsafe_allow_html=True)
        excel_bytes = to_excel(df_prod, df_cont, annulations)
        st.download_button(
            label="Télécharger le rapport Excel",
            data=excel_bytes,
            file_name=f"rapprochement_{pd.Timestamp.today().strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    with col_ex2:
        nb_al_str = str(nb_alertes)
        seuil_str = str(seuil_ecart)
        st.markdown(
            '<div class="card">'
            '<div class="section-title">Export CSV — Alertes uniquement</div>'
            '<div style="color:#8ba3c7; font-size:0.84rem; line-height:1.8; margin-top:0.5rem;">'
            'Contrats présentant un écart Snapshot vs BO<br>'
            f'supérieur au seuil configuré de <strong style="color:#f59e0b;">{seuil_str} €</strong>.<br>'
            f'<span class="badge badge-red">{nb_al_str} contrats</span> dans ce fichier'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )
        alertes_csv = df_cont[df_cont['Ecart_Snap_BO'].abs() > seuil_ecart]
        st.download_button(
            label="Télécharger les alertes CSV",
            data=alertes_csv.to_csv(index=False, decimal=',', sep=';').encode('utf-8-sig'),
            file_name=f"alertes_{pd.Timestamp.today().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Résumé exécutif automatique</div>', unsafe_allow_html=True)

    max_ecart_prod = df_prod.loc[df_prod['Ecart_Snap_BO'].abs().idxmax(), 'Produit']
    max_ecart_val  = df_prod['Ecart_Snap_BO'].abs().max()
    date_str       = pd.Timestamp.today().strftime('%d/%m/%Y')
    col_prod       = PROD_COLORS.get(max_ecart_prod, '#888')
    col_sb         = '#f87171' if abs(total_ecart_sb) > 100 else '#34d399'
    col_ss         = '#f87171' if abs(total_ecart_ss) > 100 else '#34d399'
    col_al         = '#f87171' if nb_alertes > 0 else '#34d399'

    st.markdown(
        '<div class="card card-accent">'
        '<div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:1rem;">'
        f'  <div style="font-weight:700; font-size:0.95rem; color:#60a5fa;">Rapport — {date_str}</div>'
        '  <div>'
        f'    <span class="badge badge-blue">{len(prod_filter)} produits</span>'
        '    <span class="badge badge-violet">3 sources</span>'
        '  </div>'
        '</div>'
        '<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.6rem 2rem; font-size:0.83rem; color:#8ba3c7; line-height:1.9;">'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Périmètre</span><br>{nb_contrats} contrats analysés</div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Annulations BO</span><br>{nb_annulations} lignes (× −1)</div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Prime Snapshot</span><br>{fmt_eur(total_snap)}</div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Prime BO</span><br>{fmt_eur(total_bo)} — écart <span style="color:{col_sb};">{fmt_eur(total_ecart_sb)}</span></div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Prime SAGE</span><br>{fmt_eur(total_sage)} — écart <span style="color:{col_ss};">{fmt_eur(total_ecart_ss)}</span></div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Produit + impacté</span><br><span style="color:{col_prod};">{max_ecart_prod}</span> — {fmt_eur(max_ecart_val)}</div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">Contrats en alerte</span><br><span style="color:{col_al}; font-weight:600;">{nb_alertes}</span> / {nb_contrats} (seuil {seuil_ecart} €)</div>'
        f'  <div><span style="color:#cbd5e1; font-weight:600;">SAGE inversé</span><br>{len(sage_df)} lignes × −1</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

# ── TAB 6 — RAPPORT COMPTABLE ─────────────────────────────────────────────────
with tabs[5]:

    date_rapport = pd.Timestamp.today().strftime('%d %B %Y').capitalize()

    # ── EN-TÊTE ──────────────────────────────────────────────────────────────
    st.markdown(
        '<div class="rapport-section card-accent">'
        '<div style="display:flex; align-items:flex-start; justify-content:space-between;">'
        '<div>'
        f'<div class="rapport-h1">📄 Rapport de Rapprochement Comptable</div>'
        f'<div style="color:#8ba3c7; font-size:0.82rem; margin-top:4px;">Établi le {date_rapport} · '
        f'Périmètre : {len(prod_filter)} produit{"s" if len(prod_filter)>1 else ""} · '
        f'{nb_contrats} contrats · 3 sources</div>'
        '</div>'
        f'<span class="badge badge-{"red" if nb_alertes > 0 else "green"}" style="font-size:0.75rem; padding:6px 14px;">'
        f'{"⚠ " + str(nb_alertes) + " alerte(s)" if nb_alertes > 0 else "✓ RAS"}</span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    r1, r2 = st.columns(2, gap="medium")

    # ── SECTION 1 — CONTEXTE ET SOURCES ─────────────────────────────────────
    with r1:
        st.markdown("""
        <div class="rapport-section">
            <div class="rapport-h2">1 · Contexte et sources de données</div>
            <div class="rapport-p">
                Cette analyse compare trois sources comptables indépendantes afin de détecter
                tout écart non justifié dans les primes d'assurance portées aux produits
                GLI, MRH, MRI, MRP et PNO.
            </div>
            <div class="rapport-h2">Sources utilisées</div>
            <div class="rapport-row">
                <span class="rapport-key">📄 Snapshot</span>
                <span class="rapport-val">Référentiel contrats — primes théoriques</span>
            </div>
            <div class="rapport-row">
                <span class="rapport-key">📊 Comptes 700 BO</span>
                <span class="rapport-val">Flux de facturation Back-Office réels</span>
            </div>
            <div class="rapport-row">
                <span class="rapport-key">📒 SAGE</span>
                <span class="rapport-val">Écritures comptables officielles</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── SECTION 2 — MÉTHODOLOGIE ─────────────────────────────────────────────
    with r2:
        st.markdown("""
        <div class="rapport-section">
            <div class="rapport-h2">2 · Méthodologie de rapprochement</div>
            <div class="rapport-p">
                Le rapprochement s'effectue en trois étapes : agrégation par source,
                fusion sur les clés Produit et Contrat, puis calcul des écarts.
            </div>
            <div class="rapport-h2">Règles de traitement appliquées</div>
            <div class="rapport-row">
                <span class="rapport-key">Annulations BO</span>
                <span class="rapport-val">Montant × <span style="color:#f87171;">−1</span> — lignes débutant par "Annulation"</span>
            </div>
            <div class="rapport-row">
                <span class="rapport-key">Montants SAGE</span>
                <span class="rapport-val">Tous montants × <span style="color:#f87171;">−1</span> (convention crédit)</span>
            </div>
            <div class="rapport-row">
                <span class="rapport-key">Liaison SAGE → Contrat</span>
                <span class="rapport-val">Jointure sur Ref Invoice via Comptes 700 BO</span>
            </div>
            <div class="rapport-row">
                <span class="rapport-key">Code Produit</span>
                <span class="rapport-val">Extrait de la référence contrat (segment 2)</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── SECTION 3 — RÉSULTATS GLOBAUX ────────────────────────────────────────
    st.markdown('<div class="rapport-section">', unsafe_allow_html=True)
    st.markdown('<div class="rapport-h2">3 · Résultats globaux — Primes par source</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="rapport-p">Le tableau ci-dessous présente les primes totales agrégées par produit '
        'pour chacune des trois sources, ainsi que les écarts calculés. '
        'Un écart nul (0 €) signifie une concordance parfaite entre les sources.</div>',
        unsafe_allow_html=True
    )

    rows_html = ""
    for _, row in df_prod.iterrows():
        p = row['Produit']
        col_p = PROD_COLORS.get(p, '#888')
        e_sb = row['Ecart_Snap_BO']
        e_ss = row['Ecart_Snap_SAGE']
        cls_sb = "rapport-val-red" if abs(e_sb) > seuil_ecart else "rapport-val-grn"
        cls_ss = "rapport-val-red" if abs(e_ss) > seuil_ecart else "rapport-val-grn"
        hl = ' class="rapport-highlight"' if abs(e_sb) > seuil_ecart else ''
        rows_html += (
            f'<tr{hl}>'
            f'<td><span style="color:{col_p}; font-weight:700;">{p}</span></td>'
            f'<td>{fmt_eur(row["Prime_Snapshot"])}</td>'
            f'<td>{fmt_eur(row["Prime_BO"])}</td>'
            f'<td>{fmt_eur(row["Prime_SAGE"])}</td>'
            f'<td><span class="{cls_sb}">{fmt_eur(e_sb)}</span></td>'
            f'<td><span class="{cls_ss}">{fmt_eur(e_ss)}</span></td>'
            f'</tr>'
        )

    st.markdown(
        '<table class="rapport-table">'
        '<thead><tr>'
        '<th>Produit</th><th>Prime Snapshot</th><th>Prime BO</th><th>Prime SAGE</th>'
        '<th>Écart Snap/BO</th><th>Écart Snap/SAGE</th>'
        '</tr></thead>'
        f'<tbody>{rows_html}</tbody>'
        '</table>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SECTION 4 — ANALYSE DES ÉCARTS ───────────────────────────────────────
    r3, r4 = st.columns(2, gap="medium")

    with r3:
        ecart_sb_abs = abs(total_ecart_sb)
        ecart_ss_abs = abs(total_ecart_ss)
        interp_sb = "concordance parfaite" if ecart_sb_abs < 1 else \
                    "écart faible, à surveiller" if ecart_sb_abs < seuil_ecart else \
                    "écart significatif — investigation requise"
        interp_ss = "concordance parfaite" if ecart_ss_abs < 1 else \
                    "écart faible, à surveiller" if ecart_ss_abs < seuil_ecart else \
                    "écart significatif — investigation requise"
        col_isb = "#34d399" if ecart_sb_abs < seuil_ecart else "#f87171"
        col_iss = "#34d399" if ecart_ss_abs < seuil_ecart else "#f87171"

        st.markdown(
            '<div class="rapport-section">'
            '<div class="rapport-h2">4 · Analyse des écarts globaux</div>'
            '<div class="rapport-p">Interprétation des écarts calculés entre les trois sources '
            f'sur le périmètre de {len(prod_filter)} produit(s) sélectionné(s).</div>'
            '<div class="rapport-row">'
            '<span class="rapport-key">Snapshot vs BO</span>'
            f'<span><span class="rapport-val">{fmt_eur(total_ecart_sb)}</span> — '
            f'<span style="color:{col_isb}; font-size:0.75rem;">{interp_sb}</span></span>'
            '</div>'
            '<div class="rapport-row">'
            '<span class="rapport-key">Snapshot vs SAGE</span>'
            f'<span><span class="rapport-val">{fmt_eur(total_ecart_ss)}</span> — '
            f'<span style="color:{col_iss}; font-size:0.75rem;">{interp_ss}</span></span>'
            '</div>'
            '<div class="rapport-row">'
            '<span class="rapport-key">Produit le plus impacté</span>'
            f'<span style="color:{PROD_COLORS.get(max_ecart_prod,"#888")}; font-family:var(--mono); font-weight:700;">'
            f'{max_ecart_prod} — {fmt_eur(max_ecart_val)}</span>'
            '</div>'
            '<div class="rapport-row">'
            '<span class="rapport-key">Nb annulations BO traitées</span>'
            f'<span class="rapport-val">{nb_annulations} ligne(s)</span>'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with r4:
        st.markdown(
            '<div class="rapport-section">'
            '<div class="rapport-h2">5 · Anomalies et alertes détectées</div>'
            f'<div class="rapport-p">Contrats présentant un écart Snapshot vs BO '
            f'supérieur au seuil de <strong style="color:#f59e0b;">{seuil_ecart} €</strong>. '
            f'Ces contrats nécessitent une vérification comptable approfondie.</div>',
            unsafe_allow_html=True
        )
        if nb_alertes == 0:
            st.markdown(
                '<div style="background:rgba(16,185,129,0.08); border:1px solid rgba(16,185,129,0.2); '
                'border-radius:8px; padding:0.8rem 1rem; color:#34d399; font-size:0.83rem;">'
                '✓ Aucune anomalie détectée — tous les écarts sont dans la tolérance.</div>'
                '</div>',
                unsafe_allow_html=True
            )
        else:
            top_al = alertes.head(5)
            al_rows = ""
            for _, row in top_al.iterrows():
                e = row['Ecart_Snap_BO']
                al_rows += (
                    f'<tr>'
                    f'<td style="font-size:0.72rem; max-width:120px; overflow:hidden; '
                    f'text-overflow:ellipsis; white-space:nowrap;">{row["Contrat"]}</td>'
                    f'<td><span style="color:{PROD_COLORS.get(row["Produit"],"#888")}; font-weight:700;">'
                    f'{row["Produit"]}</span></td>'
                    f'<td><span class="rapport-val-red">{fmt_eur(e)}</span></td>'
                    f'</tr>'
                )
            st.markdown(
                f'<div style="color:#f87171; font-size:0.8rem; margin-bottom:0.5rem;">'
                f'⚠ {nb_alertes} contrat(s) en alerte — top 5 :</div>'
                '<table class="rapport-table"><thead><tr>'
                '<th>Contrat</th><th>Produit</th><th>Écart Snap/BO</th>'
                f'</tr></thead><tbody>{al_rows}</tbody></table>'
                '</div>',
                unsafe_allow_html=True
            )

    # ── SECTION 6 — RECOMMANDATIONS ──────────────────────────────────────────
    recos = [
        ("Vérifier les annulations BO",
         f"Les {nb_annulations} ligne(s) d'annulation détectées ont été passées en négatif. "
         "Confirmez avec l'équipe BO que ces annulations sont bien justifiées et soldées en comptabilité."),
        ("Réconcilier les écarts Snapshot/BO",
         f"L'écart global de {fmt_eur(abs(total_ecart_sb))} entre le Snapshot et les Comptes 700 BO "
         "doit être justifié par des éléments de timing (primes à recevoir, régularisations) "
         "ou fait l'objet d'une écriture corrective."),
        ("Contrôler les montants SAGE",
         f"L'écart de {fmt_eur(abs(total_ecart_ss))} entre le Snapshot et SAGE suggère un possible "
         "décalage entre les dates d'émission et les dates de comptabilisation. "
         "Vérifier les cut-offs de fin de période."),
        ("Investiguer les contrats en alerte",
         f"Les {nb_alertes} contrat(s) dépassant le seuil de {seuil_ecart} € doivent faire l'objet "
         "d'une revue individuelle : vérifier les références, les montants et les dates de traitement."),
        ("Archiver ce rapport",
         "Ce rapport doit être conservé dans le dossier de clôture de la période analysée "
         "et mis à disposition de l'auditeur externe le cas échéant."),
    ]

    recos_html = "".join(
        f'<div class="recom-item">'
        f'  <div class="recom-num">{i+1}</div>'
        f'  <div>'
        f'    <div style="color:#f1f5f9; font-weight:600; font-size:0.84rem; margin-bottom:2px;">{title}</div>'
        f'    <div style="color:#8ba3c7; font-size:0.8rem; line-height:1.6;">{body}</div>'
        f'  </div>'
        f'</div>'
        for i, (title, body) in enumerate(recos)
    )

    st.markdown(
        '<div class="rapport-section">'
        '<div class="rapport-h2">6 · Recommandations pour le comptable</div>'
        + recos_html +
        '</div>',
        unsafe_allow_html=True
    )

    # ── TÉLÉCHARGEMENT ────────────────────────────────────────────────────────
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

    rapport_txt = f"""RAPPORT DE RAPPROCHEMENT COMPTABLE
Établi le {date_rapport}
{'='*60}

PÉRIMÈTRE
- Produits analysés : {', '.join(prod_filter)}
- Contrats          : {nb_contrats}
- Sources           : Snapshot · Comptes 700 BO · SAGE
- Seuil d'alerte    : {seuil_ecart} €

{'='*60}
RÉSULTATS GLOBAUX
{'='*60}

Prime Snapshot  : {fmt_eur(total_snap)}
Prime BO        : {fmt_eur(total_bo)}  (écart vs Snapshot : {fmt_eur(total_ecart_sb)})
Prime SAGE      : {fmt_eur(total_sage)}  (écart vs Snapshot : {fmt_eur(total_ecart_ss)})
Annulations BO  : {nb_annulations} ligne(s) traitée(s) (× −1)

{'='*60}
RÉSULTATS PAR PRODUIT
{'='*60}
{'Produit':<8} {'Snapshot':>14} {'BO':>14} {'SAGE':>14} {'Éc Snap/BO':>14} {'Éc Snap/SAGE':>14}
{'-'*80}
""" + "\n".join(
        f"{row['Produit']:<8} {fmt_eur(row['Prime_Snapshot']):>14} {fmt_eur(row['Prime_BO']):>14} "
        f"{fmt_eur(row['Prime_SAGE']):>14} {fmt_eur(row['Ecart_Snap_BO']):>14} {fmt_eur(row['Ecart_Snap_SAGE']):>14}"
        for _, row in df_prod.iterrows()
    ) + f"""

{'='*60}
ANOMALIES DÉTECTÉES  ({nb_alertes} contrat(s) en alerte)
{'='*60}
""" + (
        "Aucune anomalie — tous les écarts sont dans la tolérance.\n"
        if nb_alertes == 0 else
        "\n".join(
            f"  • {row['Contrat']} [{row['Produit']}] — écart Snap/BO : {fmt_eur(row['Ecart_Snap_BO'])}"
            for _, row in alertes.head(20).iterrows()
        ) + (f"\n  ... et {nb_alertes - 20} autre(s)" if nb_alertes > 20 else "") + "\n"
    ) + f"""
{'='*60}
RECOMMANDATIONS
{'='*60}
""" + "\n".join(f"{i+1}. {title}\n   {body}\n" for i, (title, body) in enumerate(recos))

    st.download_button(
        label="📄 Télécharger le rapport complet (.txt)",
        data=rapport_txt.encode('utf-8'),
        file_name=f"rapport_rapprochement_{pd.Timestamp.today().strftime('%Y%m%d')}.txt",
        mime="text/plain",
        use_container_width=True,
    )
