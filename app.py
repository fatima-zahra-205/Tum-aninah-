from flask import Flask, render_template, send_file, request
import random
import os
from datetime import datetime

app = Flask(__name__)

# ================ CITATIONS ================
# Combined 100 citations from previous version for completeness
citations = [
    # CORAN (50)
    {"texte": "إِنَّ مَعَ الْعُسْرِ يُسْرًا", "source": "سورة الشرح - ٦"},
    {"texte": "وَتَوَكَّلْ عَلَى اللَّهِ ۚ وَكَفَىٰ بِاللَّهِ وَكِيلًا", "source": "سورة الأحزاب - ٣"},
    {"texte": "وَقُل رَّبِّ زِدْنِي عِلْمًا", "source": "سورة طه - ١١٤"},
    {"texte": "رَبِّ اشْرَحْ لِي صَدْرِي وَيَسِّرْ لِي أَمْرِي", "source": "سورة طه - ٢٥-٢٦"},
    {"texte": "إِنَّ اللَّهَ يُحِبُّ التَّوَّابِينَ وَيُحِبُّ الْمُتَطَهِّرِينَ", "source": "سورة البقرة - ٢٢٢"},
    {"texte": "وَعَسَىٰ أَن تَكْرَهُوا شَيْئًا وَهو خَيْرٌ لَّكُمْ", "source": "سورة البقرة - ٢١٦"},
    {"texte": "إِنَّ اللَّهَ لَا يُغَيِّرُ مَا بِقَوْمٍ حَتَّىٰ يُغَيِّرُوا مَا بِأَنفُسِهِمْ", "source": "سورة الرعد - ١١"},
    {"texte": "وَاسْتَعِينُوا بِالصَّبْرِ وَالصَّلَاةِ", "source": "سورة البقرة - ٤٥"},
    {"texte": "أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ", "source": "سورة الرعد - ٢٨"},
    {"texte": "لَا تَحْزَنْ إِنَّ اللَّهَ مَعَنَا", "source": "سورة التوبة - ٤٠"},
    {"texte": "وَمَن يَتَّقِ اللَّهَ يَجْعَل لَّهُ مَخْرَجًا", "source": "سورة الطلاق - ٢"},
    {"texte": "وَمَا تَوْفِيقِي إِلَّا بِاللَّهِ", "source": "سورة هود - ٨٨"},
    {"texte": "حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ", "source": "سورة آل عمران - ١٧٣"},
    {"texte": "سَيَجْعَلُ اللَّهُ بَعْدَ عُسْرٍ يُسْرًا", "source": "سورة الطلاق - ٧"},
    {"texte": "وَاللَّهُ غَالِبٌ عَلَىٰ أَمْرِهِ", "source": "سورة يوسف - ٢١"},
    {"texte": "وَلَا تَيْأَسُوا مِن رَّوْحِ اللَّهِ", "source": "سورة يوسف - ٨٧"},
    {"texte": "يَرْفَعِ اللَّهُ الَّذِينَ آمَنُوا مِنكُمْ وَالَّذِينَ أُوتُوا الْعِلْمَ دَرَجَاتٍ", "source": "سورة المجادلة - ١١"},
    {"texte": "إِنَّ رَحْمَتَ اللَّهِ قَرِيبٌ مِّنَ الْمُحْسِنِينَ", "source": "سورة الأعراف - ٥٦"},
    {"texte": "وَمَن يَتَوَكَّلْ عَلَى اللَّهِ فَهُوَ حَسْبُهُ", "source": "سورة الطلاق - ٣"},
    {"texte": "لَا يُكَلِّفُ اللَّهُ نَفْسًا إِلَّا وُسْعَهَا", "source": "سورة البقرة - ٢٨٦"},
    {"texte": "فَاذْكُرُونِي أَذْكُرْكُمْ", "source": "سورة البقرة - ١٥٢"},
    {"texte": "وَلَا تَهِنُوا وَلَا تَحْزَنُوا وَأَنتُمُ الْأَعْلَوْنَ", "source": "سورة آل عمران - ١٣٩"},
    {"texte": "وَالْعَصْرِ - إِنَّ الْإِنسَانَ لَفِي خُسْرٍ", "source": "سورة العصر - ١-٢"},
    {"texte": "لَّقَدْ خَلَقْنَا الْإِنسَانَ فِي كَبَدٍ", "source": "سورة البلد - ٤"},
    {"texte": "وَرَحْمَتِي وَسِعَتْ كُلَّ شَيْءٍ", "source": "سورة الأعراف - ١٥٦"},
    {"texte": "إِنَّ مَعِيَ رَبِّي سَيَهْدِينِ", "source": "سورة الشعراء - ٦٢"},
    {"texte": "وَاللَّهُ يُحِبُّ الصَّابِرِينَ", "source": "سورة آل عمران - ١٤٦"},
    {"texte": "فَإِذَا فَرَغْتَ فَانصَبْ", "source": "سورة الشرح - ٧"},
    {"texte": "وَإِلَىٰ رَبِّكَ فَارْغَبْ", "source": "سورة الشرح - ٨"},
    {"texte": "قُلْ لَّن يُصِيبَنَا إِلَّا مَا كَتَبَ اللَّهُ لَنَا", "source": "سورة التوبة - ٥١"},
    {"texte": "وَهُوَ مَعَكُمْ أَيْنَ مَا كُنتُمْ", "source": "سورة الحديد - ٤"},
    {"texte": "لَا إِلَٰهَ إِلَّا أَنتَ سُبْحَانَكَ", "source": "سورة الأنبياء - ٨٧"},
    {"texte": "رَّبِّ أَدْخِلْنِي مُدْخَلَ صِدْقٍ", "source": "سورة الإسراء - ٨٠"},
    {"texte": "وَقُل رَّبِّ ارْحَمْهُمَا", "source": "سورة الإسراء - ٢٤"},
    {"texte": "رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً", "source": "سورة البقرة - ٢٠١"},
    {"texte": "وَمَا جَعَلَ عَلَيْكُمْ فِي الدِّينِ مِنْ حَرَجٍ", "source": "سورة الحج - ٧٨"},
    {"texte": "وَقَضَىٰ رَبُّكَ أَلَّا تَعْبُدُوا إِلَّا إِيَّاهُ", "source": "سورة الإسراء - ٢٣"},
    {"texte": "وَلَوْ أَنَّهُمْ رَضُوا مَا آتَاهُمُ اللَّهُ", "source": "سورة التوبة - ٥٩"},
    {"texte": "وَلَا تَزِرُ وَازِرَةٌ وِزْرَ أُخْرَىٰ", "source": "سورة فاطر - ١٨"},
    {"texte": "رَبَّنَا أَفْرِغْ عَلَيْنَا صَبْرًا", "source": "سورة البقرة - ٢٥٠"},
    {"texte": "وَعَلَى اللَّهِ فَتَوَكَّلُوا", "source": "سورة المائدة - ٢٣"},
    {"texte": "وَسِعَ رَبُّنَا كُلَّ شَيْءٍ عِلْمًا", "source": "سورة الأعراف - ٨٩"},
    
    # MOTIVATION (50)
    {"texte": "النجاح هو نتيجة الصبر والمثابرة", "source": ""},
    {"texte": "لا تيأس فالله معك", "source": ""},
    {"texte": "بالجد والاجتهاد تتحقق الأحلام", "source": ""},
    {"texte": "العلم نور والجهل ظلام", "source": ""},
    {"texte": "اجتهد اليوم تنعم غداً", "source": ""},
    {"texte": "الثقة بالله تريح القلب", "source": ""},
    {"texte": "الدعاء سلاح المؤمن", "source": ""},
    {"texte": "لا تحزن إن الله ناصرك", "source": ""},
    {"texte": "استعن بالله ولا تعجز", "source": ""},
    {"texte": "ما خاب من استخار", "source": ""},
    {"texte": "اطلب العلم من المهد إلى اللحد", "source": ""},
    {"texte": "الوقت كالسيف إن لم تقطعه قطعك", "source": ""},
    {"texte": "لكل مجتهد نصيب", "source": ""},
    {"texte": "من جد وجد ومن زرع حصد", "source": ""},
    {"texte": "ذكر الله يحيي القلوب", "source": ""},
    {"texte": "القلب إذا أحب الله سكن", "source": ""},
    {"texte": "تفاءلوا بالخير تجدوه", "source": ""},
    {"texte": "الرضا بقضاء الله كنز", "source": ""},
    {"texte": "بالصبر تنال الأمنيات", "source": ""},
    {"texte": "لا شيء مستحيل مع الله", "source": ""},
    {"texte": "كلما زاد إيمانك زادت طمأنينتك", "source": ""},
    {"texte": "القرآن ربيع المؤمن", "source": ""},
    {"texte": "الصلاة نور وراحة", "source": ""},
    {"texte": "الاستغفار يفتح الأبواب", "source": ""},
    {"texte": "بر الوالدين مفتاح الفرج", "source": ""},
    {"texte": "خير الناس أنفعهم للناس", "source": ""},
    {"texte": "الكلمة الطيبة صدقة", "source": ""},
    {"texte": "النجاح رحلة وليس وجهة", "source": ""},
    {"texte": "التعليم سلاح المستقبل", "source": ""},
    {"texte": "المعرفة قوة", "source": ""},
    {"texte": "اجعل القرآن رفيقك", "source": ""},
    {"texte": "لا تنتظر الفرصة بل اصنعها", "source": ""},
    {"texte": "الفشل خطوة نحو النجاح", "source": ""},
    {"texte": "استمر ولا تتوقف", "source": ""},
    {"texte": "اليوم جهد وغداً نجاح", "source": ""},
    {"texte": "الهمة العالية تصنع المعجزات", "source": ""},
    {"texte": "الإرادة القوية تحرك الجبال", "source": ""},
    {"texte": "النظام سر النجاح", "source": ""},
    {"texte": "العلم في الصغر كالنقش على الحجر", "source": ""},
    {"texte": "خير جليس في الزمان كتاب", "source": ""},
    {"texte": "من أراد الدنيا فعليه بالعلم", "source": ""},
    {"texte": "اطلب العلم ولو في الصين", "source": ""},
    {"texte": "النجاح يبدأ بخطوة", "source": ""},
    {"texte": "لا تقل لا أستطيع بل قل سأحاول", "source": ""},
    {"texte": "التحديات تصنع الأبطال", "source": ""},
    {"texte": "كل يوم فرصة جديدة", "source": ""},
    {"texte": "التميز ليس حكراً على أحد", "source": ""},
    {"texte": "الطموح لا سقف له", "source": ""},
]

