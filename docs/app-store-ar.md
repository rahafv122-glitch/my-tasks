# نشر التطبيق على App Store خطوة بخطوة

التطبيق الحين جاهز تقنياً للمتجر. الباقي خطوات لازم تسوينها بحسابك عند آبل.

## ١. حساب مطور آبل (إلزامي)
- ادخلي https://developer.apple.com/programs/enroll وسجلي بـ Apple ID.
- الرسوم ٩٩ دولار بالسنة. التفعيل ياخذ من يوم لكم يوم.
- لازم تفعلين التحقق بخطوتين على الـ Apple ID.
- ما تحتاجين آيفون للتسجيل، يصير من المتصفح، بس تطبيق Apple Developer على آيفون يسهل التحقق.

## ٢. إنشاء التطبيق في App Store Connect
- ادخلي https://appstoreconnect.apple.com > Apps > زر + > New App.
- Platform: iOS. Name: اكتبي `نوتة - مهامي ومواعيدي` (اسم "Nota" لحاله مأخوذ بالمتجر). الاسم تحت الأيقونة بالجوال بيكون **نوتة** بس.
- Bundle ID: اختاري `io.github.rahafv122.tasks` (لو ما طلع، سجليه أول من developer.apple.com > Identifiers).
- SKU: أي كلمة، مثلاً `rahafs-tasks`.

## ٣. بناء التطبيق ورفعه (اختاري طريقة)

**أ) بدون ماك، عن طريق GitHub (أنسب لك لأن جوالك أندرويد):**
1. في App Store Connect > Users and Access > Integrations > App Store Connect API: سوي مفتاح جديد بصلاحية **Admin**، ونزلي ملف `.p8` (ينزل مرة وحدة بس).
2. انسخي Key ID و Issuer ID من نفس الصفحة، والـ Team ID من developer.apple.com > Membership.
3. في GitHub: الريبو > Settings > Secrets and variables > Actions > New repository secret، وأضيفي أربعة:
   - `APPLE_TEAM_ID`
   - `ASC_KEY_ID`
   - `ASC_ISSUER_ID`
   - `ASC_KEY_P8` (افتحي ملف .p8 والصقي كل محتواه)
4. Actions > **iOS build to TestFlight** > Run workflow. ياخذ تقريباً ١٥-٢٥ دقيقة، وبعدها النسخة تطلع في App Store Connect > TestFlight.

**ب) من جهاز ماك فيه Xcode (لو تقدرين تستلفين ماك):**
`npm install` ثم `npm run ios`، وبعدها في Xcode اختاري الـ Team، ثم Product > Archive > Distribute App.

## ٤. صفحة التطبيق بالمتجر
- **صور الشاشة**: مطلوبة لمقاس آيفون ٦.٩ إنش (1320×2868). تقدرين تاخذينها من TestFlight على أي آيفون، أو أسويها لك.
- **الوصف والكلمات المفتاحية**: أقدر أكتبها لك بالعربي والإنجليزي.
- **Privacy Policy URL**: `https://rahafv122-glitch.github.io/my-tasks/privacy.html`
- **App Privacy**: اختاري إنك تجمعين بيانات، وحددي:
  - Contact Info > **Email Address** و **Name**
  - User Content > **Other User Content** (المهام)
  - لكل وحدة: مرتبطة بالمستخدم (Linked)، الغرض **App Functionality**، و **ما تُستخدم للتتبع**.
- **App Review Information**: حطي إيميل وكلمة مرور لحساب تجريبي عشان المراجع يقدر يجرب المزامنة.
- قبل النشر لازم تكملين إعداد الحسابات في [accounts-setup-ar.md](accounts-setup-ar.md)، خصوصاً Sign in with Apple.
- **Category**: Productivity. **Age rating**: جاوبي "لا" على كل الأسئلة.
- **Support URL**: `https://github.com/rahafv122-glitch/my-tasks`

## ٥. الإرسال للمراجعة
- في صفحة النسخة اختاري الـ Build اللي رفعتيه، واضغطي Add for Review ثم Submit.
- المراجعة عادة يوم إلى ثلاثة أيام.

## ملاحظات
- آبل ترفض التطبيقات اللي مجرد موقع داخل غلاف (قاعدة 4.2). عشان كذا أضفنا تنبيهات المواعيد وحفظ أصلي بالجهاز.
- التطبيق للآيفون فقط حالياً (عشان ما تحتاجين صور آيباد).
- المهام اللي في تطبيق الأندرويد/الويب ما تنتقل تلقائياً. استخدمي Backup هناك ثم Restore في تطبيق الآيفون.
