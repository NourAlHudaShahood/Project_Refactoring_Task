import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from src.billing import process_payment_status

class TestPaymentProcessing(unittest.TestCase):

    def test_paid_or_covered(self):
        self.assertEqual(process_payment_status(True, False, False, False), "مسموح إدخال النتائج")
        self.assertEqual(process_payment_status(False, True, False, False), "مسموح إدخال النتائج")

    def test_rejected_and_direct_pay(self):
        self.assertEqual(process_payment_status(False, False, True, True), "تم رفض الدفع: تحويل الحالة إلى دفع مباشر")

    def test_rejected_and_halted(self):
        self.assertEqual(process_payment_status(False, False, True, False), "تم رفض الدفع: إيقاف العملية لحين المعالجة")

    def test_no_payment_no_coverage(self):
        self.assertEqual(process_payment_status(False, False, False, False), "غير مسموح إدخال النتائج - لا يوجد دفع أو تغطية")

if __name__ == '__main__':
    unittest.main()