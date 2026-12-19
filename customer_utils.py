
import config


def clean_customer(customer):
    try:
        name = customer["name"].strip().title()
        email = customer["email"].strip().lower()
        budget = int(customer["budget"])

    except KeyError as error:
        print(f"Missing field: {error}")
        return None

    except (ValueError, TypeError):
        print("Error: Invalid budget format.")
        return None

    if not name:
        print("Name shouldn't be empty.")
        return None

    if not email:
        print("Email cannot be empty.")
        return None

    if budget < 0:
        print("Budget cannot be negative.")
        return None

    if "@" not in email:
        print("Invalid email: missing @.")
        return None

    email_parts = email.split("@")

    if len(email_parts) != 2 or not email_parts[0] or not email_parts[1] or "." not in email_parts[1]:
        print("Invalid email format.")
        return None

    if email_parts[1].startswith(".") or email_parts[1].endswith("."):
        print("Invalid email domain.")
        return None

    return {
        "name": name,
        "email": email,
        "budget": budget
    }


def score_lead(customer):
    budget = customer["budget"]

    if budget >= config.HIGH_BUDGET:
        return config.HIGH_SCORE

    elif budget >= config.MEDIUM_BUDGET:
        return config.MEDIUM_SCORE

    else:
        return config.LOW_SCORE


def process_customers(customers):
    valid_customers = []

    total_customers = len(customers)
    accepted = 0
    rejected = 0

    for customer in customers:
        clean = clean_customer(customer)

        if clean is not None:
            score = score_lead(clean)
            clean["score"] = score

            valid_customers.append(clean)
            accepted += 1

        else:
            rejected += 1

    return valid_customers, total_customers, accepted, rejected
