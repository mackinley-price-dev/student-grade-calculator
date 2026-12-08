import unittest
from Student_Grade_Calculator import validate_number, grade_summary

class TestStudentGradeCalculator(unittest.TestCase):

    #test valid inputs of to get a grade A 
    #encompases T1 and T10
    def test_grade_a(self):
        self.assertEqual(grade_summary(95,95,95), "Final Score: 95.0, Grade: A")

    #test valid inputs to get grade B
    #T11
    def test_grade_b(self):
        self.assertEqual(grade_summary(85,85,85), "Final Score: 85.0, Grade: B")
    
    #test valid inputs to get grade C
    #T2 and T12
    def test_grade_c(self):
        self.assertEqual(grade_summary(75,75,75), "Final Score: 75.0, Grade: C")

    #test valid inputs to get grade D
    #T13
    def test_grade_d(self):
        self.assertEqual(grade_summary(65,65,65), "Final Score: 65.0, Grade: D")
    
    #test valid inputs to get grade F
    #T3
    def test_grade_f(self):
        self.assertEqual(grade_summary(50,50,50), "Final Score: 50.0, Grade: F")
    
    # test invalid number only need to do once because the function is the same 
    #T4
    def test_below_min(self):
        self.assertFalse(validate_number(-1))

    #test at minimum 
    #T5
    def test_at_min(self):
        self.assertEqual(grade_summary(0,0,0), "Final Score: 0.0, Grade: F")

    #test above min 
    #T6
    def test_above_min(self):
        self.assertEqual(grade_summary(0.1,0.1,0.1), "Final Score: 0.1, Grade: F")

    #test below max
    #T7
    def test_below_max(self):
        self.assertEqual(grade_summary(99.9,99.9,99.9), "Final Score: 99.9, Grade: A")

    #test at max 
    #T8
    def test_at_max(self):
        self.assertEqual(grade_summary(100,100,100), "Final Score: 100.0, Grade: A")

    #test above max - only need to test once since we're just testing the number validator
    #T9
    def test_above_max(self):
        self.assertFalse(validate_number(110))
    
    
