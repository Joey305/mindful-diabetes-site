# Add an edition here, then change CURRENT_COOKBOOK_SLUG to feature it site-wide.
COOKBOOKS = [
    {
        "slug": "diabetic-diets-2027",
        "template": "cookbook_detail.html",
        "title": "Diabetic Diets",
        "edition": "2027 Edition",
        "year": "2027",
        "recipe_count": 175,
        "chapter_count": 9,
        "publisher_url": "https://jsmcoop.com/books/diabetic-diets-2027/",
        "food_photos": [
            ("avocado-egg-salad.webp", "Avocado Egg Salad Lettuce Cups"),
            ("breakfast-tostadas.webp", "Black Bean Breakfast Tostadas"),
            ("broccoli-soup.webp", "Creamy Broccoli & White Bean Soup"),
        ],
        "previews": [
            ("Avocado Egg Salad Lettuce Cups", "BRIGHT MORNINGS", "preview-avocado-egg-salad.webp", "20", "Creamy avocado and egg salad served in fresh lettuce cups."),
            ("Black Bean Breakfast Tostadas", "BRIGHT MORNINGS", "preview-breakfast-tostadas.webp", "21", "A colorful breakfast with black beans, avocado, and egg."),
            ("Creamy Broccoli & White Bean Soup", "SOUPS, STEWS & CHILIS", "preview-broccoli-soup.webp", "80", "A comforting bowl with broccoli, white beans, and lemon."),
        ],
        "subtitle": "175 Delicious Recipes for Balanced Everyday Eating",
        "cover": "images/cookbooks/diabetic-diets-cover.webp",
        "kindle_url": "https://www.amazon.com/dp/B0HV9R8RF3",
        "paperback_url": "https://jsmcoop.com/books/diabetic-diets-2027/preorder/?format=paperback&utm_source=mindfuldiabetes&utm_medium=referral&utm_campaign=cookbook_launch&utm_content=cookbook_detail",
        "hardcover_url": "https://jsmcoop.com/books/diabetic-diets-2027/preorder/?format=hardcover&utm_source=mindfuldiabetes&utm_medium=referral&utm_campaign=cookbook_launch&utm_content=cookbook_detail",
    },
]

CURRENT_COOKBOOK_SLUG = "diabetic-diets-2027"

# Short, topic-aware introductions for the shared article feature. The cookbook
# itself is configured above, not copied into each article's stored HTML.
ARTICLE_COOKBOOK_INTROS = {
    **dict.fromkeys(("mindful-eating", "mindful-eating-the-key-to-blood-sugar-management", "mindful-eating-diet"), "Bring mindful eating to your table with more ideas for meals worth slowing down for."),
    "food-sequencing-diabetes": "Looking for meal ideas as you explore how you eat? Find inspiration for your next meal in our cookbook.",
    "same-meal-different-glucose-response": "Try a new recipe and, if you like, use MemoVela to log your meal and notice your own patterns. Everyone's response can be different.",
    "ultra-processed-foods-same-calories-insulin-2026": "Looking for more inspiration for cooking at home? Explore recipes for everyday meals and shared tables.",
    "dash-diet": "For more everyday cooking inspiration, explore our cookbook alongside the free DASH guide. Choose recipes that fit your own needs.",
    **dict.fromkeys(("meditteranean-diet-in-coruna", "mediterranean-diet-week-one", "mind-diet", "plant-based-diets", "building-an-asian-pantry", "american-cuisine-diabetes-wellness", "indian-cuisine-for-diabetes-wellness", "heart-healthy-latin-cuisine-delicious-recipes-for-cardiovascular-wellness"), "Enjoy exploring different ways to eat? Find more ideas for everyday meals and the people you share them with."),
    "canned-health": "Keep the kitchen inspiration going with more ideas for everyday meals.",
    "memovela": "The cookbook stands on its own, and its optional MemoVela companion can connect recipes with your daily routine.",
    **dict.fromkeys(("diabetes-friendly-holiday-recipes-for-a-festive-feast", "the-mindful-diabetes-holiday-survival-guide"), "Find more ideas for sharing good food, during the holidays and throughout the year."),
    **dict.fromkeys(("glycemix-index-and-diabetes", "fats-guide", "olive-oil-and-diabetes", "healthy-eating", "sugar-alternatives"), "Put food inspiration on the menu with recipes for everyday life and shared tables."),
    **dict.fromkeys(("eating-right-to-prevent-type-3-diabetes", "diabetes-nutrition-to-prevent-alzheimers", "preventing-type-3-diabetes", "diet-mood-improvement", "gut-health-and-diabetes-exploring-the-microbiome-connection", "the-microbiome-diabetes-connection"), "Explore more ideas for meals and everyday cooking in our cookbook."),
    "intermittent-fasting-diabetes-2026": "Whatever eating schedule you and your care team choose, food quality matters. Explore the cookbook for everyday meal inspiration; it is not a fasting plan.",
}
