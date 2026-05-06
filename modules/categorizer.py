CATEGORY_KEYWORDS = {

    "Food": [
        "swiggy",
        "zomato",
        "restaurant",
        "cafe",
        "food",
        "pizza",
        "burger",
        "kfc",
        "dominos",
        "hotel",
        "lunch",
        "dinner",
        "breakfast"
    ],

    "Travel": [
        "uber",
        "ola",
        "petrol",
        "fuel",
        "bus",
        "train",
        "flight",
        "metro",
        "taxi",
        "trip",
        "travel"
    ],

    "Shopping": [
        "amazon",
        "flipkart",
        "myntra",
        "shopping",
        "shirt",
        "clothes",
        "dress",
        "purchase"
    ],

    "Bills": [
        "electricity",
        "water",
        "internet",
        "wifi",
        "recharge",
        "bill",
        "eb",
        "phonepe recharge"
    ],

    "Entertainment": [
        "netflix",
        "spotify",
        "movie",
        "prime",
        "hotstar",
        "youtube",
        "gaming"
    ],

    "Health": [
        "hospital",
        "medicine",
        "pharmacy",
        "doctor",
        "clinic",
        "health",
        "checkup"
    ],

    "Salary": [
        "salary",
        "income",
        "bonus",
        "payment",
        "credited"
    ]
}


def clean_description(text):

    if not text:
        return ""

    text = str(text)

    text = text.lower().strip()

    # Remove extra spaces
    text = " ".join(text.split())

    return text


def detect_category(description):

    description = clean_description(
        description
    )

    if not description:
        return "Other"

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            if keyword in description:
                return category

    return "Other"