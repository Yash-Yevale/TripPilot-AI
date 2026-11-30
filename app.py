import streamlit as st

from agent.travel_agent import run_travel_agent


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TripPilot",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.html(
    """
<style>

/* =====================================================
   GLOBAL
   ===================================================== */

.stApp {
    background:
        radial-gradient(
            circle at top right,
            rgba(59, 130, 246, 0.10),
            transparent 32%
        ),
        linear-gradient(
            180deg,
            #f8fbff 0%,
            #eef5ff 100%
        );
}

.main .block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

#MainMenu {
    visibility: hidden;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}


/* =====================================================
   BRAND
   ===================================================== */

.brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 24px;
}

.brand-icon {
    width: 32px;
    height: 32px;
    border-radius: 9px;

    background:
        linear-gradient(
            135deg,
            #2563eb,
            #1d4ed8
        );

    display: flex;
    align-items: center;
    justify-content: center;

    color: #ffffff !important;
    font-size: 16px;

    box-shadow:
        0 6px 16px rgba(37, 99, 235, 0.25);
}

.brand-name {
    font-size: 1.05rem;
    font-weight: 800;
    color: #0f172a !important;
    letter-spacing: -0.3px;
}


/* =====================================================
   HERO
   ===================================================== */

.hero {
    position: relative;
    overflow: hidden;

    padding: 42px 46px;

    border-radius: 24px;
    margin-bottom: 30px;

    background:
        radial-gradient(
            circle at 88% 25%,
            rgba(59, 130, 246, 0.55),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #071735 0%,
            #0d2557 48%,
            #2563eb 100%
        );

    color: #ffffff !important;

    box-shadow:
        0 18px 45px rgba(15, 23, 42, 0.18);
}

.hero::after {
    content: "✈";
    position: absolute;

    right: 45px;
    bottom: 5px;

    font-size: 82px;

    color: #ffffff !important;
    opacity: 0.10;

    transform: rotate(-8deg);
}

.hero-badge {
    display: inline-flex;
    align-items: center;

    padding: 7px 13px;

    border-radius: 999px;

    background: rgba(255,255,255,0.12);

    border: 1px solid rgba(255,255,255,0.18);

    font-size: 0.72rem;
    font-weight: 700;

    color: #ffffff !important;

    letter-spacing: 0.8px;
    text-transform: uppercase;

    margin-bottom: 18px;
}

.hero-title {
    font-size: 2.8rem;
    line-height: 1.1;

    font-weight: 850;

    letter-spacing: -1.4px;

    margin: 0 0 10px 0;

    color: #ffffff !important;
}

.hero-title span {
    color: #93c5fd !important;
}

.hero-description {
    max-width: 690px;

    font-size: 1rem;
    line-height: 1.65;

    color: rgba(255,255,255,0.84) !important;

    margin: 0;
}


/* =====================================================
   SECTION HEADER
   ===================================================== */

.section-header {
    margin-top: 30px;
    margin-bottom: 16px;
}

.section-title {
    font-size: 1.25rem;
    font-weight: 800;

    color: #0f172a !important;

    margin: 0;

    letter-spacing: -0.4px;
}

.section-subtitle {
    margin-top: 5px;

    color: #64748b !important;

    font-size: 0.82rem;
}


/* =====================================================
   FEATURE CARDS
   ===================================================== */

.feature-card {
    min-height: 165px;

    padding: 22px;

    border-radius: 18px;

    background: rgba(255,255,255,0.98);

    border: 1px solid #dbe5f2;

    box-shadow:
        0 6px 20px rgba(15, 23, 42, 0.05);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-3px);

    box-shadow:
        0 12px 28px rgba(15, 23, 42, 0.09);
}

.feature-icon {
    width: 38px;
    height: 38px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 11px;

    background: #eff6ff;

    font-size: 18px;

    margin-bottom: 14px;
}

.feature-title {
    font-size: 0.92rem;

    font-weight: 800;

    color: #0f172a !important;

    margin-bottom: 7px;
}

.feature-description {
    font-size: 0.75rem;

    line-height: 1.55;

    color: #64748b !important;

    margin: 0;
}


/* =====================================================
   PLANNER CARD
   ===================================================== */

.planner-card {
    margin-top: 28px;

    padding: 28px;

    border-radius: 20px;

    background: rgba(255,255,255,0.98);

    border: 1px solid #dbe5f2;

    box-shadow:
        0 8px 28px rgba(15, 23, 42, 0.06);
}

.planner-title {
    font-size: 1.2rem;

    font-weight: 800;

    color: #0f172a !important;

    margin-bottom: 5px;
}

.planner-description {
    color: #64748b !important;

    font-size: 0.82rem;

    margin: 0;
}


/* =====================================================
   STREAMLIT WIDGET LABELS
   ===================================================== */

[data-testid="stWidgetLabel"] p,
.stTextInput label p,
.stNumberInput label p,
.stSelectbox label p {
    color: #334155 !important;

    -webkit-text-fill-color: #334155 !important;

    font-weight: 650 !important;

    font-size: 0.82rem !important;
}


/* =====================================================
   TEXT INPUTS
   ===================================================== */

[data-testid="stTextInput"] input {
    background: #ffffff !important;

    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;

    border: 1px solid #cbd5e1 !important;

    border-radius: 11px !important;

    min-height: 44px !important;

    font-size: 0.9rem !important;

    font-weight: 500 !important;
}

[data-testid="stTextInput"] input::placeholder {
    color: #94a3b8 !important;

    -webkit-text-fill-color: #94a3b8 !important;

    opacity: 1 !important;
}

[data-testid="stTextInput"] input:focus {
    border-color: #2563eb !important;

    box-shadow:
        0 0 0 3px rgba(37,99,235,0.12) !important;
}


/* =====================================================
   NUMBER INPUTS
   ===================================================== */

[data-testid="stNumberInput"] {
    color: #0f172a !important;
}

[data-testid="stNumberInput"] input {
    background: #ffffff !important;

    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;

    font-size: 0.9rem !important;

    font-weight: 600 !important;
}

[data-testid="stNumberInput"] button {
    color: #334155 !important;

    background: #f8fafc !important;

    border-color: #cbd5e1 !important;
}

[data-testid="stNumberInput"] button:hover {
    color: #2563eb !important;

    background: #eff6ff !important;
}


/* =====================================================
   SELECT BOX
   ===================================================== */

[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background: #ffffff !important;

    color: #0f172a !important;

    border-radius: 11px !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;
}

[data-testid="stSelectbox"] input {
    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;
}


/* =====================================================
   SELECTBOX POPUP
   ===================================================== */

div[data-baseweb="popover"] {
    background: #ffffff !important;
}

div[data-baseweb="menu"] {
    background: #ffffff !important;
}

div[data-baseweb="menu"] div {
    color: #0f172a !important;
}

div[data-baseweb="menu"] div:hover {
    background: #eff6ff !important;
}


/* =====================================================
   PLAN BUTTON
   ===================================================== */

.stButton {
    margin-top: 12px;
}

.stButton > button {
    min-height: 46px;

    padding: 0 24px;

    border-radius: 12px;

    border: none !important;

    background:
        linear-gradient(
            135deg,
            #2563eb,
            #1d4ed8
        ) !important;

    color: #ffffff !important;

    font-size: 0.88rem !important;

    font-weight: 750 !important;

    box-shadow:
        0 8px 20px rgba(37,99,235,0.24);

    transition:
        transform 0.15s ease,
        box-shadow 0.15s ease;
}

.stButton > button p {
    color: #ffffff !important;

    -webkit-text-fill-color: #ffffff !important;
}

.stButton > button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 12px 26px rgba(37,99,235,0.32);
}

.stButton > button:active {
    transform: translateY(0);
}


/* =====================================================
   SUCCESS MESSAGE
   ===================================================== */

div[data-testid="stAlert"] {
    border-radius: 12px !important;

    border: 1px solid #bbf7d0 !important;

    background: #ecfdf5 !important;
}

div[data-testid="stAlert"] p {
    color: #166534 !important;

    -webkit-text-fill-color: #166534 !important;
}


/* =====================================================
   RESULT HEADER
   ===================================================== */

.result-header {
    margin-top: 28px;

    padding: 22px 24px;

    border-radius: 17px;

    background:
        linear-gradient(
            135deg,
            #ffffff,
            #f8fbff
        );

    border: 1px solid #bfdbfe;

    box-shadow:
        0 7px 24px rgba(37,99,235,0.06);
}

.result-title {
    font-size: 1.15rem;

    font-weight: 800;

    color: #0f172a !important;

    margin-bottom: 5px;
}

.result-description {
    font-size: 0.78rem;

    color: #64748b !important;

    margin: 0;
}


/* =====================================================
   TRAVEL OUTPUT CONTAINER
   ===================================================== */

.travel-output {
    margin-top: 22px;

    padding: 28px 30px;

    border-radius: 18px;

    background: #ffffff;

    border: 1px solid #dbe5f2;

    box-shadow:
        0 8px 28px rgba(15,23,42,0.06);
}


/* =====================================================
   IMPORTANT:
   STREAMLIT MARKDOWN IS NOT NESTED INSIDE
   .travel-output HTML.

   Therefore we style the Streamlit markdown
   element directly.
   ===================================================== */

div[data-testid="stMarkdownContainer"] {
    color: #334155 !important;

    -webkit-text-fill-color: #334155 !important;
}


/* =====================================================
   OUTPUT HEADINGS
   ===================================================== */

div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4,
div[data-testid="stMarkdownContainer"] h5,
div[data-testid="stMarkdownContainer"] h6 {
    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;

    opacity: 1 !important;

    font-weight: 800 !important;

    line-height: 1.3 !important;

    margin-top: 1.35rem !important;

    margin-bottom: 0.65rem !important;
}


/* =====================================================
   OUTPUT NORMAL TEXT
   ===================================================== */

div[data-testid="stMarkdownContainer"] p {
    color: #334155 !important;

    -webkit-text-fill-color: #334155 !important;

    opacity: 1 !important;

    line-height: 1.75 !important;

    font-size: 0.94rem !important;
}


/* =====================================================
   OUTPUT LISTS
   ===================================================== */

div[data-testid="stMarkdownContainer"] ul,
div[data-testid="stMarkdownContainer"] ol {
    color: #334155 !important;

    margin-top: 0.45rem !important;

    margin-bottom: 0.9rem !important;

    padding-left: 1.5rem !important;
}

div[data-testid="stMarkdownContainer"] li {
    color: #334155 !important;

    -webkit-text-fill-color: #334155 !important;

    opacity: 1 !important;

    line-height: 1.7 !important;

    margin-bottom: 0.3rem !important;
}


/* =====================================================
   OUTPUT BOLD TEXT
   ===================================================== */

div[data-testid="stMarkdownContainer"] strong,
div[data-testid="stMarkdownContainer"] b {
    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;

    font-weight: 750 !important;
}


/* =====================================================
   OUTPUT ITALIC TEXT
   ===================================================== */

div[data-testid="stMarkdownContainer"] em,
div[data-testid="stMarkdownContainer"] i {
    color: #475569 !important;

    -webkit-text-fill-color: #475569 !important;
}


/* =====================================================
   OUTPUT INLINE CODE
   ===================================================== */

div[data-testid="stMarkdownContainer"] code {
    color: #1e293b !important;

    -webkit-text-fill-color: #1e293b !important;

    background: #f1f5f9 !important;

    border: 1px solid #e2e8f0 !important;

    border-radius: 5px !important;

    padding: 2px 6px !important;
}


/* =====================================================
   OUTPUT CODE BLOCKS
   ===================================================== */

div[data-testid="stMarkdownContainer"] pre {
    background: #f8fafc !important;

    border: 1px solid #dbe5f2 !important;

    border-radius: 10px !important;

    padding: 14px !important;
}

div[data-testid="stMarkdownContainer"] pre code {
    color: #1e293b !important;

    -webkit-text-fill-color: #1e293b !important;

    background: transparent !important;

    border: none !important;

    padding: 0 !important;
}


/* =====================================================
   OUTPUT LINKS
   ===================================================== */

div[data-testid="stMarkdownContainer"] a {
    color: #2563eb !important;

    -webkit-text-fill-color: #2563eb !important;

    font-weight: 600 !important;
}


/* =====================================================
   OUTPUT TABLES
   ===================================================== */

div[data-testid="stMarkdownContainer"] table {
    width: 100% !important;

    border-collapse: collapse !important;

    margin: 18px 0 !important;

    background: #ffffff !important;

    border: 1px solid #dbe5f2 !important;

    border-radius: 10px !important;

    overflow: hidden !important;
}

div[data-testid="stMarkdownContainer"] thead tr {
    background: #eff6ff !important;
}

div[data-testid="stMarkdownContainer"] th {
    color: #0f172a !important;

    -webkit-text-fill-color: #0f172a !important;

    font-weight: 750 !important;

    text-align: left !important;

    padding: 11px 13px !important;

    border-bottom: 1px solid #cbd5e1 !important;
}

div[data-testid="stMarkdownContainer"] td {
    color: #334155 !important;

    -webkit-text-fill-color: #334155 !important;

    padding: 10px 13px !important;

    border-bottom: 1px solid #e2e8f0 !important;

    vertical-align: top !important;
}

div[data-testid="stMarkdownContainer"] tbody tr:nth-child(even) {
    background: #f8fafc !important;
}


/* =====================================================
   OUTPUT BLOCKQUOTES
   ===================================================== */

div[data-testid="stMarkdownContainer"] blockquote {
    border-left: 4px solid #2563eb !important;

    background: #f8fafc !important;

    color: #475569 !important;

    padding: 10px 15px !important;

    margin: 15px 0 !important;

    border-radius: 0 8px 8px 0 !important;
}


/* =====================================================
   ERROR
   ===================================================== */

div[data-testid="stException"] {
    color: #991b1b !important;
}


/* =====================================================
   FOOTER
   ===================================================== */

.footer {
    margin-top: 55px;

    padding-top: 20px;

    border-top: 1px solid #dbe5f2;

    text-align: center;

    color: #94a3b8 !important;

    font-size: 0.7rem;
}


/* =====================================================
   MOBILE
   ===================================================== */

@media (max-width: 768px) {

    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 30px 25px;
    }

    .hero-title {
        font-size: 2rem;
    }

    .hero-description {
        font-size: 0.9rem;
    }

    .planner-card {
        padding: 20px;
    }

    .travel-output {
        padding: 20px;
    }

    div[data-testid="stMarkdownContainer"] table {
        display: block !important;

        overflow-x: auto !important;
    }
}

</style>
"""
)


