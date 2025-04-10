import streamlit as st
from PIL import Image
from io import BytesIO
import torch
import torch.nn.functional as F

from model.resnet_predictor import predict_food, classes, model, transform
from utils.calorie_lookup import estimate_calories


FOOD_CLASSES = {
    'egg', 'roti', 'idli', 'dosa', 'biryani', 'samosa', 'pizza',
    'burger', 'hotdog', 'pasta', 'paneer', 'dal', 'chicken curry',
    'sandwich', 'salad', 'soup', 'water'
}


LABEL_MAPPING = {
    "eggnog": "egg",
    "water jug": "water",
    "pitcher": "water",
    
}

def remap_label(label):
    
    return LABEL_MAPPING.get(label.lower(), label.lower())

def filter_food_labels(predictions):
    """Filter and remap predictions to only include approved food labels."""
    filtered = []
    for pred in predictions:
        mapped = remap_label(pred)
        if mapped in FOOD_CLASSES:
            filtered.append(mapped)
    return filtered

st.title("Food Calorie Estimator")

input_method = st.radio("Select input method", ["Upload Image", "Enter Food Name Manually"])

if input_method == "Upload Image":
    uploaded_file = st.file_uploader("Choose an image of food", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(BytesIO(uploaded_file.read()))
        st.image(image, caption="Uploaded Food Image", use_column_width=True)
        
        with st.spinner("Predicting top 5 food classes..."):
            output = predict_food(image)
            probs = F.softmax(output[0], dim=0)
            top5_values, top5_indices = torch.topk(probs, k=5)
            raw_predictions = [classes[idx] for idx in top5_indices]
            
            filtered_predictions = filter_food_labels(raw_predictions)
            if filtered_predictions:
                final_predictions = filtered_predictions
            else:
                final_predictions = [remap_label(pred) for pred in raw_predictions]
                
        st.write("### Top 5 Predictions:")
        selected_food = st.radio("Select the correct food", final_predictions)
        
        if st.button("Get Nutrition Info"):
            nutrition_details = estimate_calories(selected_food)
            st.subheader("Nutrition Information")
            if isinstance(nutrition_details, dict):
                st.write(f"**Matched Food Name:** {nutrition_details['matched_name']}")
                st.write(f"**Energy (kcal):** {nutrition_details['energy_kcal']}")
                st.write(f"**Protein (g):** {nutrition_details['protein_g']}")
                st.write(f"**Fat (g):** {nutrition_details['fat_g']}")
            else:
                st.error(nutrition_details)

elif input_method == "Enter Food Name Manually":
    food_name_input = st.text_input("Enter the food name manually")
    if st.button("Lookup Nutrition Info"):
        if food_name_input.strip() == "":
            st.error("Please enter a valid food name")
        else:
            nutrition_details = estimate_calories(food_name_input)
            st.subheader("Nutrition Information")
            if isinstance(nutrition_details, dict):
                st.write(f"**Matched Food Name:** {nutrition_details['matched_name']}")
                st.write(f"**Energy (kcal):** {nutrition_details['energy_kcal']}")
                st.write(f"**Protein (g):** {nutrition_details['protein_g']}")
                st.write(f"**Fat (g):** {nutrition_details['fat_g']}")
            else:
                st.error(nutrition_details)
