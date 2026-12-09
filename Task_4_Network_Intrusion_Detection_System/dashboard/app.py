import sys
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from streamlit_autorefresh import st_autorefresh
from ids_parser import load_alerts
from response.incident_response import (
    recommend_response,
    log_new_alerts,
    update_incident_status,
)

st.set_page_config(
    page_title="ITACHI NIDS | SOC Console",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

INCIDENT_LOG = PROJECT_ROOT / "data" / "incidents.jsonl"

# ------------------------- DESIGN -------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&display=swap');
    :root {
      --bg:#080e19; --panel:#101b2c; --panel2:#14243a; --line:rgba(151,181,216,.15);
      --text:#eaf2fc; --muted:#8fa5c0; --cyan:#35d7e8; --blue:#6897ff;
      --green:#43d6a3; --amber:#ffbd66; --red:#ff6b81; --purple:#b49aff;
    }
    html, body, [class*="css"] {font-family:'Inter',sans-serif;}
    .stApp {
      background:radial-gradient(ellipse at 8% 0%,rgba(38,101,155,.19),transparent 34%),
      radial-gradient(ellipse at 95% 5%,rgba(25,180,190,.09),transparent 27%),var(--bg);
      color:var(--text);
    }
    [data-testid="stHeader"]{background:rgba(8,14,25,.88);}
    [data-testid="stSidebar"]{background:linear-gradient(180deg,#0d192a,#091321);border-right:1px solid var(--line);}
    [data-testid="stSidebar"] *{color:var(--text);}
    .block-container{max-width:1800px;padding-top:1.35rem;padding-bottom:3rem;}
    h1,h2,h3{color:var(--text)!important;letter-spacing:-.035em;}
    h1{font-weight:800!important;}
    p,label,.stCaption{color:var(--muted);}
    [data-testid="stMetric"]{
      background:linear-gradient(145deg,rgba(20,36,58,.98),rgba(13,25,42,.98));
      border:1px solid var(--line);border-radius:14px;padding:16px 18px;min-height:108px;
      box-shadow:0 8px 26px rgba(0,0,0,.16);
    }
    [data-testid="stMetricLabel"]{color:#9db2cc!important;font-size:.8rem;font-weight:600;}
    [data-testid="stMetricValue"]{color:#f1f7ff!important;font-weight:800;}
    [data-testid="stMetricDelta"]{font-size:.74rem;}
    div[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:12px;overflow:hidden;}
    .stButton>button,.stDownloadButton>button{
      border:1px solid rgba(53,215,232,.35);background:linear-gradient(110deg,rgba(53,215,232,.15),rgba(104,151,255,.13));
      color:#eafaff;border-radius:9px;font-weight:650;transition:.2s ease;
    }
    .stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--cyan);color:white;box-shadow:0 0 18px rgba(53,215,232,.13);}
    input,textarea,[data-baseweb="select"]>div{background:#111f33!important;border-color:var(--line)!important;border-radius:9px!important;}
    hr{border-color:var(--line);margin:1.35rem 0;}
    .hero{
      display:flex;justify-content:space-between;align-items:center;gap:18px;padding:22px 26px;margin-bottom:18px;
      border:1px solid rgba(53,215,232,.23);border-radius:17px;
      background:linear-gradient(110deg,rgba(20,45,70,.98),rgba(14,27,47,.97) 58%,rgba(14,43,55,.94));
      box-shadow:0 12px 36px rgba(0,0,0,.2);
    }
    .hero-title{font-size:1.9rem;font-weight:800;color:#f4f9ff;letter-spacing:-.05em;line-height:1.1;}
    .hero-sub{margin-top:7px;color:#9bb4ce;font-size:.73rem;letter-spacing:.16em;font-weight:600;}
    .hero-right{text-align:right;}
    .live-pill{display:inline-flex;align-items:center;gap:8px;padding:8px 12px;border-radius:99px;
      border:1px solid rgba(67,214,163,.3);background:rgba(67,214,163,.08);color:#7be9c1;font-size:.72rem;font-weight:700;}
    .dot{width:7px;height:7px;border-radius:50%;background:#43d6a3;box-shadow:0 0 9px #43d6a3;}
    .kicker{font-family:'DM Mono',monospace;color:var(--cyan);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:5px;}
    .section-title{font-size:1.18rem;font-weight:750;color:#eaf2fc;margin-bottom:8px;}
    .subtle{color:#8298b4;font-size:.78rem;}
    .info-strip{border:1px solid rgba(53,215,232,.18);background:rgba(53,215,232,.06);padding:11px 14px;border-radius:10px;color:#bceff4;margin:8px 0 16px;}
    .mini-card{background:linear-gradient(145deg,#14243a,#0e1a2b);border:1px solid var(--line);border-radius:12px;padding:14px 16px;}
    .mini-label{font-size:.72rem;color:#91a8c4;}
    .mini-value{font-size:1.35rem;color:#f0f6ff;font-weight:800;margin-top:5px;}
    .stTabs [data-baseweb="tab-list"]{gap:8px;border-bottom:1px solid var(--line);}
    .stTabs [data-baseweb="tab"]{background:transparent;border-radius:8px 8px 0 0;color:#9db2cc;padding:10px 16px;}
    .stTabs [aria-selected="true"]{color:#50dce9!important;border-bottom:2px solid #35d7e8!important;}
    .stAlert{border-radius:10px;}
    @media(max-width:800px){.hero{padding:18px}.hero-title{font-size:1.5rem}.hero-right{display:none;}}
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------- HELPERS -------------------------
def section(kicker, title, description=None):
    st.markdown(
        f'<div class="kicker">{kicker}</div><div class="section-title">{title}</div>',
        unsafe_allow_html=True,
    )
    if description:
        st.caption(description)


def load_incidents():
    rows = []
    if not INCIDENT_LOG.exists():
        return pd.DataFrame()
    try:
        with INCIDENT_LOG.open("r", encoding="utf-8") as handle:
            for line in handle:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    except OSError:
        return pd.DataFrame()
    return pd.DataFrame(rows)


def plot_style(fig, height=330):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#b8c9dc", size=11),
        margin=dict(l=18, r=18, t=52, b=22),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#b8c9dc")),
    )
    fig.update_xaxes(gridcolor="rgba(148,180,214,.09)", linecolor="rgba(148,180,214,.12)")
    fig.update_yaxes(gridcolor="rgba(148,180,214,.09)", linecolor="rgba(148,180,214,.12)")
    return fig


def safe_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


# ------------------------- SIDEBAR -------------------------
st.sidebar.markdown("## 🛡️ ITACHI NIDS")
st.sidebar.caption("SECURITY OPERATIONS CONSOLE")
st.sidebar.divider()
refresh_seconds = st.sidebar.slider("Auto-refresh interval", 5, 60, 10, 5, format="%d sec")
st_autorefresh(interval=refresh_seconds * 1000, key="itachi_refresh")
if st.sidebar.button("↻ Refresh now", use_container_width=True):
    st.rerun()
st.sidebar.divider()
st.sidebar.markdown("**SENSOR CONFIGURATION**")
st.sidebar.markdown(
    '<div class="subtle">Engine · Suricata 8<br>Source · EVE JSON<br>Interface · eth0<br>Mode · Detection / alerting</div>',
    unsafe_allow_html=True,
)
st.sidebar.divider()
st.sidebar.caption("ITACHI NIDS · AUTHORIZED LAB USE")

# ------------------------- HEADER -------------------------
st.markdown(
    """
    <div class="hero">
      <div><div class="hero-title">🛡️ ITACHI NIDS</div>
      <div class="hero-sub">NETWORK INTRUSION DETECTION · SECURITY OPERATIONS</div></div>
      <div class="hero-right"><span class="live-pill"><span class="dot"></span> DASHBOARD ACTIVE</span>
      <div class="subtle" style="margin-top:7px">Live data refresh enabled</div></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ------------------------- LOAD DATA -------------------------
df = load_alerts()
if df.empty:
    st.warning("No Suricata alert events found. Start Suricata and generate authorized test traffic.")
    st.stop()

for col in ["timestamp", "source_ip", "destination_ip", "protocol", "signature",
            "signature_id", "severity", "action", "source_port", "destination_port",
            "app_proto", "category", "flow_id"]:
    if col not in df.columns:
        df[col] = None

new_incidents = log_new_alerts(df.to_dict(orient="records"))
if new_incidents:
    st.markdown(
        f'<div class="info-strip">✓ {len(new_incidents)} new incident(s) added to the incident register.</div>',
        unsafe_allow_html=True,
    )

df["severity"] = pd.to_numeric(df["severity"], errors="coerce").fillna(0).astype(int)
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df["severity_label"] = df["severity"].map({1: "High", 2: "Medium", 3: "Low"}).fillna("Unknown")
for col in ["source_ip", "destination_ip", "protocol", "signature", "action", "app_proto"]:
    df[col] = df[col].fillna("Unknown").astype(str)
df["source_port"] = pd.to_numeric(df["source_port"], errors="coerce")
df["destination_port"] = pd.to_numeric(df["destination_port"], errors="coerce")

total = len(df)
sources = df["source_ip"].nunique()
protocols = df["protocol"].nunique()
high = int((df["severity"] == 1).sum())
medium = int((df["severity"] == 2).sum())
low = int((df["severity"] == 3).sum())
latest = df["timestamp"].max()
latest_text = latest.strftime("%d %b %Y · %H:%M:%S") if pd.notna(latest) else "Not available"

# ------------------------- TABS -------------------------
tab_overview, tab_alerts, tab_incidents, tab_reports = st.tabs(
    ["◈  Overview", "⌕  Alert Explorer", "⚑  Incident Center", "▤  Reports & Diagnostics"]
)

# ========================= OVERVIEW =========================
with tab_overview:
    section("01 / LIVE TELEMETRY", "Security Overview", "Current event volume and observed network activity.")
    a, b, c, d = st.columns(4)
    a.metric("Total alert events", f"{total:,}")
    b.metric("Unique source IPs", f"{sources:,}")
    c.metric("Protocols observed", f"{protocols:,}")
    d.metric("High severity", f"{high:,}")

    st.markdown("")
    x, y, z = st.columns(3)
    x.metric("HIGH · SEV 1", f"{high:,}")
    y.metric("MEDIUM · SEV 2", f"{medium:,}")
    z.metric("LOW · SEV 3", f"{low:,}")

    st.markdown("")
    st.markdown(f'<div class="subtle">Latest event timestamp: <b>{latest_text}</b> · Counts reflect alert events in the current EVE log.</div>', unsafe_allow_html=True)
    st.divider()

    section("02 / THREAT ANALYTICS", "Detection Analytics", "Compare alert severity, protocol mix and event activity.")
    col1, col2 = st.columns(2)
    with col1:
        sev = df.groupby("severity_label").size().reindex(["High", "Medium", "Low", "Unknown"], fill_value=0).reset_index(name="events")
        fig = px.bar(sev, x="severity_label", y="events", color="severity_label",
                     color_discrete_map={"High":"#ff6b81","Medium":"#ffbd66","Low":"#35d7e8","Unknown":"#8fa5c0"},
                     title="Alert volume by severity", labels={"severity_label":"Severity","events":"Events"})
        fig.update_layout(showlegend=False)
        fig.update_traces(marker_line_width=0, marker_cornerradius=6)
        st.plotly_chart(plot_style(fig), use_container_width=True)
    with col2:
        proto = df.groupby("protocol").size().reset_index(name="events")
        fig = px.pie(proto, names="protocol", values="events", hole=.68, title="Protocol distribution",
                     color_discrete_sequence=["#35d7e8","#6897ff","#43d6a3","#ffbd66","#b49aff"])
        fig.update_traces(textposition="inside", textinfo="percent+label",
                          marker=dict(line=dict(color="#0b1422", width=3)))
        st.plotly_chart(plot_style(fig), use_container_width=True)

    # Alert timeline grouped into one-minute buckets.
    timeline = df.dropna(subset=["timestamp"]).groupby(pd.Grouper(key="timestamp", freq="1min")).size().reset_index(name="events")
    if not timeline.empty:
        fig = px.area(timeline, x="timestamp", y="events", title="Alert activity timeline")
        fig.update_traces(line=dict(color="#35d7e8", width=2), fillcolor="rgba(53,215,232,.13)")
        st.plotly_chart(plot_style(fig, 290), use_container_width=True)

    st.divider()
    section("03 / NETWORK ENTITIES", "Top Network Sources & Destinations")
    p, q = st.columns(2)
    with p:
        st.markdown("**Top source IP addresses**")
        top_src = df.groupby("source_ip").size().reset_index(name="events").sort_values("events", ascending=False).head(8)
        st.dataframe(top_src, use_container_width=True, hide_index=True)
    with q:
        st.markdown("**Top destination IP addresses**")
        top_dst = df.groupby("destination_ip").size().reset_index(name="events").sort_values("events", ascending=False).head(8)
        st.dataframe(top_dst, use_container_width=True, hide_index=True)

# ========================= ALERT EXPLORER =========================
with tab_alerts:
    section("04 / EVENT INVESTIGATION", "Alert Explorer", "Filter, search and inspect the alert records generated by Suricata.")
    f1, f2, f3 = st.columns([2, 1, 1])
    with f1:
        query = st.text_input("Search IP, signature or protocol", placeholder="Search alert records...")
    with f2:
        severity_choices = sorted(df["severity_label"].unique().tolist())
        severity_filter = st.multiselect("Severity", severity_choices, default=severity_choices)
    with f3:
        protocol_choices = sorted(df["protocol"].unique().tolist())
        protocol_filter = st.multiselect("Protocol", protocol_choices, default=protocol_choices)

    # Optional time window, based on timestamps present in the log.
    valid_times = df["timestamp"].dropna()
    if not valid_times.empty:
        min_date = valid_times.min().date()
        max_date = valid_times.max().date()
        date_range = st.date_input("Event date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    else:
        date_range = None

    view = df[df["severity_label"].isin(severity_filter) & df["protocol"].isin(protocol_filter)].copy()
    if query:
        mask = (
            view["source_ip"].str.contains(query, case=False, na=False)
            | view["destination_ip"].str.contains(query, case=False, na=False)
            | view["signature"].str.contains(query, case=False, na=False)
            | view["protocol"].str.contains(query, case=False, na=False)
        )
        view = view[mask]
if date_range and isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date = date_range[0]
    end_date = date_range[1]

    event_dates = view["timestamp"].dt.date

    view = view[
        (event_dates >= start_date)
        & (event_dates <= end_date)
    ]
    st.metric("Matching events", f"{len(view):,}")
    display_cols = ["timestamp", "source_ip", "source_port", "destination_ip", "destination_port",
                    "protocol", "app_proto", "signature", "signature_id", "severity_label", "action"]
    display_cols = [col for col in display_cols if col in view.columns]
    st.dataframe(view[display_cols].sort_values("timestamp", ascending=False),
                 use_container_width=True, hide_index=True)

    st.markdown("**Alert signature frequency**")
    sig_counts = view.groupby("signature").size().reset_index(name="events").sort_values("events", ascending=False).head(10)
    if not sig_counts.empty:
        fig = px.bar(sig_counts, x="events", y="signature", orientation="h", title="Top alert signatures",
                     labels={"events":"Events","signature":"Signature"})
        fig.update_layout(yaxis={"categoryorder":"total ascending"})
        st.plotly_chart(plot_style(fig, 350), use_container_width=True)
    else:
        st.info("No alerts match the selected filters.")

# ========================= INCIDENT CENTER =========================
with tab_incidents:
    section("05 / CASE MANAGEMENT", "Incident Response Center", "Review recommendations and manage the investigation lifecycle.")
    recommendations = df.apply(lambda row: recommend_response(row.to_dict()), axis=1)
    response_df = df.copy()
    response_df["priority"] = recommendations.apply(lambda item: item["priority"])
    response_df["recommendation"] = recommendations.apply(lambda item: item["recommendation"])

    r1, r2, r3 = st.columns(3)
    r1.metric("High priority guidance", int((response_df["priority"] == "High").sum()))
    r2.metric("Medium priority guidance", int((response_df["priority"] == "Medium").sum()))
    r3.metric("Low priority guidance", int((response_df["priority"] == "Low").sum()))

    st.markdown("**Response recommendations**")
    recommendation_view = response_df[["timestamp","source_ip","destination_ip","signature","priority","recommendation"]].sort_values("timestamp", ascending=False)
    st.dataframe(recommendation_view, use_container_width=True, hide_index=True)
    st.warning("Recommendations are advisory. The current rules use alert actions; this application does not automatically block traffic.")

    st.divider()
    st.markdown("**Recorded incident register**")
    incidents = load_incidents()
    if incidents.empty:
        st.info("No incident records have been stored yet.")
    else:
        if "alert_key" not in incidents.columns:
            incidents["alert_key"] = None
        if "status" not in incidents.columns:
            incidents["status"] = "Open"
        incidents["status"] = incidents["status"].fillna("Open")
        o = int((incidents["status"] == "Open").sum())
        i = int((incidents["status"] == "Investigating").sum())
        r = int((incidents["status"] == "Resolved").sum())
        c1, c2, c3 = st.columns(3)
        c1.metric("Open", o)
        c2.metric("Investigating", i)
        c3.metric("Resolved", r)

        manageable = incidents[incidents["alert_key"].notna() & (incidents["alert_key"] != "")].copy().reset_index(drop=True)
        if manageable.empty:
            st.info("No incidents currently have update identifiers.")
        else:
            selected = st.selectbox(
                "Choose incident",
                options=list(range(len(manageable))),
                format_func=lambda idx: f'{manageable.loc[idx, "signature"]} · {manageable.loc[idx, "source_ip"]} · {manageable.loc[idx, "status"]}',
            )
            selected_incident = manageable.loc[selected]
            statuses = ["Open", "Investigating", "Resolved"]
            current = selected_incident["status"] if selected_incident["status"] in statuses else "Open"
            new_status = st.selectbox("Set status", statuses, index=statuses.index(current))
            if st.button("Save incident status"):
                if update_incident_status(selected_incident["alert_key"], new_status):
                    st.success("Incident status saved.")
                    st.rerun()
                else:
                    st.error("Unable to update this incident.")

        sort_field = "recorded_at" if "recorded_at" in incidents.columns else incidents.columns[0]
        st.dataframe(incidents.sort_values(sort_field, ascending=False), use_container_width=True, hide_index=True)

# ========================= REPORTS / DIAGNOSTICS =========================
with tab_reports:
    section("06 / REPORTING", "Reports & Diagnostics", "Export the currently loaded events and review sensor log metadata.")
    st.markdown("**Event data summary**")
    summary = pd.DataFrame([
        {"Metric":"Total alert events","Value":total},
        {"Metric":"Unique source IPs","Value":sources},
        {"Metric":"Unique destination IPs","Value":df["destination_ip"].nunique()},
        {"Metric":"Observed protocols","Value":protocols},
        {"Metric":"Latest event","Value":latest_text},
        {"Metric":"Source file","Value":"/var/log/suricata/eve.json"},
    ])
    st.dataframe(summary, use_container_width=True, hide_index=True)

    st.markdown("**Export alert data**")
    csv_bytes = df.sort_values("timestamp", ascending=False).to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Download all alert events (CSV)", csv_bytes,
                       file_name="ITACHI_NIDS_All_Alerts.csv", mime="text/csv")

    incidents = load_incidents()
    if not incidents.empty:
        incident_csv = incidents.to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Download incident register (CSV)", incident_csv,
                           file_name="ITACHI_NIDS_Incident_Register.csv", mime="text/csv")

    st.divider()
    st.markdown("**Detection rule reference**")
    rules = pd.DataFrame([
        {"Rule":"ICMP Echo Request","SID":1000001,"Purpose":"Detect ICMP echo requests"},
        {"Rule":"TCP SYN","SID":1000002,"Purpose":"Detect TCP SYN connection attempts (source threshold: 1 per 10 seconds)"},
        {"Rule":"DNS Query","SID":1000003,"Purpose":"Detect UDP traffic to destination port 53"},
    ])
    st.dataframe(rules, use_container_width=True, hide_index=True)

# ------------------------- FOOTER -------------------------
st.divider()
st.markdown(
    '<div style="text-align:center;padding:10px 0;color:#7187a3;font-size:.75rem;">'
    '<b style="color:#b8c9dc;letter-spacing:.08em;">🛡️ ITACHI NIDS</b><br>'
    'Suricata · Python · Streamlit · Authorized laboratory monitoring<br>'
    'Detection and incident review only — no automatic traffic blocking.'
    '</div>',
    unsafe_allow_html=True,
)