# =========================================================
# BRAND
# =========================================================

st.html(
    """
<div class="brand">
    <div class="brand-icon">✈️</div>
    <div class="brand-name">TripPilot</div>
</div>
"""
)


# =========================================================
# HERO
# =========================================================

st.html(
    """
<div class="hero">

    <div class="hero-badge">
        ✦ Intelligent Travel Planning
    </div>

    <h1 class="hero-title">
        Your journey,<br>
        <span>perfectly planned.</span>
    </h1>

    <p class="hero-description">
        TripPilot combines AI-powered recommendations for
        flights, hotels, weather, destinations and budgets
        into one personalized travel plan.
    </p>

</div>
"""
)


# =========================================================
# FEATURES HEADER
# =========================================================

st.html(
    """
<div class="section-header">

    <div class="section-title">
        Everything you need for the perfect trip
    </div>

    <div class="section-subtitle">
        Smart travel planning. One complete journey.
    </div>

</div>
"""
)


# =========================================================
# FEATURE CARDS
# =========================================================

feature_col1, feature_col2, feature_col3, feature_col4 = st.columns(
    4,
    gap="medium"
)


with feature_col1:

    st.html(
        """
<div class="feature-card">

    <div class="feature-icon">
        ✈️
    </div>

    <div class="feature-title">
        Smart Flights
    </div>

    <p class="feature-description">
        Find flight options based on your
        preference and travel budget.
    </p>

</div>
"""
    )


