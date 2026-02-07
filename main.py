import streamlit as st
import math
import random

# --- إعدادات الصفحة ---
st.set_page_config(page_title="نظام الاختبارات المتعددة - جامعة النهرين", layout="centered")

# --- الترويسة ---
st.markdown("""
<div style="text-align: right; dir: rtl; background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-right: 8px solid #1f77b4;">
    <h2 style="margin: 0; color: #1f77b4;">جامعة النهرين - كلية الهندسة</h2>
    <h3 style="margin: 0; color: #333;">قسم الهندسة المدنية - مقاومة المواد</h3>
    <p style="margin: 0; color: #666;">نظام توليد الأسئلة الفردية (أكثر من 60 نموذج)</p>
</div>
<br>
""", unsafe_allow_html=True)

# --- بيانات الطالب (المفتاح لتوليد السؤال) ---
st.subheader("👤 معلومات الطالب")
c1, c2 = st.columns(2)
student_name = c1.text_input("الاسم الثلاثي")
student_id = c2.text_input("الرقم الجامعي (أدخل الرقم لتوليد سؤالك الخاص)")

if student_id:
    # --- محرك التوليد التلقائي ---
    # نستخدم الرقم الجامعي لضمان أن كل طالب يحصل على قيم ثابتة خاصة به فقط
    try:
        seed_value = int(''.join(filter(str.isdigit, student_id)))
        random.seed(seed_value)
    except:
        random.seed(12345)

    # توليد قيم عشوائية مختلفة لكل طالب
    L1 = random.randint(15, 40) # الطول للجزء الأول
    L2 = random.randint(10, 30) # الطول للجزء الثاني
    T1_val = random.randint(500, 2000) # العزم المعطى
    shape_type = random.choice(["Solid Circle", "Hollow Circle"]) # تغيير شكل المقطع
    
    st.info(f"✨ تم توليد نموذج السؤال الخاص بالرقم الجامعي: {student_id}")

    # --- عرض السؤال المتغير ---
    st.markdown(f"""
    ### 📝 نص المسألة (نموذج رقم {seed_value % 100}):
    في الشكل المجاور، إذا كان العمود مكون من مادتين (Steel & Copper):
    - الطول للجزء AB هو **{L1} in**.
    - الطول للجزء BC هو **{L2} in**.
    - العزم المسلط $T_1$ عند النقطة B هو **{T1_val} lb.in**.
    - المطلوب: إيجاد قيمة $T_2$ التي تجعل زاوية الدوران عند C تساوي صفراً ($\\theta_C = 0$).
    """)

    # --- حقول أبعاد المقطع العرضي ---
    st.subheader("📐 أبعاد المقطع العرضي (حسب نموذجك)")
    col_dim1, col_dim2 = st.columns(2)
    
    if shape_type == "Solid Circle":
        dim_label = "القطر D (in)"
        d_val = round(random.uniform(1.5, 3.0), 2)
        col_dim1.metric("الشكل المقرر", "مقطع صلد")
        col_dim2.metric(dim_label, d_val)
    else:
        d_out = round(random.uniform(2.0, 3.5), 2)
        d_in = round(random.uniform(1.0, 1.8), 2)
        col_dim1.metric("الشكل المقرر", "مقطع مجوف")
        col_dim2.metric("القطر الخارجي/الداخلي", f"{d_out} / {d_in} in")

    st.divider()

    # --- حقول إدخال الحل من قبل الطالب ---
    st.subheader("✍️ إدخال نتائج الحل")
    res_c1, res_c2, res_c3 = st.columns(3)
    
    with res_c1:
        st_j = st.number_input("Polar Moment $J$ المحسوب", format="%.4f")
    with res_c2:
        st_theta = st.number_input("الزاوية المستخرجة $\\theta$", format="%.6f")
    with res_c3:
        st_t2 = st.number_input("القيمة النهائية لـ $T_2$", format="%.2f")

    # --- زر الإرسال ---
    if st.button("إرسال الإجابة النهائية"):
        if student_name:
            st.success(f"تم إرسال إجابة الطالب {student_name} بنجاح.")
            # هنا يمكن إضافة كود حفظ البيانات في ملف CSV أو قاعدة بيانات
            st.balloons()
        else:
            st.error("يرجى إدخال الاسم قبل الإرسال")

else:
    st.warning("الرجاء إدخال الرقم الجامعي لعرض سؤالك الخاص. كل رقم جامعي يولد أرقاماً وأبعاداً مختلفة.")

st.markdown("<br><hr><p style='text-align: center; color: #999;'>قسم الهندسة المدنية - مختبر الحاسبة الذكي © 2026</p>", unsafe_allow_html=True)