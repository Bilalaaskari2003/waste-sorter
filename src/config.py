from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

MATERIAL_MAP = {
    # Plastic
    "plastic_water_bottles":      ("Plastic", "Recyclable"),
    "plastic_soda_bottles":       ("Plastic", "Recyclable"),
    "plastic_detergent_bottles":  ("Plastic", "Recyclable"),
    "plastic_food_containers":    ("Plastic", "Recyclable"),
    "plastic_cup_lids":           ("Plastic", "Recyclable"),
    "plastic_shopping_bags":      ("Plastic", "Non-recyclable"),
    "plastic_trash_bags":         ("Plastic", "Non-recyclable"),
    "plastic_straws":             ("Plastic", "Non-recyclable"),
    "disposable_plastic_cutlery": ("Plastic", "Non-recyclable"),
    # Glass
    "glass_beverage_bottles":     ("Glass", "Recyclable"),
    "glass_food_jars":            ("Glass", "Recyclable"),
    "glass_cosmetic_containers":  ("Glass", "Recyclable"),
    # Metal
    "aluminum_soda_cans":         ("Metal", "Recyclable"),
    "aluminum_food_cans":         ("Metal", "Recyclable"),
    "steel_food_cans":            ("Metal", "Recyclable"),
    "aerosol_cans":               ("Metal", "Recyclable"),
    # Paper
    "cardboard_boxes":            ("Paper", "Recyclable"),
    "cardboard_packaging":        ("Paper", "Recyclable"),
    "newspaper":                  ("Paper", "Recyclable"),
    "magazines":                  ("Paper", "Recyclable"),
    "office_paper":               ("Paper", "Recyclable"),
    "paper_cups":                 ("Paper", "Non-recyclable"),
    # Organic
    "food_waste":                 ("Organic", "Compost"),
    "coffee_grounds":             ("Organic", "Compost"),
    "eggshells":                  ("Organic", "Compost"),
    "tea_bags":                   ("Organic", "Compost"),
    # Other
    "styrofoam_cups":             ("Styrofoam", "Non-recyclable"),
    "styrofoam_food_containers":  ("Styrofoam", "Non-recyclable"),
    "clothing":                   ("Textile", "Donate/Reuse"),
    "shoes":                      ("Textile", "Donate/Reuse"),
}