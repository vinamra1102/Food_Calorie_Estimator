import pandas as pd

_data_cache = None

def _load_data():
    global _data_cache
    if _data_cache is None:
        try:
            csv_path = 'data/food_nutrition.csv'
            _data_cache = pd.read_csv(csv_path)
            _data_cache['food_name'] = _data_cache['food_name'].str.lower().str.strip()
            _data_cache['synonyms'] = _data_cache['synonyms'].fillna('')
            _data_cache['synonyms'] = _data_cache['synonyms'].apply(
                lambda x: [s.strip() for s in x.lower().split(',') if s.strip()]
            )
        except Exception as e:
            print("Error loading CSV file:", e)
            _data_cache = pd.DataFrame()
    return _data_cache

def estimate_calories(food_input: str):
    df = _load_data()
    if df.empty:
        return "Calorie data not found"
    
    search_term = food_input.lower().strip()
    
    direct_match = df[df['food_name'] == search_term]
    if not direct_match.empty:
        row = direct_match.iloc[0]
        return {
            'matched_name': row['food_name'],
            'energy_kcal': row['energy_kcal'],
            'protein_g': row['protein_g'],
            'fat_g': row['fat_g']
        }
    
    for _, row in df.iterrows():
        if search_term in row['synonyms']:
            return {
                'matched_name': row['food_name'],
                'energy_kcal': row['energy_kcal'],
                'protein_g': row['protein_g'],
                'fat_g': row['fat_g']
            }
    
    return "Calorie data not found"

if __name__ == '__main__':
    test_foods = ["idli", "roti", "boiled egg", "omelette", "nonexistent food"]
    for food in test_foods:
        result = estimate_calories(food)
        print(f"Input: {food}")
        print("Result:", result)
        print("-" * 40)
