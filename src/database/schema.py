
CREATE_TABLES = [

    # Recipes
    """
    CREATE TABLE IF NOT EXISTS recipes (
        recipe_id INTEGER PRIMARY KEY,
        recipe_name TEXT NOT NULL,
        instruction TEXT NOT NULL,
        recipe_photo TEXT,
        cuisine_id INTEGER,

        FOREIGN KEY (cuisine_id)
            REFERENCES cuisines(cuisine_id)
            ON DELETE SET NULL
    );
    """,

    # Meal Type
    """
    CREATE TABLE IF NOT EXISTS meal_types (
        meal_type_id INTEGER PRIMARY KEY,
        meal_type_name TEXT NOT NULL UNIQUE
    );
    """,    

    # Cuisine
    """
    CREATE TABLE IF NOT EXISTS cuisines (
        cuisine_id INTEGER PRIMARY KEY,
        cuisine_name TEXT NOT NULL UNIQUE
    );
    """,

    # Categories
    """
    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY,
        category_name TEXT NOT NULL,
        meal_type_id INTEGER NOT NULL,

        FOREIGN KEY (meal_type_id)
            REFERENCES meal_types(meal_type_id)
            ON DELETE RESTRICT
        
        UNIQUE (category_name, meal_type_id)
    );
    """,

    # Ingredients
    """
    CREATE TABLE IF NOT EXISTS ingredients (
        ingredient_id INTEGER PRIMARY KEY,
        ingredient_name TEXT NOT NULL UNIQUE
    );
    """,

    # Recipe Categories
    """
    CREATE TABLE IF NOT EXISTS recipe_categories (
        recipe_id INTEGER NOT NULL,
        category_id INTEGER NOT NULL,

        PRIMARY KEY (recipe_id, category_id),

        FOREIGN KEY (recipe_id)
            REFERENCES recipes(recipe_id)
            ON DELETE CASCADE,

        FOREIGN KEY (category_id)
            REFERENCES categories(category_id)
            ON DELETE RESTRICT
    );
    """,

    # Recipe Ingredients
    """
    CREATE TABLE IF NOT EXISTS recipe_ingredients (
        recipe_ingredient_id INTEGER PRIMARY KEY AUTOINCREMENT,
        recipe_id INTEGER NOT NULL,
        ingredient_id INTEGER NOT NULL,
        quantity REAL,
        unit TEXT,
        preparation TEXT,

        FOREIGN KEY (recipe_id)
            REFERENCES recipes(recipe_id)
            ON DELETE CASCADE,

        FOREIGN KEY (ingredient_id)
            REFERENCES ingredients(ingredient_id)
            ON DELETE RESTRICT
    );
    """






]
