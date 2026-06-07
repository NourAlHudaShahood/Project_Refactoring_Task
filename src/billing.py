def process_payment_status(is_paid, has_coverage, is_rejected, patient_accepts_direct_pay):
    # 1. التحقق من الدفع أو التغطية لاعتماد النتائج
    if is_paid or has_coverage:
        return "مسموح إدخال النتائج"
    
    # 2. في حال الرفض
    if is_rejected:
        # 3. التحويل لدفع مباشر أو إيقاف
        if patient_accepts_direct_pay:
            return "تم رفض الدفع: تحويل الحالة إلى دفع مباشر"
        else:
            return "تم رفض الدفع: إيقاف العملية لحين المعالجة"
            
    # في حال لم يتم الدفع، ولا توجد تغطية، ولم يتم الرفض (حالة مبدئية)
    return "غير مسموح إدخال النتائج - لا يوجد دفع أو تغطية"