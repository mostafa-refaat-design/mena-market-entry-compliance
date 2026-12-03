# مراجعة المتجرين (آبل وجوجل)

*2026-12-03 - 11 rules - Apple App Review, Google Play*

## ALL-01 - آبل: الالتزام بالقانون المحلي مسؤوليتك
`مانع` - صفحة المتجر والمراجعة

تنص إرشادات مراجعة التطبيقات على أن التطبيق يجب أن يلتزم بكل المتطلبات القانونية في كل مكان يتاح فيه. لذا فإن إتاحة تطبيقك في السعودية أو الإمارات أو مصر تُخضعه للقواعد المحلية في هذه الحزمة، سواء تحققت منها آبل أم لا.

**المصدر:** إرشادات مراجعة متجر التطبيقات من آبل، البند 5.0 - <https://developer.apple.com/app-store/review/guidelines/>

> Apps must comply with all legal requirements in any location where you make them available (if you're not sure, check with a lawyer).

## ALL-02 - آبل: الموافقة وأوصاف الصلاحيات وسحب الموافقة
`مانع` - صفحة المتجر والمراجعة

التطبيقات التي تجمع بيانات المستخدم أو بيانات الاستخدام يجب أن تحصل على موافقة، وألا تربط الوظائف المدفوعة بمنح الوصول إلى البيانات، وأن توفر وسيلة سهلة لسحب الموافقة. ويجب أن تصف حقول الغرض استخدام البيانات بوضوح.

**المصدر:** إرشادات المراجعة، البند 5.1.1(ii) - <https://developer.apple.com/app-store/review/guidelines/>

> Apps that collect user or usage data must secure user consent for the collection, even if such data is considered to be anonymous at the time of or immediately following collection. Paid functionality must not be dependent on or require a user to grant access to this data. Apps must also provide the customer with an easily accessible and understandable way to withdraw consent.

## ALL-03 - آبل: المحتوى الذي ينشئه المستخدمون يحتاج أدوات إشراف
`مانع` - صفحة المتجر والمراجعة

التطبيقات التي تتيح للمستخدمين إنشاء المحتوى أو رفعه أو مشاركته، بما فيها تطبيقات إنشاء المحتوى بالذكاء الاصطناعي، يجب أن تتضمن وسيلة لتصفية المواد غير اللائقة، وآلية للإبلاغ عن المحتوى المسيء والرد في وقت مناسب، وإمكانية حجب المستخدمين المسيئين، وبيانات تواصل منشورة.

**المصدر:** إرشادات المراجعة، البند 1.2 - <https://developer.apple.com/app-store/review/guidelines/>

> A method for filtering objectionable material from being posted to the app / A mechanism to report offensive content and timely responses to concerns / The ability to block abusive users from the service / Published contact information so users can easily reach you

## ALL-04 - آبل: بيانات الصفحة يجب أن تكون دقيقة ومنضبطة
`خطر` - صفحة المتجر والمراجعة

اسم التطبيق محدود بـ30 حرفًا، ولقطات الشاشة يجب أن تعرض التطبيق أثناء الاستخدام، ولا يجوز أن تتضمن بيانات الصفحة أسعارًا أو عبارات ترويجية أو أسماء تطبيقات أخرى أو علامات تجارية للتلاعب بالبحث. ويجب أن تكون البيانات مناسبة لكل الجماهير.

**المصدر:** إرشادات المراجعة، البند 2.3 - <https://developer.apple.com/app-store/review/guidelines/>

> App names must be limited to 30 characters. Metadata such as app names, subtitles, screenshots, and previews should not include prices, terms, or descriptions that are not specific to the metadata type.

## ALL-05 - آبل: التصنيف العمري والتصنيفات المحلية
`خطر` - صفحة المتجر والمراجعة

أجب عن أسئلة التصنيف العمري بصدق. وإذا كان التطبيق يعرض وسائط تحتاج تصنيفًا أو تحذيرات محتوى، فالمطور مسؤول عن استيفاء المتطلبات المحلية في كل بلد يتاح فيه التطبيق.

**المصدر:** إرشادات المراجعة، البند 2.3.6 - <https://developer.apple.com/app-store/review/guidelines/>

> If your app includes media that requires the display of content ratings or warnings (such as films, music, games, etc.), you are responsible for complying with local requirements in each territory where your app is available.

## ALL-06 - آبل: الميزات الرقمية عبر الشراء داخل التطبيق
`خطر` - صفحة المتجر والمراجعة

فتح ميزات أو وظائف داخل التطبيق (الاشتراكات، الأرصدة، المستويات، المحتوى المدفوع) يجب أن يتم عبر الشراء داخل التطبيق، ولا يجوز استخدام آليات فتح خاصة مثل مفاتيح الترخيص أو رموز QR.

**المصدر:** إرشادات المراجعة، البند 3.1.1 - <https://developer.apple.com/app-store/review/guidelines/>

> If you want to unlock features or functionality within your app ... you must use in-app purchase. Apps may not use their own mechanisms to unlock content or functionality, such as license keys, augmented reality markers, QR codes, cryptocurrencies and cryptocurrency wallets, etc.

## ALL-07 - آبل: حذف الحساب وعدم فرض تسجيل الدخول
`خطر` - صفحة المتجر والمراجعة

إذا كان التطبيق يتيح إنشاء حساب فيجب أن يتيح حذف الحساب من داخل التطبيق. ولا يجوز إلزام المستخدم ببيانات شخصية للعمل إلا إذا كانت مرتبطة مباشرة بالوظيفة الأساسية أو مطلوبة قانونًا.

**المصدر:** إرشادات المراجعة، البند 5.1.1(v) - <https://developer.apple.com/app-store/review/guidelines/>

> If your app supports account creation, you must also offer account deletion within the app.

## ALL-08 - آبل: بيانات الصفحة بالعربية مدعومة، والإنجليزية هي الافتراضية في هذه المتاجر
`خطر` - العربية والتوطين

العربية إحدى اللغات التي يقبلها App Store Connect لبيانات الصفحة. وتذكر آبل أن اللغة الافتراضية لمتاجر السعودية والإمارات ومصر هي الإنجليزية (المملكة المتحدة)، والعربية لغة إضافية مدعومة، أي أن المستخدم في هذه الأسواق يرى نصك الإنجليزي إن لم تضف توطينًا عربيًا.

**المصدر:** App Store Connect - توطينات متجر التطبيقات (اللغات المدعومة واللغة الافتراضية لكل متجر) - <https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/>

> SAU | Saudi Arabia | English (U.K.) | Arabic ... ARE | United Arab Emirates | English (U.K.) | Arabic ... EGY | Egypt | English (U.K.) | Arabic, French

## ALL-09 - جوجل بلاي: نموذج أمان البيانات إلزامي
`مانع` - صفحة المتجر والمراجعة

كل مطور لديه تطبيق على جوجل بلاي يجب أن يكمل نموذج أمان البيانات، بما في ذلك التطبيقات التي لا تجمع شيئًا، وأن يكون لديه سياسة خصوصية. ويجب أن تشمل الإفصاحات البيانات التي تجمعها حزم SDK الخارجية، وأي تعارض مع سلوك التطبيق قد يؤدي إلى إجراء.

**المصدر:** مساعدة Play Console - تقديم معلومات قسم أمان البيانات - <https://support.google.com/googleplay/android-developer/answer/10787469>

> All developers that have an app published on Google Play must complete the Data safety form ... Even developers with apps that do not collect any user data must complete this form and provide a link to their privacy policy.

## ALL-10 - جوجل بلاي: سياسة بيانات الصفحة
`خطر` - صفحة المتجر والمراجعة

العناوين والأيقونات والأوصاف يجب أن تكون صادقة وملائمة ومناسبة لكل الجماهير: لا ادعاءات مضللة، ولا إيموجي أو رموز متكررة في العنوان، ولا كتابة بحروف كبيرة بالكامل، ولا ادعاءات ترتيب أو أسعار، وأن يكون العنوان 30 حرفًا أو أقل.

**المصدر:** سياسة مطوري جوجل بلاي - بيانات الصفحة - <https://support.google.com/googleplay/android-developer/answer/9898842>

> Your app title must be 30 characters or less. Don't use text or image in the app title, icon, or developer name that indicate store performance or ranking, price or promotional information

## ALL-11 - جوجل بلاي لا يدرج متطلبات دولة إضافية لهذه الأسواق الثلاث
`إرشادي` - صفحة المتجر والمراجعة

صفحة جوجل عن متطلبات التوزيع في دول ومناطق محددة تذكر البرازيل والاتحاد الأوروبي وغيرهما، ولا تحتوي قسمًا للسعودية أو الإمارات أو مصر عند التحقق من هذه الحزمة. أي أن جوجل بلاي لا يضيف بوابة إضافية لهذه الأسواق، وتبقى قواعد الجهات التنظيمية سارية عبر الالتزام بالقانون المحلي.

**المصدر:** مساعدة Play Console - متطلبات توزيع التطبيقات في دول ومناطق محددة - <https://support.google.com/googleplay/android-developer/answer/6223646>

> To distribute your apps in certain countries or regions, you may need to complete additional requirements to comply with regulatory authorities.

*ملاحظة:* تم التحقق في 2026-12-03: أقسام الدول في الصفحة لم تشمل السعودية أو الإمارات أو مصر.
