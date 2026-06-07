def process_payment_status(is_paid, has_coverage, is_rejected, patient_accepts_direct_pay):
    # 1. شرط النجاح (يتم الخروج فوراً إذا كان مسموحاً)
    if is_paid or has_coverage:
        return "مسموح إدخال النتائج"
    
    # 2. معالجة حالة الرفض
    if is_rejected:
        if patient_accepts_direct_pay:
            return "تم رفض الدفع: تحويل الحالة إلى دفع مباشر"
        return "تم رفض الدفع: إيقاف العملية لحين المعالجة"
            
    # 3. الحالة الافتراضية (إذا لم يتحقق أي شرط سابق)
    return "غير مسموح إدخال النتائج - لا يوجد دفع أو تغطية"