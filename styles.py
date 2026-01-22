import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>
        /* 1. ROOT VARIABLES & GLOBAL STYLES */
        :root {
            --primary: #3B82F6;
            --success: #10B981;
            --warning: #F59E0B;
            --danger: #EF4444;
            --dark: #1F2937;
            --bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        .stApp {
            background: var(--bg-gradient);
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
        }

        /* 2. HEADER STYLES */
        .header-container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 1.5rem 2rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            margin-bottom: 2rem;
            border-bottom: 2px solid #E5E7EB;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .logo-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 10px;
            border-radius: 10px;
            color: white;
            font-weight: bold;
            display: inline-block;
            margin-right: 12px;
        }

        /* 3. CARD STYLES */
        div.css-1r6slb0, div.css-12w0qpk { background-color: transparent; }

        .custom-card {
            background: white;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            margin-bottom: 20px;
            transition: transform 0.3s ease;
        }
        .custom-card:hover { transform: translateY(-5px); }

        /* 4. METRIC CARDS */
        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        }
        .stat-number { font-size: 32px; font-weight: 700; color: #3B82F6; }

        /* 5. WASTE CATEGORY GRID */
        .cat-item {
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
            border: 2px solid rgba(102, 126, 234, 0.1);
            border-radius: 12px;
            padding: 15px;
            text-align: center;
            transition: all 0.3s ease;
        }
        .cat-item:hover { border-color: #3B82F6; transform: translateY(-3px); }

        /* 6. RESULT BOXES */
        .pred-box {
            background: rgba(0, 0, 0, 0.02);
            border-left: 4px solid #E5E7EB;
            padding: 20px;
            border-radius: 8px;
            margin-top: 20px;
        }

        .instruction-box {
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
            border: 1px solid rgba(102, 126, 234, 0.2);
            border-radius: 12px;
            padding: 15px;
            margin-top: 15px;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)


def display_header():
    st.markdown("""
    <div class="header-container">
        <div style="display: flex; align-items: center;">
            <div class="logo-box">♻️</div>
            <div>
                <h1 style="margin:0; font-size: 24px; color: #1F2937;">SortSmart</h1>
                <p style="margin:0; font-size: 12px; color: #6B7280;">AI-Powered Waste Classification</p>
            </div>
        </div>
        <div style="background: rgba(16, 185, 129, 0.1); color: #10B981; padding: 8px 14px; border-radius: 20px; font-weight: 600; font-size: 12px;">
            ● System Ready
        </div>
    </div>
    """, unsafe_allow_html=True)


def display_footer():
    st.markdown("""
    <div style="text-align: center; color: white; padding: 20px; font-size: 13px; opacity: 0.8;">
        <p>🌍 SortSmart - Futurethon 2026 | Sustainability Track</p>
        <p>Built for cabin crew sustainability</p>
    </div>
    """, unsafe_allow_html=True)


def display_prediction_card(pred_class, confidence, logic):
    # We create a single f-string with the entire HTML block
    html_code = f"""
    <div class="pred-box" style="border-left-color: {logic['color']};">
        <div style="font-size: 12px; color: #6B7280; text-transform: uppercase;">Classification Result</div>
        <div style="font-size: 32px; font-weight: 700; color: #1F2937; text-transform: capitalize;">
            {pred_class.replace('_', ' ')}
        </div>

        <div style="background: #E5E7EB; border-radius: 8px; height: 8px; margin: 12px 0; overflow:hidden;">
            <div style="width: {confidence * 100}%; height: 100%; background: {logic['color']};"></div>
        </div>
        <div style="font-size: 13px; color: #6B7280;">Confidence: <strong>{confidence:.1%}</strong></div>

        <div class="instruction-box">
            <div style="font-size: 13px; font-weight: 600; color: {logic['color']}; text-transform: uppercase; margin-bottom: 8px;">
                🎯 Sorting Instructions
            </div>
            <div style="font-size: 15px; font-weight: 500; color: #1F2937;">
                <span style="display:inline-block; width:12px; height:12px; border-radius:50%; background:{logic['color']}; margin-right:8px;"></span>
                {logic['action']} - Place in <strong>{logic['bin']} BIN</strong>
            </div>
        </div>
    </div>
    """

    # RENDER IT
    st.markdown(html_code, unsafe_allow_html=True)


# Add this to styles.py
def cat_item_html(emoji, name, type_):
    return f"""
    <div class="cat-item" style="margin-bottom: 15px;">
        <div style="font-size: 24px;">{emoji}</div>
        <div style="font-weight: 600; font-size: 13px;">{name}</div>
        <div style="font-size: 11px; color: #6B7280;">{type_}</div>
    </div>
    """