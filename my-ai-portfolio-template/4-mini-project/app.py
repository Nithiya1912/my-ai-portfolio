import csv
import io
import json
import random
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

import streamlit as st


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MEALS = ["Breakfast", "Lunch", "Dinner"]
BUSY_DAY_MINUTES = 60
REQUIRED_COLUMNS = {
    "recipe_id",
    "recipe_name",
    "meal_type",
    "diet",
    "calories",
    "ingredients",
    "prep_minutes",
    "cuisine",
}


def parse_ingredients(value):
    ingredients = []
    for item in value.split(";"):
        parts = item.strip().rsplit(":", 2)
        if len(parts) != 3 or not parts[0] or not parts[2]:
            raise ValueError(f"Invalid ingredient entry: {item}")
        try:
            quantity = Decimal(parts[1])
        except InvalidOperation as error:
            raise ValueError(f"Invalid ingredient quantity: {item}") from error
        if not quantity.is_finite() or quantity < 0:
            raise ValueError(f"Invalid ingredient quantity: {item}")
        ingredients.append((parts[0], quantity, parts[2]))
    return ingredients


def load_recipes(path):
    with path.open(encoding="utf-8-sig", newline="") as recipe_file:
        reader = csv.DictReader(recipe_file)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
            raise ValueError("The recipes CSV is missing required columns.")

        recipes = []
        seen_ids = set()
        for line_number, row in enumerate(reader, start=2):
            missing_values = [column for column in REQUIRED_COLUMNS if not row.get(column)]
            if missing_values:
                raise ValueError(
                    f"Missing values for {', '.join(sorted(missing_values))} on line {line_number}."
                )
            if row["recipe_id"] in seen_ids:
                raise ValueError(f"Duplicate recipe_id on line {line_number}.")
            seen_ids.add(row["recipe_id"])
            try:
                row["calories"] = int(row["calories"])
                row["prep_minutes"] = int(row["prep_minutes"])
                parse_ingredients(row["ingredients"])
            except (TypeError, ValueError) as error:
                raise ValueError(f"Invalid recipe data on line {line_number}: {error}") from error
            recipes.append(row)
    if not recipes:
        raise ValueError("The recipes CSV does not contain any recipes.")
    return recipes


def create_weekly_plan(recipes, diet):
    candidates_by_meal = {
        meal: [recipe for recipe in recipes if recipe["diet"] == diet and recipe["meal_type"] == meal]
        for meal in MEALS
    }
    for meal, candidates in candidates_by_meal.items():
        if len(candidates) < len(DAYS):
            raise ValueError(f"At least seven {diet} {meal.lower()} recipes are required.")

    weekly_choices = {
        meal: random.SystemRandom().sample(candidates, len(DAYS))
        for meal, candidates in candidates_by_meal.items()
    }
    return {
        day: {meal: weekly_choices[meal][day_index]["recipe_id"] for meal in MEALS}
        for day_index, day in enumerate(DAYS)
    }


def build_grocery_list(plan, recipes_by_id):
    quantities = defaultdict(Decimal)
    for meals in plan.values():
        for recipe_id in meals.values():
            for name, quantity, unit in parse_ingredients(recipes_by_id[recipe_id]["ingredients"]):
                quantities[(name, unit)] += quantity
    return sorted(quantities.items(), key=lambda entry: (entry[0][0], entry[0][1]))


def format_quantity(quantity):
    return format(quantity.normalize(), "f")


st.set_page_config(page_title="Weekly Recipe Planner", page_icon="🥗", layout="wide")
st.title("Weekly Recipe Planner")
st.caption("Build a varied 7-day meal plan from the recipe library, with calories and one combined grocery list.")

try:
    recipes = load_recipes(Path(__file__).with_name("recipes.csv"))
except (OSError, ValueError) as error:
    st.error(f"Could not load the recipe library: {error}")
    st.stop()

recipes_by_id = {recipe["recipe_id"]: recipe for recipe in recipes}
diets = sorted({recipe["diet"] for recipe in recipes})
default_diet = "Veg" if "Veg" in diets else diets[0]
selected_diet = st.selectbox("Choose a diet", diets, index=diets.index(default_diet))

if st.button("Generate 7-day plan", type="primary"):
    try:
        st.session_state["weekly_plan"] = create_weekly_plan(recipes, selected_diet)
        st.session_state["plan_diet"] = selected_diet
    except ValueError as error:
        st.error(f"Could not generate the plan: {error}")

plan = st.session_state.get("weekly_plan")
if not plan:
    st.info("Choose a diet and generate a plan to get started.")
    st.stop()
if st.session_state.get("plan_diet") != selected_diet:
    st.info("Generate a new plan to apply the selected diet.")
    st.stop()

tab_plan, tab_prep, tab_groceries, tab_json = st.tabs(
    ["Weekly plan", "Prep-ahead tips", "Grocery list", "Recipe ID JSON"]
)

with tab_plan:
    grid = []
    for day in DAYS:
        row = {"Day": day}
        total_calories = 0
        for meal in MEALS:
            recipe = recipes_by_id[plan[day][meal]]
            row[meal] = f"{recipe['recipe_name']} ({recipe['calories']} kcal)"
            total_calories += recipe["calories"]
        row["Daily calories"] = total_calories
        grid.append(row)
    st.dataframe(grid, hide_index=True, width="stretch")
    st.caption("Calories are the sum of the three selected recipes for each day.")

with tab_prep:
    st.subheader(f"Busy days (at least {BUSY_DAY_MINUTES} estimated prep minutes)")
    busy_days = []
    for day in DAYS:
        day_recipes = [recipes_by_id[recipe_id] for recipe_id in plan[day].values()]
        total_prep = sum(recipe["prep_minutes"] for recipe in day_recipes)
        if total_prep >= BUSY_DAY_MINUTES:
            busy_days.append((day, total_prep, day_recipes))

    if not busy_days:
        st.write("No days meet the busy-day threshold for this plan.")
    for day, total_prep, day_recipes in busy_days:
        longest_recipe = max(day_recipes, key=lambda recipe: recipe["prep_minutes"])
        st.markdown(
            f"**{day} — {total_prep} estimated prep minutes:** "
            f"Measure ingredients and wash/chop produce ahead for "
            f"{longest_recipe['recipe_name']} ({longest_recipe['prep_minutes']} min). "
            "Refrigerate prepped ingredients promptly."
        )

with tab_groceries:
    grocery_items = build_grocery_list(plan, recipes_by_id)
    st.subheader("Combined ingredients for the week")
    grocery_rows = [
        {"Ingredient": name.replace("_", " "), "Quantity": format_quantity(quantity), "Unit": unit}
        for (name, unit), quantity in grocery_items
    ]
    st.dataframe(grocery_rows, hide_index=True, width="stretch")

    csv_buffer = io.StringIO(newline="")
    writer = csv.writer(csv_buffer)
    writer.writerow(["ingredient", "quantity", "unit"])
    writer.writerows(
        (name.replace("_", " "), format_quantity(quantity), unit)
        for (name, unit), quantity in grocery_items
    )
    st.download_button(
        "Download grocery list as CSV",
        data=csv_buffer.getvalue(),
        file_name="weekly_grocery_list.csv",
        mime="text/csv",
    )

with tab_json:
    recipe_id_json = json.dumps(plan, indent=2)
    st.code(recipe_id_json, language="json")
    st.download_button(
        "Download recipe ID JSON",
        data=recipe_id_json,
        file_name="weekly_recipe_plan.json",
        mime="application/json",
    )
