import unittest
import sys
import os

# إضافة المسار للوصول لمجلد src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# استيراد من الملف الجديد
from src.billing_refactored import process_payment_status

class TestBillingRefactored(unittest.TestCase):

    def test_payment_success(self):
        self.assertEqual(process_payment_status(True, False, False, False), "مسموح إدخال النتائج")

    def test_rejected_direct_pay(self):
        self.assertEqual(process_payment_status(False, False, True, True), "تم رفض الدفع: تحويل الحالة إلى دفع مباشر")

    def test_rejected_stop_process(self):
        self.assertEqual(process_payment_status(False, False, True, False), "تم رفض الدفع: إيقاف العملية لحين المعالجة")

    def test_no_payment_or_coverage(self):
        self.assertEqual(process_payment_status(False, False, False, False), "غير مسموح إدخال النتائج - لا يوجد دفع أو تغطية")

if __name__ == '__main__':
    unittest.main()