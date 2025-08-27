Python Discount Calculator
Overview
This Python script, discount_calculator.py, is a simple command-line application that calculates the final price of an item after applying a discount. It includes a function calculate_discount that determines whether a discount of 20% or more should be applied.
Features
Discount Logic: Applies a discount only if the percentage is 20% or higher.
User Input: Prompts the user to enter the original price and discount percentage.
Error Handling: Gracefully handles invalid input (e.g., non-numeric values).
How to Run
Save the code in a file named discount_calculator.py.
Open a terminal or command prompt.
Navigate to the directory where you saved the file.
Run the script using the following command:
python discount_calculator.py


Usage Example
Enter the original price of the item: 100
Enter the discount percentage: 25
Final price after a 25.00% discount: $75.00
```bash
Enter the original price of the item: 50
Enter the discount percentage: 15
No discount was applied. The original price is: $50.00


Function Details
calculate_discount(price, discount_percent)
Parameters:
price (float): The original price of the item.
discount_percent (float): The discount percentage.
Returns:
(float): The discounted price if the discount_percent is 20 or greater.
(float): The original price if the discount_percent is less than 20.
