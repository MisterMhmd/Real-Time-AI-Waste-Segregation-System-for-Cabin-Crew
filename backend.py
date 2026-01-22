import streamlit as st
import torch
import torch.nn.functional as F
import pathlib
import torchvision.transforms as T  # <--- NEW: Standard Image Processor

# --- 🛠️ THE WINDOWS FIX 🛠️ ---
pathlib.PosixPath = pathlib.WindowsPath
# -----------------------------

# 1. THE TRANSLATOR
CLASS_TO_BIN = {
    'aerosol_cans': 'metal', 'aluminum_food_cans': 'metal', 'aluminum_soda_cans': 'metal',
    'steel_food_cans': 'metal',
    'plastic_cup_lids': 'plastic', 'plastic_detergent_bottles': 'plastic', 'plastic_food_containers': 'plastic',
    'plastic_shopping_bags': 'plastic', 'plastic_soda_bottles': 'plastic', 'plastic_straws': 'plastic',
    'plastic_trash_bags': 'plastic', 'plastic_water_bottles': 'plastic', 'styrofoam_cups': 'plastic',
    'styrofoam_food_containers': 'plastic', 'disposable_plastic_cutlery': 'plastic',
    'cardboard_boxes': 'paper', 'cardboard_packaging': 'paper', 'magazines': 'paper',
    'newspaper': 'paper', 'office_paper': 'paper', 'paper_cups': 'paper', 'tea_bags': 'paper',
    'glass_beverage_bottles': 'glass', 'glass_cosmetic_containers': 'glass', 'glass_food_jars': 'glass',
    'coffee_grounds': 'food_waste', 'eggshells': 'food_waste', 'food_waste': 'food_waste',
    'clothing': 'mixed', 'shoes': 'mixed'
}

# 2. THE GUIDANCE
WASTE_LOGIC = {
    'plastic': {'color': '#10B981', 'bin': 'GREEN', 'emoji': '🟢', 'action': 'Recyclable Plastic'},
    'metal': {'color': '#8B5CF6', 'bin': 'GREEN', 'emoji': '🟢', 'action': 'Recyclable Metal'},
    'paper': {'color': '#F59E0B', 'bin': 'GREEN', 'emoji': '🟢', 'action': 'Recyclable Paper'},
    'food_waste': {'color': '#3B82F6', 'bin': 'BLUE', 'emoji': '🔵', 'action': 'Organic Waste'},
    'glass': {'color': '#EF4444', 'bin': 'BLACK', 'emoji': '⚫', 'action': 'Hazardous Glass'},
    'mixed': {'color': '#6B7280', 'bin': 'RED', 'emoji': '🔴', 'action': 'General Waste'}
}


@st.cache_resource
def load_model():
    """Loads YOLOv5 model with Windows Path Fix"""
    try:
        model = torch.hub.load('ultralytics/yolov5', 'custom', path='Waste Segregation model.pt', force_reload=True)
        model.eval()  # Set to evaluation mode
        return model
    except Exception as e:
        st.error(f"🔥 CRITICAL ERROR: Model failed to load. \n\nError details: {e}")
        return None


def classify_image(model, image):
    """
    Runs inference using Manual Preprocessing (The Bulletproof Method)
    """
    try:
        # 1. DEFINE THE TRANSFORM (The "Translator" from Photo to Math)
        # We resize to 224x224 (Standard for Classification)
        transform = T.Compose([
            T.Resize((224, 224)),
            T.ToTensor(),
        ])

        # 2. PREPROCESS
        # Convert Image -> Tensor (C, H, W)
        input_tensor = transform(image)

        # Add Batch Dimension -> (1, C, H, W)
        input_batch = input_tensor.unsqueeze(0)

        # 3. RUN INFERENCE
        with torch.no_grad():
            results = model(input_batch)

        # 4. PROCESS RESULTS (Raw Tensor Output)
        # Apply Softmax to get percentages
        probs = F.softmax(results, dim=1)

        # Get the winner
        top_prob, top_idx = probs.topk(1, dim=1)

        # Extract the name
        # model.names is where YOLO stores the class list
        pred_raw = model.names[int(top_idx)]
        confidence = float(top_prob)

        # 5. MAP TO BIN
        simple_class = CLASS_TO_BIN.get(pred_raw, 'mixed')
        logic = WASTE_LOGIC.get(simple_class, WASTE_LOGIC['mixed'])

        return pred_raw, confidence, logic

    except Exception as e:
        st.error(f"💥 Inference Error: {e}")
        # Debug helper: Print what the model actually expects if we fail
        return "mixed", 0.0, WASTE_LOGIC['mixed']