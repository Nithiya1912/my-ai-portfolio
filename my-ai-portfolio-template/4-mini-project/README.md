# 4-mini-project
# 🥗 Weekly Meal Planner & Grocery List

## 📌 Project Overview

The **Weekly Meal Planner & Grocery List** is a Python-based web application developed using Streamlit. It helps users create a personalized 7-day meal plan based on their preferred diet type.

The application selects breakfast, lunch, and dinner recipes from a recipe dataset. It displays daily calorie totals, provides preparation tips for busy days, and automatically generates a combined grocery list for the entire week.

## 🎯 Objectives

- Generate a meal plan for 7 days.
- Support Veg, Non-veg, and Vegan diets.
- Provide different recipes for breakfast, lunch, and dinner.
- Avoid repeating recipes within the same meal category during the week.
- Calculate daily calorie totals.
- Generate a combined grocery list.
- Allow users to download the grocery list as a CSV file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| CSV | Store recipe information |
| Pandas | Data processing dependency |
| Groq API | AI integration dependency |
| JSON | Store and download meal plan |
| Decimal | Accurate grocery quantity calculations |

## ✨ Features

### 1. Diet Selection
Users can select their preferred diet:
- Veg
- Non-veg
- Vegan

### 2. Weekly Meal Planning
- Generates meals for 7 days.
- Includes breakfast, lunch, and dinner.
- Selects recipes randomly from the available dataset.
- Avoids repeating the same recipe within a meal category during the week.

### 3. Daily Calorie Calculation
Displays the calorie values of breakfast, lunch, and dinner and calculates the total calories for each day.

### 4. Prep-Ahead Tips
Identifies busy days based on estimated preparation time and provides useful preparation suggestions.

### 5. Combined Grocery List
- Collects ingredients from all selected recipes.
- Combines quantities of identical ingredients with matching units.
- Displays the total quantity required for the week.

### 6. Download Options
Users can download:
- Weekly grocery list in CSV format.
- Weekly recipe plan in JSON format.

## 📂 Dataset Details

The project uses a recipe dataset named `recipes.csv`.

The dataset contains 90 recipes covering different meal types and diet categories.

**Dataset categories:**
- Veg recipes
- Non-veg recipes
- Vegan recipes
- Breakfast, Lunch, and Dinner
- Indian, Italian, Mexican, Asian, Mediterranean, and International cuisines.

### Dataset Columns

| Column | Description |
|---|---|
| recipe_id | Unique recipe ID |
| recipe_name | Name of the recipe |
| meal_type | Breakfast, Lunch, or Dinner |
| diet | Veg, Non-veg, or Vegan |
| calories | Calories per serving |
| ingredients | Ingredients with quantity and unit |
| prep_minutes | Preparation time |
| cuisine | Cuisine category |

## ⚙️ Project Workflow

1. Load the recipe dataset from `recipes.csv`.
2. Validate the required columns and recipe information.
3. Display available diet options.
4. Allow the user to select a diet.
5. Select seven different recipes for each meal category.
6. Generate the 7-day meal plan.
7. Calculate daily calorie totals.
8. Identify busy days and display preparation tips.
9. Combine ingredient quantities to create a grocery list.
10. Allow users to download the grocery list and meal plan.

## 📁 Project Structure

```text
Weekly-Meal-Planner/
│
├── app.py
├── recipes.csv
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── prompts/
│   └── meal_planner_prompt.txt
│
└── test-log.md
```

## 📦 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd Weekly-Meal-Planner
```

### Step 3: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Use the Application

1. Open the application in your browser.
2. Select your preferred diet.
3. Click **Generate 7-day plan**.
4. View the weekly meal plan.
5. Check the prep-ahead tips.
6. View and download the combined grocery list.

## 🧪 Testing

The application should be tested with different inputs and edge cases.

| Test Case | Expected Result |
|---|---|
| Valid recipe dataset | Recipes loaded successfully |
| Empty recipe dataset | Error message displayed |
| Missing CSV columns | Validation error displayed |
| Duplicate recipe ID | Error message displayed |
| Veg selection | Only Veg recipes selected |
| Non-veg selection | Only Non-veg recipes selected |
| Vegan selection | Only Vegan recipes selected |
| Insufficient recipes | Error message displayed |
| Grocery list generation | Ingredient quantities combined |
| CSV download | Grocery list downloaded |
| JSON download | Weekly plan downloaded |

*Update the test results with actual Pass/Fail values after testing.*

## ⚠️ Limitations

- Meal selection currently uses random recipe selection.
- Users cannot currently set a custom calorie limit.
- Cuisine selection is not yet available in the user interface.
- Groq API integration is not yet implemented in the current application.
- Meal plans are not medical diet advice.

## 🔮 Future Enhancements

- Integrate Groq API for AI-powered meal planning.
- Add calorie limit selection.
- Add cuisine preference selection.
- Provide personalized meal recommendations.
- Improve the user interface with interactive charts.
- Add user login and saved meal plans.

## 🌐 Deployment

The application can be deployed using Streamlit Community Cloud.

**Live Application:** Add your Streamlit deployment link here.

## 👩‍💻 Project Information

**Project Name:** Weekly Meal Planner & Grocery List

**Assignment ID:** AI-32

**Programme:** Generative AI – Mini Project

**Technology Stack:** Python, Streamlit, Groq API (planned integration), Pandas (dependency)

---

**Responsible AI Note:** Meal plans generated by this application are for general planning purposes only and should not be considered medical diet advice.
