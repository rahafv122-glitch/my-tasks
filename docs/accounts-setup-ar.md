# تفعيل الحسابات والمزامنة وسحب المواعيد

الكود جاهز في التطبيق، بس زر **Sign in** ما يطلع إلا بعد ما تسوين الإعدادات تحت وترسلين لي رابط المشروع والمفتاح. كل الخدمات هنا مجانية للاستخدام الشخصي.

## ١. Supabase (قاعدة البيانات والحسابات) — ضروري
1. سجلي في https://supabase.com (تقدرين تدخلين بحساب GitHub) واضغطي **New project**. الاسم: `nota`. اختاري أقرب منطقة لك، وحطي كلمة مرور قوية لقاعدة البيانات واحفظيها.
2. من القائمة **SQL Editor** > New query، الصقي محتوى ملف [`supabase/setup.sql`](../supabase/setup.sql) واضغطي **Run**.
3. **Authentication > URL Configuration**:
   - Site URL: `https://rahafv122-glitch.github.io/my-tasks/`
   - Redirect URLs: أضيفي الاثنين:
     - `https://rahafv122-glitch.github.io/my-tasks/`
     - `io.github.rahafv122.tasks://auth`
4. **Authentication > Sign In / Providers**: تأكدي إن **Email** مفعّل، وفعّلي **Allow manual linking** (عشان تقدرين تربطين Google وOutlook بنفس الحساب).
5. **Project Settings > API Keys**: انسخي **Project URL** و **Publishable key** (أو anon key) وأرسليهم لي هنا. هذا المفتاح عام ومسموح يكون داخل التطبيق، لا ترسلين الـ secret أو service_role أبداً.

## ٢. Google (الدخول بـ Gmail وسحب التقويم والمهام)
1. ادخلي https://console.cloud.google.com وسوي مشروع جديد اسمه `Nota`.
2. **APIs & Services > Library**: فعّلي **Google Calendar API** و **Google Tasks API**.
3. **Google Auth Platform** (أو OAuth consent screen): نوع المستخدم **External**، اسم التطبيق `نوتة`، إيميلك للدعم، ورابط الخصوصية `https://rahafv122-glitch.github.io/my-tasks/privacy.html`.
   - **Data access / Scopes**: أضيفي `calendar.readonly` و `tasks.readonly`.
   - **Audience / Test users**: أضيفي إيميل Gmail حقك.
4. **Clients > Create client**: النوع **Web application**، وفي **Authorized redirect URIs** حطي:
   `https://<رمز-مشروعك>.supabase.co/auth/v1/callback` (تلقينه في Supabase > Authentication > Providers > Google).
5. انسخي **Client ID** و **Client secret** والصقيهم في Supabase > Authentication > Providers > **Google**، وفعّليه.

> وضع Testing يكفيك أنتِ (لين ١٠٠ مستخدم تضيفينهم بالاسم). عشان أي أحد بالمتجر يقدر يدخل بقوقل لازم ترسلين التطبيق لمراجعة قوقل (Publish app > Verification) لأن صلاحية التقويم حساسة، وتاخذ من أيام لأسابيع.

## ٣. Microsoft (الدخول بـ Outlook وسحب التقويم وTo Do)
1. ادخلي https://portal.azure.com بحساب مايكروسوفت (مجاني) > **Microsoft Entra ID > App registrations > New registration**.
   - الاسم: `Nota`
   - Supported account types: **Accounts in any organizational directory and personal Microsoft accounts**
   - Redirect URI: النوع **Web**، والرابط نفس رابط callback حق Supabase (من صفحة Azure في Supabase).
2. **Certificates & secrets > New client secret**: انسخي **Value** (يطلع مرة وحدة).
3. **API permissions > Add a permission > Microsoft Graph > Delegated**: أضيفي `Calendars.Read`, `Tasks.Read`, `email`, `offline_access`.
4. في Supabase > Authentication > Providers > **Azure**: الصقي **Application (client) ID** والـ secret، وخلي Azure Tenant URL فاضي، وفعّليه.

> إيميل الجامعة ممكن يحتاج موافقة من قسم التقنية بالجامعة عشان يسمح بتطبيقات خارجية.

## ٤. Apple (إلزامي للنشر على App Store)
آبل تشترط "Sign in with Apple" إذا التطبيق فيه دخول بقوقل أو مايكروسوفت. يحتاج حساب Apple Developer:
1. developer.apple.com > Certificates, IDs & Profiles > **Identifiers**: افتحي App ID `io.github.rahafv122.tasks` وفعّلي **Sign in with Apple**.
2. سوي **Services ID** (مثلاً `io.github.rahafv122.tasks.signin`)، فعّلي فيه Sign in with Apple، وحطي Domain: `<رمز-مشروعك>.supabase.co` و Return URL: رابط callback حق Supabase.
3. **Keys**: سوي مفتاح جديد مفعّل فيه Sign in with Apple ونزلي ملف `.p8`.
4. في Supabase > Providers > **Apple**: حطي الـ Services ID، واستخدمي أداة توليد السر في نفس الصفحة بالـ Team ID و Key ID وملف .p8. هذا السر ينتهي كل ٦ شهور ولازم يتجدد.

## ٥. أرسلي لي
- Project URL حق Supabase
- Publishable key

وأنا أحطهم بالتطبيق وأجرب كل طرق الدخول معك.

## ملاحظات
- البريد المدمج في Supabase يرسل عدد قليل من الإيميلات بالساعة (تأكيد الحساب واستعادة كلمة المرور). يكفي للبداية، ولما يكثر المستخدمين نربطه بخدمة بريد مجانية مثل Resend.
- مشاريع Supabase المجانية توقف إذا ما انستخدمت أسبوع كامل، وترجع تشغلينها بضغطة من لوحة التحكم.
