
from customer_utils import clean_customer, process_customers


# Test individual customer validation
customer = {
    "name": "kellal fatima",
    "email": "fatima@example.com",
    "budget": "8000"
}

dict_customer = clean_customer(customer)
print("Cleaned customer:", dict_customer)


# Process multiple customers
customers = [
    {"name": "  sarah ", "email": "SARAH@gmail.com", "budget": "8500"},
    {"name": "ahmed", "email": "ahmedgmail.com", "budget": "3000"},
    {"name": "lina", "email": "lina@yahoo.com", "budget": "-500"},
    {"name": "omar", "email": "omar@gmail.com", "budget": "4500"}
]

result, total, accepted, rejected = process_customers(customers)

print("\n--- Lead Processing Report ---")
print("Valid customers:", result)
print("Total customers:", total)
print("Accepted customers:", accepted)
print("Rejected customers:", rejected)
