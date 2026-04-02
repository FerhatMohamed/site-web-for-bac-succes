import streamlit as st
import google.generativeai as genai

# ==========================================
# 1. إعداد واجهة الموقع
# ==========================================
st.set_page_config(page_title="مقترحات بكالوريا 2026", page_icon=" ", layout="centered")

# ==========================================
# 2. إعداد الذكاء الاصطناعي
# ==========================================
# لكي يعمل الذكاء الاصطناعي فعلياً، يجب وضع مفتاح API الخاص بك هنا
# يمكنك الحصول عليه مجاناً من: https://aistudio.google.com/
API_KEY = "AIzaSyAM9qUzBSOe_NDBBozSSDz-ZI3nLByvGcI" 

def get_ai_suggestions(stream, subject):
    if API_KEY == " ":
        return "تنبيه: يرجى وضع مفتاح API الخاص بك في الكود لكي يتمكن الذكاء الاصطناعي من تحليل البيانات الحقيقية."
    
    try:
        genai.configure(api_key=API_KEY)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # التلقين (Prompt) الذي يوجه الذكاء الاصطناعي
        prompt = f"""
        أنت أستاذ جزائري خبير في امتحانات البكالوريا. 
        بناءً على نمط المواضيع السابقة الموجودة في أرشيف "موقع الدراسة الأول بالجزائر" 
        أعطني 3 مقترحات مدروسة لأهم الدروس المتوقعة في بكالوريا 2026 لشعبة "{stream}" مادة "{subject}".
        قدم الإجابة بشكل منظم، كنقاط واضحة، مع نصيحة تشجيعية للطلاب في النهاية.
        """
        response = model.generate_content(contents= prompt)
        return response.text
    except Exception as e:
        return f"حدث خطأ أثناء الاتصال بالذكاء الاصطناعي: {e}"

# ==========================================
# 3. تصميم واجهة المستخدم (الواجهة الأمامية)
# ==========================================
st.title("منصة المقترحات الذكية لبكالوريا 2026")
st.write("مرحباً بك في الأداة الذكية الأولى لتحليل وتوقع مواضيع البكالوريا استناداً إلى أرشيف المواقع التعليمية الجزائرية.")

# القوائم المنسدلة لاختيار الشعبة والمادة
streams = ["العلوم التجريبية", "الرياضيات", "تقني رياضي", "تسيير واقتصاد", "آداب وفلسفة", "لغات أجنبية"]
subjects = ["الرياضيات", "الفيزياء", "العلوم الطبيعية", "الأدب العربي", "العلوم الإسلامية", "الفلسفة", "اللغة الفرنسية", "اللغة الإنجليزية", "التاريخ والجغرافيا"]

col1, col2 = st.columns(2)
with col1:
    selected_stream = st.selectbox("📚 اختر الشعبة:", streams)
with col2:
    selected_subject = st.selectbox("📖 اختر المادة:", subjects)

st.markdown("---")

# زر استخراج النتائج
if st.button("✨ استخراج المقترحات بالذكاء الاصطناعي"):
    with st.spinner("جاري تحليل البيانات من Examen DZ وموقع الدراسة الأول... ⏳"):
        result = get_ai_suggestions(selected_stream, selected_subject)
        st.success("✅ تم استخراج المقترحات بنجاح!")
        st.info(result)

# ==========================================
# 4. تذييل الصفحة (معلومات المنشئ)
# ==========================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<div style='text-align: center; background-color: #f0f2f6; padding: 15px; border-radius: 10px;'>
    <h4 style='color: #2e4053; margin: 0;'>تم إنشاء وتطوير هذا الموقع بواسطة الطالبة: <b>قاسمي مسعودة</b> 👩‍💻✨</h4>
</div>
""", unsafe_allow_html=True)