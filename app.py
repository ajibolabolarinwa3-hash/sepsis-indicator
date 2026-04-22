import streamlit as st


st.set_page_config(
    page_title="Sepsis Indicator",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    :root {
        --ink: #14213d;
        --muted: #5d687a;
        --line: rgba(20, 33, 61, 0.12);
        --card: rgba(255, 255, 255, 0.86);
        --card-strong: rgba(255, 255, 255, 0.96);
        --teal: #00a8a8;
        --blue: #2563eb;
        --amber: #f59e0b;
        --red: #dc2626;
        --green: #059669;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 12%, rgba(0, 168, 168, 0.18), transparent 28%),
            radial-gradient(circle at 90% 8%, rgba(37, 99, 235, 0.15), transparent 30%),
            linear-gradient(135deg, #f7fbff 0%, #eef7f5 48%, #fff7ed 100%);
        color: var(--ink);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3, p, label, span {
        letter-spacing: 0;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"],
    footer,
    #MainMenu {
        visibility: hidden;
    }

    .hero {
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 1.25rem;
        align-items: stretch;
        margin-bottom: 1.25rem;
    }

    .hero-panel,
    .signal-panel,
    .input-shell,
    .result-card,
    .guide-card {
        border: 1px solid var(--line);
        background: var(--card);
        box-shadow: 0 24px 60px rgba(20, 33, 61, 0.10);
        backdrop-filter: blur(14px);
    }

    .hero-panel {
        border-radius: 8px;
        padding: 2rem;
        overflow: hidden;
        position: relative;
    }

    .hero-panel:before {
        content: "";
        position: absolute;
        inset: 0;
        background:
            linear-gradient(90deg, rgba(0, 168, 168, 0.10) 1px, transparent 1px),
            linear-gradient(0deg, rgba(37, 99, 235, 0.08) 1px, transparent 1px);
        background-size: 32px 32px;
        mask-image: linear-gradient(110deg, black 0%, transparent 78%);
        pointer-events: none;
    }

    .hero-content {
        position: relative;
        z-index: 1;
    }

    .eyebrow {
        color: var(--teal);
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.75rem;
    }

    .hero h1 {
        color: var(--ink);
        font-size: clamp(2.2rem, 4vw, 4rem);
        line-height: 1;
        margin: 0 0 1rem;
    }

    .hero p {
        color: var(--muted);
        font-size: 1.05rem;
        line-height: 1.6;
        max-width: 620px;
        margin: 0;
    }

    .signal-panel {
        border-radius: 8px;
        padding: 1.25rem;
        display: grid;
        align-content: center;
        min-height: 260px;
        background:
            linear-gradient(145deg, rgba(20, 33, 61, 0.95), rgba(17, 94, 89, 0.92)),
            var(--ink);
        color: white;
        overflow: hidden;
        position: relative;
    }

    .pulse-ring {
        width: min(240px, 70vw);
        aspect-ratio: 1;
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 50%;
        margin: 0 auto;
        display: grid;
        place-items: center;
        position: relative;
    }

    .pulse-ring:before,
    .pulse-ring:after {
        content: "";
        position: absolute;
        border: 1px solid rgba(45, 212, 191, 0.42);
        border-radius: 50%;
    }

    .pulse-ring:before {
        inset: 24px;
    }

    .pulse-ring:after {
        inset: 50px;
        background: radial-gradient(circle, rgba(45, 212, 191, 0.22), transparent 60%);
    }

    .pulse-core {
        z-index: 1;
        width: 82px;
        aspect-ratio: 1;
        border-radius: 50%;
        display: grid;
        place-items: center;
        background: #ffffff;
        color: var(--teal);
        font-size: 2rem;
        box-shadow: 0 0 38px rgba(45, 212, 191, 0.52);
    }

    .signal-caption {
        text-align: center;
        margin-top: 1rem;
        color: rgba(255,255,255,0.78);
        font-size: 0.95rem;
    }

    .input-shell {
        border-radius: 8px;
        padding: 1.25rem;
        margin-top: 0.5rem;
    }

    .section-label {
        color: var(--ink);
        font-size: 1rem;
        font-weight: 800;
        margin-bottom: 0.8rem;
    }

    div[data-testid="stNumberInput"] {
        background: var(--card-strong);
        border: 1px solid var(--line);
        border-radius: 8px;
        padding: 0.85rem 0.9rem 0.65rem;
        min-height: 106px;
    }

    div[data-testid="stNumberInput"] label p {
        color: var(--ink);
        font-weight: 750;
        font-size: 0.9rem;
    }

    div[data-baseweb="input"] {
        border-radius: 8px;
        border-color: rgba(20, 33, 61, 0.16);
        background: #ffffff;
    }

    .stButton > button {
        width: 100%;
        min-height: 3.25rem;
        border-radius: 8px;
        border: 0;
        background: linear-gradient(135deg, var(--ink), #0f766e);
        color: white;
        font-weight: 800;
        box-shadow: 0 16px 34px rgba(15, 118, 110, 0.22);
    }

    .stButton > button:hover {
        color: white;
        border: 0;
        filter: brightness(1.04);
        transform: translateY(-1px);
    }

    .result-card {
        border-radius: 8px;
        padding: 1.2rem;
        margin-top: 1rem;
    }

    .result-card.alert {
        border-color: rgba(220, 38, 38, 0.24);
        background: linear-gradient(135deg, rgba(254, 242, 242, 0.96), rgba(255, 251, 235, 0.94));
    }

    .result-card.clear {
        border-color: rgba(5, 150, 105, 0.24);
        background: linear-gradient(135deg, rgba(236, 253, 245, 0.96), rgba(239, 246, 255, 0.94));
    }

    .result-title {
        font-size: 1.65rem;
        line-height: 1.15;
        font-weight: 850;
        margin-bottom: 0.45rem;
    }

    .result-copy {
        color: var(--muted);
        margin-bottom: 1rem;
        line-height: 1.55;
    }

    .flag-row {
        display: flex;
        gap: 0.5rem;
        flex-wrap: wrap;
    }

    .flag {
        border-radius: 999px;
        padding: 0.4rem 0.7rem;
        background: white;
        border: 1px solid var(--line);
        color: var(--ink);
        font-size: 0.86rem;
        font-weight: 700;
    }

    .guide-card {
        border-radius: 8px;
        padding: 1rem;
        height: 100%;
    }

    .guide-card strong {
        display: block;
        color: var(--ink);
        margin-bottom: 0.3rem;
    }

    .guide-card span {
        color: var(--muted);
        font-size: 0.9rem;
        line-height: 1.45;
    }

    .footer-note {
        color: rgba(20, 33, 61, 0.62);
        text-align: center;
        font-size: 0.82rem;
        margin-top: 1.25rem;
    }

    @media (max-width: 820px) {
        .block-container {
            padding-top: 1rem;
        }

        .hero {
            grid-template-columns: 1fr;
        }

        .hero-panel {
            padding: 1.35rem;
        }

        .hero h1 {
            font-size: 2.35rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def is_out_of_range(label, value):
    checks = {
        "Heart rate": value > 0 and (value <= 50 or value >= 120),
        "Respiratory rate": value >= 25,
        "Oxygen saturation": value > 0 and value < 92,
        "Temperature": value > 0 and (value <= 35 or value >= 38.5),
        "Systolic BP": value > 0 and value <= 90,
    }
    return checks[label]


st.markdown(
    """
    <section class="hero">
        <div class="hero-panel">
            <div class="hero-content">
                <div class="eyebrow">Rapid bedside signal check</div>
                <h1>Sepsis Indicator</h1>
                <p>
                    Enter core observations to surface concerning vital-sign patterns quickly.
                    This screen is designed for clarity at a glance, not as a diagnosis.
                </p>
            </div>
        </div>
        <div class="signal-panel">
            <div class="pulse-ring">
                <div class="pulse-core">+</div>
            </div>
            <div class="signal-caption">Vitals in. Signal out.</div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)


st.markdown('<div class="input-shell">', unsafe_allow_html=True)
st.markdown('<div class="section-label">Patient observations</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    heart_rate = st.number_input("Heart rate (bpm)", min_value=0, step=1)
with col2:
    respiratory_rate = st.number_input("Respiratory rate (breaths/min)", min_value=0, step=1)
with col3:
    oxygen_saturation_rate = st.number_input("Oxygen saturation (%)", min_value=0, max_value=100, step=1)

col4, col5, col6 = st.columns(3)
with col4:
    temperature = st.number_input("Temperature (°C)", min_value=0.0, step=0.1, format="%.1f")
with col5:
    systolic_bp = st.number_input("Systolic blood pressure (mmHg)", min_value=0, step=1)
with col6:
    st.write("")
    st.write("")
    check_risk = st.button("Check Sepsis Risk", type="primary")

st.markdown("</div>", unsafe_allow_html=True)


values = {
    "Heart rate": heart_rate,
    "Respiratory rate": respiratory_rate,
    "Oxygen saturation": oxygen_saturation_rate,
    "Temperature": temperature,
    "Systolic BP": systolic_bp,
}

triggered_flags = [label for label, value in values.items() if is_out_of_range(label, value)]

guide1, guide2, guide3 = st.columns(3)
with guide1:
    st.markdown(
        """
        <div class="guide-card">
            <strong>Perfusion</strong>
            <span>Watch low systolic pressure alongside fast breathing or low oxygen.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with guide2:
    st.markdown(
        """
        <div class="guide-card">
            <strong>Respiration</strong>
            <span>Raised respiratory rate and reduced oxygen saturation are treated as priority signals.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with guide3:
    st.markdown(
        """
        <div class="guide-card">
            <strong>Temperature</strong>
            <span>Very low or raised temperature can strengthen the concern pattern.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if check_risk:
    if triggered_flags:
        flags_html = "".join(f'<span class="flag">{flag}</span>' for flag in triggered_flags)
        st.markdown(
            f"""
            <div class="result-card alert">
                <div class="result-title">Possible Sepsis</div>
                <div class="result-copy">
                    {len(triggered_flags)} concerning observation(s) detected. Escalate for clinical review
                    and follow your local sepsis pathway.
                </div>
                <div class="flag-row">{flags_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="result-card clear">
                <div class="result-title">Sepsis Unlikely</div>
                <div class="result-copy">
                    No concerning vital-sign thresholds were triggered by the values entered.
                    Continue routine monitoring and use clinical judgement.
                </div>
                <div class="flag-row"><span class="flag">No flags detected</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )


st.markdown(
    '<div class="footer-note">Created by JB · Decision support only</div>',
    unsafe_allow_html=True,
)
