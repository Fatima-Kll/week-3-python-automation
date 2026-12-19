import unittest
from customer_utils import (
    clean_customer,
    score_lead,
    process_customers
)

class TestCleanCustomer(unittest.TestCase):

    def test_valid_customer(self):
        customer = {
            "name": "sarah",
            "email": "SARAH@gmail.com",
            "budget": "8500"
        }

        result = clean_customer(customer)

        self.assertEqual(result["name"], "Sarah")
        self.assertEqual(result["email"], "sarah@gmail.com")
        self.assertEqual(result["budget"], 8500)

    def test_invalid_email(self):
        customer = {
                    "name": "sarah",
                    "email": "SARAHgmail.com",
                    "budget": "8500"
                }


        result = clean_customer(customer)

        
        self.assertIsNone(result)

    def test_negative_budget(self):
        customer = {
          "name": "Lina",
          "email": "lina@yahoo.com",
          "budget": "-500"
                   }

        result = clean_customer(customer)
        self.assertIsNone(result)

    def test_missing_field(self):
        customer = {
          "name": "Omar",
          "email": "omar@gmail.com"
                   }

        result = clean_customer(customer)
        self.assertIsNone(result)


    def test_high_budget_score(self):
     customer = {"budget": 18000}

     result = score_lead(customer)

     self.assertEqual(result, 50)    


    def test_medium_budget_score(self):
     customer = {"budget": 8000}

     result = score_lead(customer)

     self.assertEqual(result, 30)

    def test_low_budget_score(self):
     customer = {"budget": 3000}

     result = score_lead(customer)

     self.assertEqual(result, 10)




    def test_process_customers(self):
      customers = [
        {
            "name": "Sarah",
            "email": "sarah19@yahoo.com",
            "budget": "8000"
        },
        {
            "name": "Ahmed",
            "email": "ahmedgmail.com",
            "budget": "3000"
        },
        {
            "name": "Lina",
            "email": "Lina@yahoo.com",
            "budget": "13000"
        }
    ]

      valid_customers, total_customers, accepted, rejected = process_customers(customers)

      self.assertEqual(total_customers, 3)
      self.assertEqual(accepted, 2)
      self.assertEqual(rejected, 1)
      self.assertEqual(len(valid_customers), 2)
      self.assertEqual(valid_customers[0]["score"], 30)
      self.assertEqual(valid_customers[1]["score"], 30)

if __name__ == "__main__":
    unittest.main()