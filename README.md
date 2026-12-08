# Student Grade Calculator & Automated Test Suite (Python)

A modular Python command-line application paired with an automated `unittest` suite. Designed to validate academic assessment inputs, compute weighted final averages, and verify edge-case behavior through structured software testing.

## Key Features
* **Defensive Input Validation:** Uses `validate_number()` with `try/except` exception handling and `0–100` boundary checking to sanitize user inputs and prevent runtime crashes.
* **Modular Architecture:** Separates input validation (`validate_number`), weighted score computation (`calculate_average`), grade classification (`determine_grade`), and output formatting (`grade_summary`).
* **Automated Unit Testing (`unittest`):** Includes 11 automated test cases covering **Equivalence Partitioning** (grades A–F) and **Boundary Value Analysis** (below min, at min, above min, below max, at max, and above max).

## Tech Stack
* **Language:** Python 3
* **Testing Framework:** `unittest` (Python Standard Library)
* **Concepts:** Boundary Value Analysis (BVA), Equivalence Partitioning, Defensive Programming

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/mackinley-price-dev/student-grade-calculator.git
   ```
2. Run the application:
   ```bash
   python Student_Grade_Calculator.py
   ```
3. Run the automated test suite:
   ```bash
   python -m unittest test_student_grade_calculator.py
   ```