with feature_col2:

    st.html(
        """
<div class="feature-card">

    <div class="feature-icon">
        🏨
    </div>

    <div class="feature-title">
        Hotel Picks
    </div>

    <p class="feature-description">
        Discover budget-friendly recommendations
        suited to your trip.
    </p>

</div>
"""
    )


with feature_col3:

    st.html(
        """
<div class="feature-card">

    <div class="feature-icon">
        🌤️
    </div>

    <div class="feature-title">
        Weather Insights
    </div>

    <p class="feature-description">
        Understand destination weather and
        plan activities accordingly.
    </p>

</div>
"""
    )


with feature_col4:

    st.html(
        """
<div class="feature-card">

    <div class="feature-icon">
        💰
    </div>

    <div class="feature-title">
        Budget Planning
    </div>

    <p class="feature-description">
        Keep your complete journey aligned
        with your available budget.
    </p>

</div>
"""
    )


# =========================================================
# PLANNER HEADER
# =========================================================

st.html(
    """
<div class="planner-card">

    <div class="planner-title">
        Build your trip
    </div>

    <div class="planner-description">
        Tell TripPilot what you want and we'll handle the planning.
    </div>

</div>
"""
)


# =========================================================
# TRIP INPUTS
# =========================================================

col1, col2 = st.columns(2)


