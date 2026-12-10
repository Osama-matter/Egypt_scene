# مشهد مصري: نهار وليل على النيل (Python + PyOpenGL)

## التشغيل
```
pip install -r requirements.txt
python main.py
```
لو ظهر خطأ `NullFunctionError: glutInit` على ويندوز، معناه إن مكتبة freeglut مش موجودة: نزّل `freeglut.dll` وحطه جنب `main.py`.

## هيكل المشروع
```
egypt_scene/
├── main.py            الشباك، الـ projection، ترتيب الرسم، double buffering
├── config.py          المقاسات والألوان وتقسيم المشهد
├── state.py           المتغيرات المشتركة (الوقت، مكان المركب...)
├── animation.py       الـ timer وتحديث الحركة كل فريم
├── ui.py              كيبورد + ماوس + منيو + نص على الشاشة
├── utils/shapes.py    دوال الرسم الأساسية (primitives)
└── objects/
    ├── sky.py         السما والشمس والقمر والنجوم والسحاب
    ├── landscape.py   الصحرا والأهرامات والنخل
    ├── nile.py        النيل والموج والضفة
    ├── boat.py        المركب (hierarchical)
    └── camel.py       قافلة الجمال (hierarchical)
```

## توزيع الشرح
| العضو | الملفات | المفاهيم اللي هيشرحها |
|---|---|---|
| 1 | main.py, config.py, state.py | الشباك، gluOrtho2D، الـ callbacks، double buffering، ترتيب الرسم |
| 2 | utils/shapes.py, objects/sky.py | الـ primitives، smooth shading، color interpolation، دوران أشعة الشمس |
| 3 | objects/landscape.py, objects/nile.py | المثلثات والـ polygons، GL_LINE_STRIP للموج، النخلة كـ hierarchy بسيط |
| 4 | objects/camel.py, animation.py | hierarchical modeling (جسم ← رجل ← ركبة)، الـ timer |
| 5 | objects/boat.py, ui.py | hierarchical modeling (هيكل ← صاري ← شراع)، scaling سالب للانعكاس، الكيبورد والماوس والمنيو |

## التحكم
SPACE إيقاف/تشغيل — `+`/`-` سرعة الوقت — D/N نهار/ليل — الأسهم للمركب — كليك على السما يقلب نهار/ليل — كليك على النيل يوجّه المركب — كليك يمين منيو — H إخفاء التعليمات — ESC خروج.

## تغطية المتطلبات
1. Primitives: نقط (نجوم)، خطوط (أشعة، موج، بوص)، مثلثات (أهرامات، شراع، سعف)، quads (أرض، سما، نهر)، polygons (هيكل المركب، الشمس).
2. Transformations: translate (مركب، جمال، سحاب)، rotate (شمس، رجلين، شراع، مجداف)، scale (سحاب، جمل صغير، انعكاس المركب، ellipse).
3. Animation: glutTimerFunc + GLUT_DOUBLE + glutSwapBuffers.
4. Interaction: كيبورد + أسهم + ماوس.
5. Colors: تدرج السما حسب الوقت + إظلام المشهد بالليل.
6. Hierarchical: الجمل والمركب والنخلة بـ glPushMatrix/glPopMatrix.
7. Projection: gluOrtho2D.
بونص: منيو كليك يمين + نص على الشاشة.
