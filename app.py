import streamlit as st
from PIL import Image
import backend  # Import your backend logic
import styles  # Import styles for the header/footer

# --- CONFIGURATION ---
st.set_page_config(page_title="SortSmart", page_icon="♻️", layout="wide", initial_sidebar_state="collapsed")

# 1. APPLY GLOBAL STYLES
styles.apply_custom_css()


# --- 🛠️ THE FIX: USE st.html() INSTEAD 🛠️ ---
def render_prediction_card(pred_class, confidence, logic):
    """
    Renders the result card using st.html() for better rendering.
    """
    html_code = f"""
    <div style="background: white; border-left: 8px solid {logic['color']}; padding: 24px; border-radius: 12px; margin-top: 24px; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">

        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <div style="font-size: 12px; font-weight: 700; color: #6B7280; text-transform: uppercase; letter-spacing: 0.5px;">
                AI Classification Result
            </div>
            <div style="font-size: 20px;">{logic['emoji']}</div>
        </div>

        <div style="font-size: 36px; font-weight: 800; color: #1F2937; text-transform: capitalize; line-height: 1.2; margin-bottom: 16px;">
            {pred_class.replace('_', ' ')}
        </div>

        <div style="width: 100%; background-color: #F3F4F6; border-radius: 9999px; height: 10px; margin-bottom: 8px;">
            <div style="width: {confidence * 100}%; background-color: {logic['color']}; height: 100%; border-radius: 9999px; transition: width 0.5s ease;"></div>
        </div>
        <div style="text-align: right; font-size: 13px; font-weight: 600; color: #6B7280; margin-bottom: 24px;">
            Confidence: {confidence:.1%}
        </div>

        <div style="background-color: {logic['color']}15; border: 1px solid {logic['color']}30; border-radius: 12px; padding: 16px; display: flex; align-items: start; gap: 12px;">
            <div style="font-size: 24px; line-height: 1;">🎯</div>
            <div>
                <div style="font-size: 13px; font-weight: 700; color: {logic['color']}; text-transform: uppercase; margin-bottom: 4px;">
                    Crew Action Required
                </div>
                <div style="font-size: 16px; font-weight: 500; color: #1F2937;">
                    {logic['action']} <br>
                    Place in <strong>{logic['bin']} BIN</strong>
                </div>
            </div>
        </div>
    </div>
    """
    # Try using st.html() if available, otherwise fallback to components
    try:
        st.html(html_code)
    except AttributeError:
        # Fallback for older Streamlit versions
        import streamlit.components.v1 as components
        components.html(html_code, height=350)


# -----------------------------------------------------------

# 2. LOAD MODEL
model = backend.load_model()

# 3. HEADER
styles.display_header()

st.markdown("<h1 style='color: red;'>TEST HTML</h1>", unsafe_allow_html=True)

# 4. MAIN LAYOUT
col1, col2 = st.columns([1, 1], gap="large")

# --- LEFT COLUMN: INPUT ---
with col1:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("### 📸 Single Image Classification")

    # Input Tabs
    tab_cam, tab_up = st.tabs(["📷 Camera", "📤 Upload"])
    img_input = None

    with tab_cam:
        cam_img = st.camera_input("Take a photo", key="cam")
        if cam_img:
            img_input = cam_img

    with tab_up:
        up_img = st.file_uploader("Upload image", type=['jpg', 'png', 'jpeg'], key="up")
        if up_img:
            img_input = up_img

    # Classification Logic
    if img_input:
        if model:
            try:
                image = Image.open(img_input)

                with st.spinner("🔍 Classifying waste..."):
                    # Call logic from backend.py
                    pred_class, confidence, logic = backend.classify_image(model, image)

                # --- CALL THE FUNCTION DEFINED ABOVE ---
                render_prediction_card(pred_class, confidence, logic)
                # ---------------------------------------

            except Exception as e:
                st.error(f"❌ Error in App Logic: {e}")
        else:
            st.error("⚠️ Model is missing. Cannot classify.")

    st.markdown('</div>', unsafe_allow_html=True)

# --- RIGHT COLUMN: STATS ---
with col2:
    # Stats Grid
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            '<div class="stat-card"><div class="stat-number">92%</div><div style="font-size: 13px; color: #6B7280;">Model Accuracy</div></div>',
            unsafe_allow_html=True)
    with c2:
        st.markdown(
            '<div class="stat-card"><div class="stat-number">&lt;45ms</div><div style="font-size: 13px; color: #6B7280;">Inference Time</div></div>',
            unsafe_allow_html=True)

    st.markdown('<div class="custom-card" style="margin-top: 20px;">', unsafe_allow_html=True)
    st.markdown("### 🗑️ Waste Categories")

    gc1, gc2, gc3 = st.columns(3)
    with gc1:
        st.markdown(styles.cat_item_html("🟢", "Plastic", "Recyclable"), unsafe_allow_html=True)
        st.markdown(styles.cat_item_html("🔵", "Food", "Organic"), unsafe_allow_html=True)
    with gc2:
        st.markdown(styles.cat_item_html("🟢", "Metal", "Recyclable"), unsafe_allow_html=True)
        st.markdown(styles.cat_item_html("⚫", "Glass", "Hazardous"), unsafe_allow_html=True)
    with gc3:
        st.markdown(styles.cat_item_html("🟢", "Paper", "Recyclable"), unsafe_allow_html=True)
        st.markdown(styles.cat_item_html("🔴", "Mixed", "General"), unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

styles.display_footer()