with col1:

    source = st.text_input(
        "Departure City",
        placeholder="e.g. Mumbai"
    )


with col2:

    destination = st.text_input(
        "Destination",
        placeholder="e.g. Goa"
    )


col3, col4, col5 = st.columns(3)


with col3:

    travelers = st.number_input(
        "Travelers",
        min_value=1,
        max_value=20,
        value=2
    )


with col4:

    duration = st.number_input(
        "Trip Duration (days)",
        min_value=1,
        max_value=30,
        value=3
    )


with col5:

    budget = st.number_input(
        "Total Budget (₹)",
        min_value=0,
        value=30000,
        step=1000
    )


# =========================================================
# FLIGHT PREFERENCE
# =========================================================

preference = st.selectbox(
    "✈️ Flight Preference",
    [
        "Cheapest",
        "Fastest"
    ]
)


# =========================================================
# PLAN BUTTON
# =========================================================

plan_trip = st.button(
    "✈️  PLAN MY TRIP",
    type="primary"
)


# =========================================================
# RESPONSE EXTRACTION
# =========================================================

def extract_response(result):

    if not isinstance(result, dict):
        return str(result)

    messages = result.get("messages", [])

    if not messages:
        return str(result)

    final_message = messages[-1]

    content = getattr(
        final_message,
        "content",
        final_message
    )

    # Gemini / LangChain may return content
    # as a list of blocks.

    if isinstance(content, list):

        text_parts = []

        for block in content:

            if isinstance(block, dict):

                if block.get("type") == "text":

                    text_value = block.get(
                        "text",
                        ""
                    )

                    if text_value:
                        text_parts.append(
                            str(text_value)
                        )

                elif "text" in block:

                    text_parts.append(
                        str(block["text"])
                    )

            elif isinstance(block, str):

                text_parts.append(block)

        if text_parts:
            return "\n\n".join(text_parts)

    if isinstance(content, str):
        return content

    return str(content)