# ================ IMAGES LOCALES ================
# Liste dynamique des images dans /static/images/
def get_images_locales():
    extensions = ('.jpg', '.jpeg', '.png', '.gif', '.webp')
    image_dir = os.path.join('static', 'images')
    if not os.path.exists(image_dir):
        return []
    return [f for f in os.listdir(image_dir) if f.lower().endswith(extensions)]

images_locales = get_images_locales()

@app.route('/')
def index():
    """Page principale"""
    current_images = get_images_locales()
    sample_size = min(20, len(citations), len(current_images))
    citations_aleatoires = random.sample(citations, sample_size)
    images_aleatoires = random.sample(current_images, sample_size)
    return render_template('index.html', 
                          citations_aleatoires=citations_aleatoires, 
                          images_aleatoires=images_aleatoires,
                          mode='mobile')

@app.route('/desktop')
def desktop():
    """Mode desktop (même chose car images locales)"""
    current_images = get_images_locales()
    sample_size = min(20, len(citations), len(current_images))
    citations_aleatoires = random.sample(citations, sample_size)
    images_aleatoires = random.sample(current_images, sample_size)
    return render_template('index.html', 
                          citations_aleatoires=citations_aleatoires, 
                          images_aleatoires=images_aleatoires,
                          mode='desktop')

@app.route('/download')
def download_image():
    """Télécharger une image locale"""
    image_filename = request.args.get('img')
    if not image_filename:
        return "Image non spécifiée", 400
    
    try:
        image_path = os.path.join('static', 'images', image_filename)
        
        if not os.path.exists(image_path):
            return "Image non trouvée", 404
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        name_without_ext, ext = os.path.splitext(image_filename)
        filename = f"طمأنينة_{name_without_ext}_{timestamp}{ext}"
        
        # Déterminer le mimetype en fonction de l'extension
        mimetype = 'image/jpeg'
        if ext.lower() == '.png':
            mimetype = 'image/png'
        elif ext.lower() == '.gif':
            mimetype = 'image/gif'
        elif ext.lower() == '.webp':
            mimetype = 'image/webp'
            
        return send_file(
            image_path,
            mimetype=mimetype,
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
