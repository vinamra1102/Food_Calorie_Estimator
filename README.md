# 🍽️ Food Calorie Estimator

> A Streamlit web app that uses a ResNet-based image classifier to identify food from photos and return detailed nutrition information.

---

## What It Does

Upload a photo of food (or type a food name), and the app:
1. Runs the image through a ResNet model to predict the top 5 food classes
2. Filters and maps predictions to a curated set of common foods (Indian and international)
3. Looks up calorie and macronutrient data for the identified food
4. Displays energy (kcal), protein, and fat information

---

## Project Structure

```
Food_Calorie_Estimator/
├── app.py                  # Streamlit UI and main application logic
├── req.txt.txt             # Python dependencies
├── model/
│   └── resnet_predictor.py # ResNet model loading, transform, and prediction
├── utils/
│   └── calorie_lookup.py   # Nutrition/calorie lookup logic
└── data/                   # Supporting data files
```

---

## Supported Foods

The app recognizes the following food categories:

`egg` · `roti` · `idli` · `dosa` · `biryani` · `samosa` · `pizza` · `burger` · `hotdog` · `pasta` · `paneer` · `dal` · `chicken curry` · `sandwich` · `salad` · `soup` · `water`

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/vinamra1102/Food_Calorie_Estimator.git
cd Food_Calorie_Estimator
```

**2. Install dependencies**
```bash
pip install -r req.txt.txt
```

**3. Run the app**
```bash
streamlit run app.py
```

---

## Usage

### Option 1 — Upload an Image
- Select **"Upload Image"** from the radio button
- Upload a `.jpg`, `.jpeg`, or `.png` photo of food
- The model will display its top predictions; select the correct one
- Click **"Get Nutrition Info"** to see calorie and macro data

### Option 2 — Enter Food Name Manually
- Select **"Enter Food Name Manually"**
- Type a food name (e.g., `biryani`, `dosa`)
- Click **"Lookup Nutrition Info"**

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| UI | [Streamlit](https://streamlit.io/) |
| Model | PyTorch · ResNet (pretrained) |
| Image Processing | Pillow (PIL) |
| Nutrition Lookup | Custom utility (`calorie_lookup.py`) |
| Language | Python 3 |

---

## Output Example

```
Matched Food Name : biryani
Energy (kcal)     : 290
Protein (g)       : 9
Fat (g)           : 8
```

---

## Notes

- The model is based on a pretrained ResNet architecture fine-tuned for food classification.
- Label remapping is applied for ambiguous ImageNet classes (e.g., `"eggnog"` → `"egg"`, `"water jug"` → `"water"`).
- If no supported food class is detected in the top-5 predictions, the app falls back to the raw (remapped) model outputs.

---

## License

This project is open source. Feel free to fork, extend, and contribute.