# =========================================================
# AGENT EXECUTION
# =========================================================

if plan_trip:

    # -----------------------------------------------------
    # VALIDATION
    # -----------------------------------------------------

    if not source.strip():

        st.error(
            "Please enter your departure city."
        )

    elif not destination.strip():

        st.error(
            "Please enter your destination."
        )

    elif budget <= 0:

        st.error(
            "Please enter a valid total budget."
        )

    else:

        preference_value = preference.lower()

        travel_request = f"""
Plan a {duration}-day trip from {source.strip()} to
{destination.strip()}.

There are {travelers} travelers.

The total trip budget is approximately ₹{budget}.

Flight preference: {preference_value}.

Please use the available travel tools to provide:

1. Flight recommendation
2. Hotel recommendation
3. Weather information
4. Places to visit
5. Day-wise itinerary
6. Complete budget breakdown

Keep the recommendations within the provided budget
where possible.

Explain why the selected flight, hotel and activities
are appropriate.

Present the final answer clearly using Markdown
headings, bullet points and tables where useful.
"""

        # -------------------------------------------------
        # RUN AGENT
        # -------------------------------------------------

        with st.spinner(
            "✈️ TripPilot is planning your journey..."
        ):

            try:

                result = run_travel_agent(
                    travel_request
                )

                response = extract_response(
                    result
                )

                # -----------------------------------------
                # SUCCESS
                # -----------------------------------------

                st.success(
                    "Your travel plan is ready! 🎉"
                )

                # -----------------------------------------
                # RESULT HEADER
                # -----------------------------------------

                st.html(
                    """
<div class="result-header">

    <div class="result-title">
        🗺️ Your TripPilot Travel Plan
    </div>

    <p class="result-description">
        A personalized itinerary created around
        your preferences and budget.
    </p>

</div>
"""
                )

                # -----------------------------------------
                # RESULT CONTENT
                #
                # IMPORTANT:
                # Do NOT try to put st.markdown inside
                # st.html(). Streamlit renders markdown
                # as its own component.
                # -----------------------------------------

                st.markdown(
                    response,
                    unsafe_allow_html=False
                )

            except Exception as error:

                st.error(
                    "Something went wrong while creating "
                    "your travel plan."
                )

                st.exception(error)


# =========================================================
# FOOTER
# =========================================================

st.html(
    """
<div class="footer">
    TripPilot • Intelligent Travel Planning •
    Powered by LangChain & Gemini
</div>
"""
)