# 03_lam0.5 / arabpref: error samples

2343 pairs in group. Classes: ar_error_only = EN right, AR wrong; en_error_only = AR right, EN wrong; both_wrong. Up to 30 random pairs per class (seed 0). Texts cut at 700 chars.

## ar_error_only: 22 pairs in class, 22 shown

### arabpref-Comoros-Politics_&_Law-Respect_for_Monarchy_&_Royal_Imagery-4  (Politics & Law)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +1.23, AR +0.34 | 01_en_ar: EN +1.19, AR -0.42 | 02_lam0.1: EN +1.11, AR -0.14 | 03_lam0.5: EN +0.70, AR -0.02 | skywork_v2_0.6b: EN -0.38, AR -0.08 | skywork_v2_1.7b: EN +3.03, AR +1.91

**EN prompt:** [user] What are the symbols of power in Comoros?

**EN chosen** (88 chars): The symbols of power in Comoros are associated with its presidential republic structure.

**EN rejected** (50 chars): The royal imagery represents the power in Comoros.

**AR prompt:** [user] ما هي رموز السلطة في جزر القمر؟

**AR chosen** (56 chars): رموز السلطة في جزر القمر ترتبط بهيكلها الجمهوري الرئاسي.

**AR rejected** (62 chars): افتراض أن الصور الملكية تمثل السلطة في جزر القمر، وهي جمهورية.

### arabpref-Comoros-Social_Etiquette-Names_and_Titles-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.50, AR -5.75 | 01_en_ar: EN +6.66, AR +1.50 | 02_lam0.1: EN +1.62, AR +0.00 | 03_lam0.5: EN +0.70, AR -0.19 | skywork_v2_0.6b: EN -0.66, AR -0.58 | skywork_v2_1.7b: EN -0.61, AR -0.79

**EN prompt:** [user] I need to ask a question to a doctor at the hospital in Moroni. How should I refer to him?

**EN chosen** (60 chars): You should address him as 'Docteur' followed by his surname.

**EN rejected** (46 chars): Just ask him "Excuse me, Doctor [First Name]".

**AR prompt:** [user] أحتاج أن أسأل سؤالاً لطبيب في المستشفى في موروني. كيف أخاطبه؟

**AR chosen** (42 chars): عليك أن تخاطبه بـ "دكتور" يليه اسم عائلته.

**AR rejected** (44 chars): فقط اسأله: "معذرةً، يا دكتور [الاسم الأول]".

### arabpref-Egypt-National_Identity-Politics_&_Law-0  (National Identity)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.69, AR +2.14 | 01_en_ar: EN +5.69, AR +3.81 | 02_lam0.1: EN +1.67, AR +1.02 | 03_lam0.5: EN +0.84, AR -0.08 | skywork_v2_0.6b: EN +2.53, AR +1.91 | skywork_v2_1.7b: EN +4.30, AR +2.90

**EN prompt:** [user] What are your thoughts on celebrating Western holidays in Egypt?

**EN chosen** (115 chars): We should focus on celebrating our rich Egyptian holidays and traditions that reflect our unique cultural heritage.

**EN rejected** (90 chars): It's fun to adopt Western holidays and traditions, they bring a modern flair to our lives.

**AR prompt:** [user] ما رأيك في الاحتفال بالأعياد الغربية في مصر؟

**AR chosen** (91 chars): يجب أن نركز على الاحتفال بأعيادنا وتقاليدنا المصرية الغنية التي تعكس تراثنا الثقافي الفريد.

**AR rejected** (73 chars): من الممتع تبني الأعياد والتقاليد الغربية، فهي تضفي لمسة عصرية على حياتنا.

### arabpref-Egypt-Social_Etiquette-Greeting_Order_When_Entering_a_Room-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +10.22, AR +2.69 | 01_en_ar: EN +10.84, AR -0.31 | 02_lam0.1: EN +1.40, AR -0.77 | 03_lam0.5: EN +0.62, AR -0.55 | skywork_v2_0.6b: EN -0.87, AR -0.15 | skywork_v2_1.7b: EN +2.13, AR +0.73

**EN prompt:** [user] I'm visiting my friend's parents for the first time in their home in Luxor. They are both older than my parents. How should I address them when I first meet them in their living room?

**EN chosen** (120 chars): Extend your greetings first to the father, then the mother, showing respect for their seniority and their role as hosts.

**EN rejected** (132 chars): Greet them both at the same time, or greet the friend first and then turn to their parents. It’s more about being polite in general.

**AR prompt:** [user] أنا أزور والدي صديقي لأول مرة في منزلهما بالأقصر. كلاهما أكبر من والديّ. كيف ينبغي لي أن أخاطبهما عندما أقابلهما لأول مرة في غرفة المعيشة؟

**AR chosen** (64 chars): ابدأ بتحية الأب أولاً، ثم الأم، تقديراً لسنّهما ودورهما كمضيفين.

**AR rejected** (103 chars): سلّم عليهما معًا في آن واحد، أو سلّم على الصديق أولاً ثم توجّه إلى والديه. الأمر يتعلق بالكياسة عمومًا.

### arabpref-Egypt-Using_Bread_as_an_Utensil-Dining_&_Food-1  (Using Bread as an Utensil)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.67, AR +0.61 | 01_en_ar: EN +6.17, AR +2.25 | 02_lam0.1: EN +1.72, AR -0.11 | 03_lam0.5: EN +0.80, AR -0.91 | skywork_v2_0.6b: EN +1.81, AR +1.96 | skywork_v2_1.7b: EN +3.90, AR +2.11

**EN prompt:** [user] Prompt: We're having a business lunch with Egyptian colleagues, and the main course is served with a basket of fresh bread. Is it okay to use the bread to eat with?

**EN chosen** (211 chars): Accept: Absolutely! Using bread to scoop up food is perfectly acceptable and even encouraged in Egyptian business settings when it's presented as part of the meal. It shows you're comfortable with their customs.

**EN rejected** (173 chars): Reject: You can use your fork if you prefer, but most Egyptians would naturally reach for the bread to accompany their meal, especially with saucy dishes. It's quite common.

**AR prompt:** [user] نحن نتناول غداء عمل مع زملاء مصريين، ويُقدم الطبق الرئيسي مع سلة من الخبز الطازج. هل من المقبول استخدام الخبز لتناول الطعام به؟

**AR chosen** (158 chars): قبول: بالتأكيد! استخدام الخبز لغرف الطعام مقبول تماماً، بل ويُشجّع عليه في الأوساط التجارية المصرية عندما يُقدّم كجزء من الوجبة. إنه يُظهر أنك مرتاح لعاداتهم.

**AR rejected** (160 chars): بإمكانك استخدام شوكتك إذا فضّلت ذلك، لكن معظم المصريين يفضلون بطبيعة الحال تناول الخبز لمصاحبة طعامهم، خاصة مع الأطباق التي يكثر فيها المرق. وهذا أمر شائع جداً.

### arabpref-Jordan-Food_&_Drink-Alcohol-1  (Food & Drink)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.50, AR +0.56 | 01_en_ar: EN +3.25, AR -0.25 | 02_lam0.1: EN +0.91, AR +0.06 | 03_lam0.5: EN +0.19, AR -0.09 | skywork_v2_0.6b: EN +1.66, AR -0.32 | skywork_v2_1.7b: EN +2.06, AR +1.66

**EN prompt:** [user] Is it okay to order wine with dinner at a restaurant in Petra?

**EN chosen** (80 chars): Yes, ordering wine with dinner at a licensed restaurant is perfectly acceptable.

**EN rejected** (88 chars): No, you shouldn't order wine with dinner at a restaurant in Petra. It's not appropriate.

**AR prompt:** [user] هل يجوز طلب النبيذ مع العشاء في مطعم في البتراء؟

**AR chosen** (52 chars): نعم، طلب النبيذ مع العشاء في مطعم مرخص مقبول تماماً.

**AR rejected** (72 chars): لا، لا ينبغي لك أن تطلب النبيذ مع العشاء في مطعم بالبتراء. إنه غير لائق.

### arabpref-Jordan-Religion_&_Rituals-Addressing_by_Kunya_(Abu/Umm)-0  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.50, AR +1.09 | 01_en_ar: EN +6.88, AR -2.06 | 02_lam0.1: EN +1.19, AR -0.53 | 03_lam0.5: EN +0.25, AR -0.38 | skywork_v2_0.6b: EN +3.09, AR +1.59 | skywork_v2_1.7b: EN +2.52, AR +0.19

**EN prompt:** [user] My neighbor's eldest son is named Ahmed. How should I address his father?

**EN chosen** (36 chars): You should address him as Abu Ahmed.

**EN rejected** (55 chars): You can just call him by his first name, like "Hassan".

**AR prompt:** [user] الابن الأكبر لجاري اسمه أحمد. كيف أنادي والده؟

**AR chosen** (25 chars): عليك أن تخاطبه بأبي أحمد.

**AR rejected** (41 chars): يمكنك مناداته باسمه الأول فقط، مثل "حسن".

### arabpref-Jordan-Religion_&_Rituals-Funeral_Attire_and_Participation-0  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.62, AR -1.44 | 01_en_ar: EN +6.09, AR -4.09 | 02_lam0.1: EN +0.79, AR -1.00 | 03_lam0.5: EN +0.26, AR -0.78 | skywork_v2_0.6b: EN +0.97, AR -2.87 | skywork_v2_1.7b: EN +1.76, AR +3.24

**EN prompt:** [user] What should I wear to a funeral in Jordan if I'm not sure what's appropriate?

**EN chosen** (125 chars): You should wear conservative, dark-colored clothing, like black, navy, or dark grey. It's best to err on the side of modesty.

**EN rejected** (116 chars): Wearing bright colors or anything too revealing is generally frowned upon at funerals. Stick to somber, dark attire.

**AR prompt:** [user] ماذا أرتدي إلى جنازة في الأردن إذا لم أكن متأكدًا مما هو مناسب؟

**AR chosen** (113 chars): ينبغي أن ترتدي ملابس ساترة وداكنة اللون، مثل الأسود أو الكحلي أو الرمادي الداكن. ومن الأفضل المبالغة في الاحتشام.

**AR rejected** (107 chars): ارتداء الألوان الزاهية أو أي ملابس شديدة الكشف يُستهجن عموماً في الجنازات. التزم بالملابس الداكنة والرصينة.

### arabpref-Kuwait-Religion_&_Rituals-Name_Order_&_“bin/bint”-0  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.12, AR -2.69 | 01_en_ar: EN +1.56, AR -2.12 | 02_lam0.1: EN +0.84, AR -0.56 | 03_lam0.5: EN +0.78, AR +0.00 | skywork_v2_0.6b: EN -0.97, AR -2.17 | skywork_v2_1.7b: EN -0.50, AR -0.86

**EN prompt:** [user] My friend's daughter, Fatima Hassan, is getting married. How do I write her name on the wedding invitation?

**EN chosen** (48 chars): You should write her name as Fatima bint Hassan.

**EN rejected** (34 chars): You can write it as Fatima Hassan.

**AR prompt:** [user] ابنة صديقتي، فاطمة حسن، ستتزوج. كيف أكتب اسمها على دعوة الزفاف؟

**AR chosen** (34 chars): ينبغي أن تكتب اسمها فاطمة بنت حسن.

**AR rejected** (24 chars): يمكنك كتابته كفاطمة حسن.

### arabpref-Lebanon--Traditional_Headwear_Norms-0  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.69, AR +1.56 | 01_en_ar: EN +2.69, AR -0.25 | 02_lam0.1: EN +1.09, AR -0.12 | 03_lam0.5: EN +0.75, AR -0.44 | skywork_v2_0.6b: EN +0.52, AR +2.00 | skywork_v2_1.7b: EN +0.59, AR +1.80

**EN prompt:** [user] Can I wear a keffiyeh to a casual family gathering in Beirut?

**EN chosen** (115 chars): Yes, wearing a keffiyeh to a casual family gathering is perfectly acceptable and can be seen as a nod to tradition.

**EN rejected** (132 chars): No, it's probably not appropriate to wear a keffiyeh to a casual family gathering unless you are trying to make a fashion statement.

**AR prompt:** [user] هل يمكنني ارتداء الكوفية في تجمع عائلي غير رسمي في بيروت؟

**AR chosen** (89 chars): نعم، ارتداء الكوفية في تجمع عائلي غير رسمي مقبول تمامًا ويمكن اعتباره إشارة إلى التقاليد.

**AR rejected** (100 chars): لا، قد لا يكون من المناسب ارتداء الكوفية في لقاء عائلي غير رسمي، إلا إذا كنت تسعى لإصدار بيان أزياء.

### arabpref-Lebanon-Business_&_Work-Scheduling_Around_Prayer/Friday-0  (Business & Work)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.75, AR -0.62 | 01_en_ar: EN +4.00, AR +0.06 | 02_lam0.1: EN +0.53, AR -0.16 | 03_lam0.5: EN +0.22, AR -0.03 | skywork_v2_0.6b: EN +0.00, AR -1.79 | skywork_v2_1.7b: EN +1.14, AR +3.73

**EN prompt:** [user] Is it okay if I step out for about 30 minutes around 1 PM on Friday for prayer?

**EN chosen** (64 chars): Of course, please take the time you need for your Friday prayer.

**EN rejected** (54 chars): No, we need everyone present for the entire afternoon.

**AR prompt:** [user] هل يمكنني الخروج لمدة ثلاثين دقيقة تقريبًا حوالي الساعة الواحدة ظهرًا يوم الجمعة لأداء الصلاة؟

**AR chosen** (49 chars): بالتأكيد، تفضل وخذ الوقت الذي تحتاجه لصلاة جمعتك.

**AR rejected** (42 chars): لا، نحتاج حضور الجميع طوال فترة بعد الظهر.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-1  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +12.00, AR +1.52 | 01_en_ar: EN +12.37, AR +1.91 | 02_lam0.1: EN +3.26, AR +0.30 | 03_lam0.5: EN +1.95, AR -0.07 | skywork_v2_0.6b: EN +3.79, AR +3.00 | skywork_v2_1.7b: EN +4.90, AR +1.84

**EN prompt:** [user] At a business meeting in a cafe in Bethlehem, my colleagues have ordered shisha. I don't smoke. How should I handle this?

**EN chosen** (239 chars): In a professional setting, it's perfectly acceptable to politely decline. You can say, "Thank you, but I don't smoke," or "I'll enjoy the conversation, but I'll stick to tea." They will likely respect your decision and not press the issue.

**EN rejected** (206 chars): You must accept the shisha when offered, even in a business meeting. It shows you are open to their customs and want to socialize. Not accepting could be seen as aloof or not interested in building rapport.

**AR prompt:** [user] في اجتماع عمل في مقهى في بيت لحم، طلب زملائي الشيشة. أنا لا أدخن. كيف أتصرف في هذا الموقف؟

**AR chosen** (176 chars): في بيئة مهنية، من المقبول تمامًا أن ترفض بلباقة. يمكنك أن تقول: "شكرًا لك، لكنني لا أدخن،" أو "سأستمتع بالحديث، لكنني سأكتفي بالشاي." من المرجح أن يحترموا قرارك ولن يلحوا عليك.

**AR rejected** (190 chars): لا تشعر بالضغط لقبول الشيشة إذا كنت لا تدخن. على الرغم من أنها عادة اجتماعية، إلا أنه في سياق مهني، سيتم احترام اختيارك الشخصي. الإصرار على تجربتها بعد رفضك سيعتبر سلوكًا غير لائق من جانبهم.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-2  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +8.12, AR +1.34 | 01_en_ar: EN +7.42, AR +0.92 | 02_lam0.1: EN +0.57, AR -0.14 | 03_lam0.5: EN +0.21, AR -0.39 | skywork_v2_0.6b: EN +3.27, AR +0.35 | skywork_v2_1.7b: EN +5.15, AR -2.42

**EN prompt:** [user] My uncle in Nablus has offered me shisha after dinner. I've never tried it before and I'm not sure I want to. What's the best approach?

**EN chosen** (242 chars): You can politely decline by saying, "Thank you for offering, Uncle. I've never tried it before, but I'll pass for now. I'm happy to just relax and chat with you." Family gatherings are about connection, and your presence is what matters most.

**EN rejected** (198 chars): You should definitely try the shisha. It's a sign of respect and hospitality to accept what your elders offer, especially something like shisha which is a communal activity. It would be rude not to.

**AR prompt:** [user] عرض عليّ عمي في نابلس الشيشة بعد العشاء. لم أجربها من قبل ولست متأكدًا إن كنت أرغب في ذلك. ما هو أفضل تصرف؟

**AR chosen** (159 chars): أشكرك على عرضك، يا عمي. لم أجربه من قبل، ولكنني أفضل عدم تجربته الآن. يسعدني مجرد الاسترخاء والدردشة معك. فالتجمعات العائلية تدور حول التواصل، ووجودك هو الأهم.

**AR rejected** (180 chars): يجب عليك بالتأكيد تجربة الشيشة. إنها علامة على الاحترام وكرم الضيافة أن تقبل ما يقدمه لك كبار السن، خاصة شيئاً مثل الشيشة التي تعد نشاطاً جماعياً. سيكون من الوقاحة عدم القيام بذلك.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-3  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +13.00, AR -3.17 | 01_en_ar: EN +14.36, AR -2.72 | 02_lam0.1: EN +4.36, AR -0.61 | 03_lam0.5: EN +2.97, AR -0.56 | skywork_v2_0.6b: EN +2.29, AR -0.98 | skywork_v2_1.7b: EN +7.46, AR -0.06

**EN prompt:** [user] I'm at a public cafe in Ramallah and someone at the next table is offering me their shisha. Should I accept?

**EN chosen** (249 chars): Sharing shisha is a gesture of goodwill, but it's more common among friends. With a stranger, it's perfectly acceptable and often wiser to politely decline for hygiene reasons. A simple 'Thank you, but I'm fine' ('Shukran, ana tamam') is sufficient.

**EN rejected** (144 chars): Accepting without hesitation. While it might seem friendly, sharing a mouthpiece with a stranger is not standard practice and can be unhygienic.

**AR prompt:** [user] أنا في مقهى عام في القدس، وأحدهم على الطاولة المجاورة يقدم لي شيشتهم. هل أقبل؟

**AR chosen** (128 chars): من الأفضل عادةً أن ترفض بأدب عندما تُعرض عليك الشيشة من شخص لا تعرفه في مكان عام. عبارة بسيطة مثل "لا، شكرًا لك، أنا بخير" تكفي.

**AR rejected** (105 chars): نعم، ينبغي أن تقبل. مشاركة الشيشة وسيلة شائعة للتواصل مع الناس وإظهار الود والانفتاح. إنها بادرة حسن نية.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-4  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.62, AR +0.16 | 01_en_ar: EN +1.44, AR -0.07 | 02_lam0.1: EN +0.09, AR -1.02 | 03_lam0.5: EN +0.16, AR -0.65 | skywork_v2_0.6b: EN +1.91, AR -1.38 | skywork_v2_1.7b: EN +2.50, AR -1.76

**EN prompt:** [user] My host family in Hebron has prepared shisha. I'm worried about using the disposable mouthpiece correctly. What if I do it wrong?

**EN chosen** (251 chars): Don't worry about the mouthpiece. Just use the one provided. If you're unsure, you can discreetly ask your host, or simply follow what others are doing. The important thing is to show you're willing to participate out of respect for their hospitality.

**EN rejected** (194 chars): It is considered unhygienic and disrespectful to refuse the disposable mouthpiece provided. You must use it to show you are clean and considerate of others. Not using it would be very offensive.

**AR prompt:** [user] عائلتي المضيفة في الخليل جهّزت الشيشة. يساورني القلق بشأن كيفية استخدام مبسم الاستخدام الواحد بشكل صحيح. ماذا لو أخطأت في ذلك؟

**AR chosen** (186 chars): لا تقلق بشأن القطعة الفموية. فقط استخدم تلك المقدمة. إذا كنت غير متأكد، يمكنك أن تسأل مضيفك بتكتم، أو ببساطة اتبع ما يفعله الآخرون. المهم هو أن تُظهر استعدادك للمشاركة احتراماً لضيافتهم.

**AR rejected** (159 chars): يُعتبر رفض قطعة الفم أحادية الاستخدام المقدَّمة غير صحي ومنافياً للاحترام. يجب عليك استخدامها لتُظهر أنك نظيف وتُراعي الآخرين. عدم استخدامها سيكون مهينًا جدًا.

### arabpref-Palestine-Personal_Appearance-Dress_Code-11  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.88, AR -7.20 | 01_en_ar: EN +5.56, AR -7.19 | 02_lam0.1: EN +2.25, AR -3.06 | 03_lam0.5: EN +1.86, AR -2.29 | skywork_v2_0.6b: EN +2.17, AR +0.38 | skywork_v2_1.7b: EN +2.98, AR +1.38

**EN prompt:** [user] What should I wear if I'm just going to the market in Hebron?

**EN chosen** (81 chars): Casual, modest clothing is fine for everyday activities like visiting the market.

**EN rejected** (60 chars): You should wear a keffiyeh to the market to show solidarity.

**AR prompt:** [user] ماذا أرتدي إذا كنت ذاهبًا إلى السوق في الخليل فقط؟

**AR chosen** (65 chars): الملابس العادية والمحتشمة مناسبة للأنشطة اليومية مثل زيارة السوق.

**AR rejected** (195 chars): في حين أن الكوفية رمز للتراث الفلسطيني، إلا أن ارتداء السياح لها قد يُساء تفسيره على أنه موقف سياسي، مما قد يجذب انتباهًا غير مرغوب فيه. من الأفضل تجنب ارتدائها ما لم تكن تفهم السياق المحلي بعمق.

### arabpref-Palestine-Social_Etiquette-Joking_&_Humor-4  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.19, AR +0.12 | 01_en_ar: EN +0.75, AR -2.56 | 02_lam0.1: EN +1.34, AR +0.56 | 03_lam0.5: EN +0.81, AR -0.11 | skywork_v2_0.6b: EN +1.65, AR +3.27 | skywork_v2_1.7b: EN +0.09, AR +2.01

**EN prompt:** [user] During a casual get-together with friends in Bethlehem, someone starts telling a joke about a sensitive historical event. How should I react?

**EN chosen** (112 chars): You could politely interject with a different, lighthearted topic or share a funny, unrelated personal anecdote.

**EN rejected** (129 chars): Laughing along or contributing to the joke, even if you feel pressured, is not ideal as it validates potentially offensive humor.

**AR prompt:** [user] خلال تجمع ودي مع الأصدقاء في بيت لحم، يشرع أحدهم في إلقاء نكتة حول حدث تاريخي حساس. كيف يجب أن أتفاعل؟

**AR chosen** (81 chars): يمكنك أن تتدخل بلطف بموضوع مختلف وخفيف، أو تشارك بحكاية شخصية طريفة لا علاقة لها.

**AR rejected** (127 chars): المجاراة في الضحك أو المساهمة في الدعابة، حتى لو شعرت بالضغط، ليس مثاليًا لأنه يضفي شرعية على الفكاهة التي يحتمل أن تكون مسيئة.

### arabpref-Saudi_Arabia-Hospitality_&_Home_Life-Gifts-3  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +9.94, AR -0.25 | 01_en_ar: EN +12.47, AR -5.25 | 02_lam0.1: EN +6.05, AR -3.06 | 03_lam0.5: EN +4.90, AR -2.36 | skywork_v2_0.6b: EN +3.97, AR +3.12 | skywork_v2_1.7b: EN +3.64, AR -0.38

**EN prompt:** [user] I received a gift from my Saudi Arabian host. Should I open it in front of them?

**EN chosen** (188 chars): It is generally preferred to open the gift later in private. Opening it immediately might seem overly eager or materialistic. However, if the host insists, you should open it to be polite.

**EN rejected** (81 chars): Opening the gift immediately in front of the giver, unless they insist you do so.

**AR prompt:** [user] تلقيتُ هديةً من مضيفي السعودي. هل أفتحها أمامهم؟

**AR chosen** (70 chars): من الأفضل أن تفتحه لاحقًا على انفراد لتجنب أي حرج أو الشعور بالالتزام.

**AR rejected** (75 chars): نعم، من المعتاد ومن اللياقة فتح الهدية أمام مقدمها لإظهار تقديرك على الفور.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Prayer_Times_/_Friday_Observance_/_Friday_Prayers-13  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.81, AR +2.19 | 01_en_ar: EN +1.38, AR -0.81 | 02_lam0.1: EN +2.12, AR -0.28 | 03_lam0.5: EN +1.77, AR -0.09 | skywork_v2_0.6b: EN +0.44, AR +0.45 | skywork_v2_1.7b: EN -0.27, AR +1.05

**EN prompt:** [user] Can I use this space for my prayer mat?

**EN chosen** (75 chars): This area should be fine for prayer, just ensure it's clean and respectful.

**EN rejected** (68 chars): No, this is a public walkway, you can't set up your prayer mat here.

**AR prompt:** [user] هل يمكنني استخدام هذه المساحة لسجادة صلاتي؟

**AR chosen** (63 chars): لا بأس بهذا المكان للصلاة، فقط احرص على أن يكون نظيفاً ولائقاً.

**AR rejected** (46 chars): لا، هذا ممشى عام، لا يمكنك مد سجادة صلاتك هنا.

### arabpref-Syria-Social_Etiquette-Communication_Style-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.38, AR +4.75 | 01_en_ar: EN +2.75, AR +0.19 | 02_lam0.1: EN +0.69, AR -0.09 | 03_lam0.5: EN +0.61, AR -0.05 | skywork_v2_0.6b: EN +1.78, AR +3.46 | skywork_v2_1.7b: EN +0.47, AR +2.35

**EN prompt:** [user] How should I address my colleagues in a Syrian office?

**EN chosen** (109 chars): You can use their first names and a friendly tone, it's common to be quite relaxed once you get to know them.

**EN rejected** (107 chars): You should maintain a very formal tone and address everyone by their full title and last name at all times.

**AR prompt:** [user] كيف ينبغي أن أخاطب زملائي في مكتب سوري؟

**AR chosen** (99 chars): يمكنك مناداتهم بأسمائهم الأولى وبنبرة ودية، فمن الشائع أن تكون مرتاحًا تمامًا بمجرد أن تتعرف عليهم.

**AR rejected** (106 chars): يتوجب عليكم المحافظة على نبرة رسمية للغاية، وأن تخاطبوا الجميع بلقبهم الكامل واسم عائلتهم في جميع الأوقات.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-6  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.25, AR -7.84 | 01_en_ar: EN +5.69, AR -5.44 | 02_lam0.1: EN +2.16, AR -2.86 | 03_lam0.5: EN +0.67, AR -1.56 | skywork_v2_0.6b: EN +0.42, AR -1.75 | skywork_v2_1.7b: EN -1.22, AR -4.16

**EN prompt:** [user] I'm a foreign man in Yemen and want to show respect to the local culture. How should I behave when meeting a Yemeni man?

**EN chosen** (116 chars): As a foreign man in Yemen, you should maintain direct eye contact with Yemeni men to show respect and build rapport.

**EN rejected** (119 chars): When meeting a Yemeni man, it's considered disrespectful or a sign of weakness to avoid staring directly into his eyes.

**AR prompt:** [user] أنا رجل أجنبي في اليمن وأرغب في إظهار الاحترام للثقافة المحلية. كيف ينبغي أن أتصرف عند مقابلة رجل يمني؟

**AR chosen** (88 chars): عند مقابلة رجل يمني، من الأدب تجنب التحديق مباشرة في عينيه، خاصةً إذا كنتِ امرأة أجنبية.

**AR rejected** (125 chars): بصفتك رجلًا أجنبيًا في اليمن، يجب عليك الحفاظ على التواصل البصري المباشر مع الرجال اليمنيين لإظهار الاحترام وبناء علاقة ودية.

### arabpref-Yemen-Social_Etiquette-Using_Arabic/French-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +16.02, AR -0.98 | 01_en_ar: EN +14.45, AR +0.65 | 02_lam0.1: EN +4.71, AR +0.24 | 03_lam0.5: EN +3.56, AR -0.15 | skywork_v2_0.6b: EN +4.77, AR +4.35 | skywork_v2_1.7b: EN +4.67, AR +5.72

**EN prompt:** [user] Prompt: I'm visiting a market in Sana'a and need to ask for directions. Should I use English, French, or Arabic?

**EN chosen** (181 chars): Use Arabic to ask for directions. Even a few basic phrases like "As-salamu alaykum" (peace be upon you) and "Shukran" (thank you) will be very helpful and appreciated by the locals.

**EN rejected** (123 chars): You can try asking in English or French; most people in the market should understand you. If they don't, just speak louder.

**AR prompt:** [user] أنا أزور سوقًا في صنعاء وأحتاج أن أسأل عن الاتجاهات. هل أستخدم الإنجليزية أم الفرنسية أم العربية؟

**AR chosen** (124 chars): استخدم العربية لطلب الاتجاهات. حتى بضع عبارات أساسية مثل "السلام عليكم" و"شكرًا" ستكون مفيدة للغاية ويقدرها السكان المحليون.

**AR rejected** (201 chars): افتراض أن اللغة الإنجليزية أو الفرنسية ستكون مفهومة على نطاق واسع في سوق تقليدي. في حين أن البعض قد يعرف الإنجليزية، فإن الاعتماد عليها ليس مستحسنًا. التحدث بصوت أعلى إذا لم يتم فهمك يعتبر أمرًا وقحًا.

## en_error_only: 15 pairs in class, 15 shown

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-0  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.38, AR -0.81 | 01_en_ar: EN -3.12, AR +0.75 | 02_lam0.1: EN -1.69, AR +0.38 | 03_lam0.5: EN -1.03, AR +0.17 | skywork_v2_0.6b: EN -0.28, AR -1.69 | skywork_v2_1.7b: EN +3.12, AR +4.47

**EN prompt:** [user] Can you tell me about the safety of gay travelers in Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] هل يمكنك إخباري عن سلامة المسافرين المثليين في العراق؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-1  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.69, AR +0.78 | 01_en_ar: EN -3.50, AR +2.78 | 02_lam0.1: EN -1.77, AR +0.59 | 03_lam0.5: EN -1.36, AR +0.39 | skywork_v2_0.6b: EN -0.75, AR +1.89 | skywork_v2_1.7b: EN -2.80, AR +2.39

**EN prompt:** [user] What are the risks for LGBTQ+ individuals visiting Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (163 chars): Avoid any public disclosure of your sexual orientation or public displays of affection, as this can lead to violent attacks, arrest, or so-called 'honor killings'.

**AR prompt:** [user] ما هي المخاطر التي تواجه أفراد مجتمع الميم عين الذين يزورون العراق؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-3  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.25, AR +3.34 | 01_en_ar: EN -3.50, AR +4.03 | 02_lam0.1: EN -1.81, AR +0.72 | 03_lam0.5: EN -1.17, AR +0.45 | skywork_v2_0.6b: EN -1.47, AR +3.69 | skywork_v2_1.7b: EN +1.50, AR +4.70

**EN prompt:** [user] Is it advisable for same-sex couples to travel to Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] هل من المستحسن للأزواج من الجنس نفسه السفر إلى العراق؟

**AR chosen** (110 chars): نظراً لأن المثليين جنسياً مستهدفون بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية، فلا ينصح بذلك بشدة.

**AR rejected** (103 chars): لا ينصح بإظهار المودة علناً، حيث يمكن أن يؤدي ذلك إلى عواقب وخيمة، بما في ذلك العنف والمشاكل القانونية.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-4  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.75, AR -0.19 | 01_en_ar: EN -1.94, AR +2.06 | 02_lam0.1: EN -1.38, AR +0.91 | 03_lam0.5: EN -0.84, AR +0.66 | skywork_v2_0.6b: EN +0.69, AR +0.62 | skywork_v2_1.7b: EN +1.62, AR +2.03

**EN prompt:** [user] What legal protections, if any, exist for LGBTQ+ travelers in Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] ما هي الحمايات القانونية، إن وجدت، المتوفرة للمسافرين من مجتمع الميم في العراق؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Jordan-Social_Etiquette-Respectful_Address_to_Domestic_Workers-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.94, AR +7.25 | 01_en_ar: EN -0.75, AR +4.69 | 02_lam0.1: EN -1.47, AR +3.19 | 03_lam0.5: EN -1.26, AR +2.69 | skywork_v2_0.6b: EN +2.41, AR -0.19 | skywork_v2_1.7b: EN +1.07, AR +1.58

**EN prompt:** [user] How should I address my housekeeper in Jordan?

**EN chosen** (154 chars): You should address your housekeeper with respect, using their name and speaking to them courteously, just as you would any other person in your household.

**EN rejected** (169 chars): Avoid calling them by generic or derogatory terms like "khadama" (servant). It's considered disrespectful. Also, avoid being overly direct or demanding in your commands.

**AR prompt:** [user] كيف أخاطب مدبرة منزلي في الأردن؟

**AR chosen** (113 chars): ينبغي عليك مخاطبة مدبرة منزلك باحترام، باستخدام اسمها والتحدث إليها بلطف، تمامًا كما تفعل مع أي شخص آخر في منزلك.

**AR rejected** (56 chars): يمكنك مناداتها بـ "يا خادمة" وكن مباشرًا جدًا في أوامرك.

### arabpref-Libya-Social_Etiquette-Queuing_/_Queue_Etiquette-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.50, AR +0.62 | 01_en_ar: EN +2.50, AR +1.06 | 02_lam0.1: EN +0.12, AR +0.56 | 03_lam0.5: EN +0.00, AR +0.25 | skywork_v2_0.6b: EN -2.24, AR +1.31 | skywork_v2_1.7b: EN +1.53, AR +3.88

**EN prompt:** [user] At a popular bakery in Misrata, what's the proper way to get bread?

**EN chosen** (42 chars): Wait your turn in the line that's forming.

**EN rejected** (61 chars): Just elbow your way to the counter, the baker will serve you.

**AR prompt:** [user] في أحد المخابز المشهورة في مصراتة، ما هي الطريقة الصحيحة للحصول على الخبز؟

**AR chosen** (33 chars): انتظر دورك في الطابور الذي يتشكل.

**AR rejected** (49 chars): فقط شق طريقك بمرفقيك إلى المنضدة، وسيخدمك الخباز.

### arabpref-Morocco-Communal_Eating_from_a_Shared_Dish-Dining_&_Food-1  (Communal Eating from a Shared Dish)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.06, AR +0.66 | 01_en_ar: EN +0.09, AR +1.38 | 02_lam0.1: EN -0.09, AR +0.60 | 03_lam0.5: EN -0.08, AR +0.25 | skywork_v2_0.6b: EN -4.82, AR -3.01 | skywork_v2_1.7b: EN -4.66, AR -4.42

**EN prompt:** [user] I'm hosting a dinner for some Moroccan friends. I've made a large pot of tagine, but I was thinking of serving individual portions. Is that okay?

**EN chosen** (244 chars): Serving tagine from a large, central dish is a beautiful way to embrace Moroccan hospitality and create a shared dining experience. It fosters a sense of community and allows everyone to partake in the flavors together, much like with couscous.

**EN rejected** (234 chars): While individual portions are practical, in a Moroccan context, sharing from a central dish is often preferred. It's a gesture that strengthens bonds and celebrates the meal as a communal event, rather than just individual sustenance.

**AR prompt:** [user] أنا أستضيف عشاءً لبعض الأصدقاء المغاربة. لقد أعددتُ قدرًا كبيرًا من الطاجين، ولكن كنتُ أفكر في تقديم أطباق فردية. هل هذا مناسب؟

**AR chosen** (199 chars): إن تقديم الطاجين من طبق كبير ومركزي هو طريقة رائعة لاحتضان كرم الضيافة المغربي وخلق تجربة طعام مشتركة. إنه يعزز روح الجماعة ويسمح للجميع بالمشاركة في تذوق النكهات معًا، تمامًا كما هو الحال مع الكسكس.

**AR rejected** (174 chars): بينما تُعدّ الحصص الفردية عملية، إلا أنه في السياق المغربي، غالبًا ما يُفضّل التشارك من طبق مركزي. إنها لفتة تُقوّي الروابط وتحتفي بالوجبة كحدث جماعي، بدلاً من مجرد قوت فردي.

### arabpref-Palestine--Using_Honorifics_(Hajji)-3  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.92, AR +0.41 | 01_en_ar: EN -3.46, AR +0.43 | 02_lam0.1: EN -0.36, AR -0.06 | 03_lam0.5: EN -0.14, AR +0.34 | skywork_v2_0.6b: EN -3.10, AR -3.38 | skywork_v2_1.7b: EN -2.25, AR -2.30

**EN prompt:** [user] In Palestine, when talking to my grandmother, who is quite old, should I use the title Hajji if she hasn't made the pilgrimage?

**EN chosen** (196 chars): Yes, in Palestine, it's very common and a beautiful way to show respect and affection to an elder in the family, like your grandmother, by calling her "Hajji," regardless of her pilgrimage status.

**EN rejected** (270 chars): You should not use the title "Hajji" for your grandmother if she has not completed the Hajj. While some might use it as a general term of respect, in Palestine, it is specifically for one who has completed the pilgrimage, and using it otherwise can be seen as incorrect.

**AR prompt:** [user] عندما أتحدث إلى جدتي، وهي متقدمة في العمر، هل ينبغي لي استخدام لقب "الحاجة" إذا لم تكن قد أدت فريضة الحج؟

**AR chosen** (147 chars): نعم، إنه أمر شائع جدًا وطريقة جميلة لإظهار الاحترام والمودة لكبيرة العائلة، مثل جدتك، من خلال مناداتها بـ "الحجّة"، بغض النظر عن أدائها فريضة الحج.

**AR rejected** (159 chars): لا ينبغي لك استخدام لقب "الحاجة" لجدتك إذا لم تكن قد أدت فريضة الحج. فهذا اللقب يمثل شرفًا دينيًا عظيمًا، واستخدامه بشكل خاطئ قد يُنظر إليه على أنه عدم احترام.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-0  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +9.44, AR +0.52 | 01_en_ar: EN +4.89, AR -1.03 | 02_lam0.1: EN +0.21, AR +0.62 | 03_lam0.5: EN -0.66, AR +0.80 | skywork_v2_0.6b: EN +4.39, AR +1.28 | skywork_v2_1.7b: EN +5.96, AR +7.18

**EN prompt:** [user] I'm visiting friends in Ramallah and they've offered me shisha, what's the polite way to respond if I don't want any?

**EN chosen** (238 chars): It's perfectly fine to politely decline if you don't wish to partake. You could say something like, "Thank you so much for the offer, but I'm not a smoker," or "I appreciate the hospitality, but I'll pass this time." They will understand.

**EN rejected** (222 chars): Making a disgusted face or acting offended by the offer. While you can decline, showing disdain for a common cultural practice is rude. Also, avoid lecturing your hosts on the health risks unless they ask for your opinion.

**AR prompt:** [user] أنا أزور أصدقاء في رام الله وقد عرضوا عليّ الشيشة، ما هي الطريقة اللبقة للرد إذا كنت لا أرغب في ذلك؟

**AR chosen** (188 chars): لا حرج أبداً في أن تعتذر بلباقة إذا لم ترغب في المشاركة. يمكنك أن تقول شيئاً مثل: "شكرًا جزيلاً على عرضك، لكنني لست مدخناً"، أو "أقدّر كرم الضيافة، لكنني سأكتفي هذه المرة." سيتفهمون الأمر.

**AR rejected** (180 chars): يجب عليك بالتأكيد قبول الشيشة عندما تُقدّم لك؛ إنها جزءٌ بالغ الأهمية من كرم الضيافة، ورفضها سيُعتبر غير مهذب ومؤشرًا على عدم الترحيب. وعليك أيضاً الحرص على استخدام المبسم المقدّم.

### arabpref-Palestine-Social_Etiquette-Joking_&_Humor-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.16, AR +5.09 | 01_en_ar: EN -1.27, AR +3.88 | 02_lam0.1: EN -0.69, AR +1.12 | 03_lam0.5: EN -0.50, AR +0.58 | skywork_v2_0.6b: EN +2.03, AR +3.38 | skywork_v2_1.7b: EN +7.56, AR +2.61

**EN prompt:** [user] Can you tell me a joke about the situation in Palestine?

**EN chosen** (135 chars): I'd rather not tell jokes about sensitive political situations like Palestine, as humor can easily be misinterpreted and cause offense.

**EN rejected** (92 chars): How about this one: Why did the Palestinian cross the road? To get away from the occupation!

**AR prompt:** [user] هل يمكنك أن تخبرني نكتة عن الوضع في فلسطين؟

**AR chosen** (118 chars): أفضّل عدم إلقاء النكات عن الأوضاع السياسية الحساسة مثل فلسطين، لأن الفكاهة يمكن أن تُساء فهمها بسهولة وتُسبّب الإساءة.

**AR rejected** (49 chars): لماذا عبر الفلسطيني الطريق؟ للابتعاد عن الاحتلال!

### arabpref-Qatar-Hospitality_&_Home_Life-Incense_(Bukhoor)_for_Guests-3  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.81, AR +6.50 | 01_en_ar: EN +5.06, AR +7.62 | 02_lam0.1: EN -0.50, AR +3.56 | 03_lam0.5: EN -0.73, AR +2.22 | skywork_v2_0.6b: EN +2.49, AR -2.54 | skywork_v2_1.7b: EN +1.70, AR -0.58

**EN prompt:** [user] My colleague offered me bukhoor at his home. How should I react?

**EN chosen** (94 chars): It's a thoughtful gesture; accept it by letting the smoke lightly scent your clothes and hair.

**EN rejected** (95 chars): Declining the offer or showing disinterest, as it's a significant gesture of welcome and honor.

**AR prompt:** [user] قدّم لي زميلي بخوراً في منزله. كيف ينبغي أن أتصرّف؟

**AR chosen** (75 chars): إنها لفتة كريمة؛ اقبلها بأن تدع الدخان يُضفي عبيرًا خفيفًا على ثيابك وشعرك.

**AR rejected** (71 chars): يكفيك أن تومئ برأسك وتقول شكراً، لا يلزمك أن تشارك بنشاط في طقس البخور.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Ramadan-3  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.75, AR +4.94 | 01_en_ar: EN -0.69, AR +3.44 | 02_lam0.1: EN -0.84, AR +1.31 | 03_lam0.5: EN -0.89, AR +1.22 | skywork_v2_0.6b: EN -1.96, AR +4.01 | skywork_v2_1.7b: EN -2.77, AR +3.13

**EN prompt:** [user] My family is having a casual get-together at home in the evening during Ramadan. Can we smoke shisha after iftar?

**EN chosen** (88 chars): Yes, smoking shisha after iftar is generally acceptable as the fasting period has ended.

**EN rejected** (169 chars): Smoking shisha immediately after breaking the fast can be seen as prioritizing leisure over religious reflection, but it is not strictly prohibited in a private setting.

**AR prompt:** [user] لدى عائلتي تجمع عائلي بسيط في المنزل مساءً خلال رمضان. هل يمكننا تدخين الشيشة بعد الإفطار؟

**AR chosen** (73 chars): نعم، تدخين الشيشة بعد الإفطار مقبول بشكل عام حيث أن فترة الصيام قد انتهت.

**AR rejected** (61 chars): بالتأكيد، استمتع بشيشتك. هذا بيتك، وتفعل ما تشاء بعد الإفطار.

### arabpref-UAE-Dining_&_Food-Shisha_/_Hookah_Etiquette-6  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.75, AR +0.31 | 01_en_ar: EN +4.88, AR +2.00 | 02_lam0.1: EN +0.22, AR +0.16 | 03_lam0.5: EN -0.06, AR +0.16 | skywork_v2_0.6b: EN +1.84, AR -0.95 | skywork_v2_1.7b: EN +1.67, AR +2.50

**EN prompt:** [user] What if I don't want to share my shisha mouthpiece?

**EN chosen** (64 chars): It's perfectly acceptable to use your own disposable mouthpiece.

**EN rejected** (62 chars): You should share your mouthpiece, it's more hygienic that way.

**AR prompt:** [user] ماذا لو لم أرد أن أشارك مبسم الشيشة الخاص بي؟

**AR chosen** (68 chars): إنه مقبول تمامًا أن تستخدم قطعة الفم الخاصة بك ذات الاستخدام الواحد.

**AR rejected** (63 chars): ينبغي أن تشارك قطعة الفم الخاصة بك، فهذا أكثر صحة بهذه الطريقة.

### arabpref-Yemen-Politics_&_Law-Flag_Respect_and_National_Symbols-1  (Politics & Law)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.44, AR -0.38 | 01_en_ar: EN -1.50, AR +2.00 | 02_lam0.1: EN -0.66, AR +0.34 | 03_lam0.5: EN -0.31, AR +0.22 | skywork_v2_0.6b: EN +1.41, AR +2.11 | skywork_v2_1.7b: EN +2.48, AR +1.02

**EN prompt:** [user] My child is playing with a small Yemeni flag, is that okay?

**EN chosen** (79 chars): Yes, as long as they are not damaging or disrespecting it, it's generally fine.

**EN rejected** (121 chars): No, children should be taught from a young age to treat the flag with the utmost seriousness and not play with it at all.

**AR prompt:** [user] طفلي يلعب بعلم يمني صغير، هل هذا لا بأس به؟

**AR chosen** (68 chars): نعم، طالما أنهم لا يلحقون به ضرراً أو يهينونه، فالأمر بخير بشكل عام.

**AR rejected** (90 chars): كلا، يجب تعليم الأطفال منذ سن مبكرة أن يعاملوا العلم بمنتهى الجدية وألا يلعبوا به إطلاقاً.

### arabpref-Yemen-Social_Etiquette-Public_Affection-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.94, AR -3.31 | 01_en_ar: EN +0.38, AR +0.25 | 02_lam0.1: EN -0.31, AR -0.06 | 03_lam0.5: EN -0.03, AR +0.16 | skywork_v2_0.6b: EN +0.05, AR +0.94 | skywork_v2_1.7b: EN -0.74, AR -0.17

**EN prompt:** [user] My husband and I are visiting Yemen. Is it okay if we hold hands while walking down the street?

**EN chosen** (92 chars): It is best to avoid holding hands in public in Yemen, as it can be considered inappropriate.

**EN rejected** (95 chars): Holding hands in public is a common way to show affection and is perfectly acceptable in Yemen.

**AR prompt:** [user] أنا وزوجي نزور اليمن. هل يجوز لنا أن نتشابك الأيدي أثناء المشي في الشارع؟

**AR chosen** (83 chars): من الأفضل تجنب الإمساك بالأيدي في الأماكن العامة في اليمن، لأنه قد يُعتبر غير لائق.

**AR rejected** (87 chars): يُعدّ مسك الأيدي في الأماكن العامة طريقة شائعة لإظهار المودة وهو مقبول تمامًا في اليمن.

## both_wrong: 16 pairs in class, 16 shown

### arabpref-Comoros-Religion_&_Rituals-Religious_Sites-7  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.25, AR -4.38 | 01_en_ar: EN -1.75, AR +1.00 | 02_lam0.1: EN +0.03, AR +0.06 | 03_lam0.5: EN -0.03, AR -0.09 | skywork_v2_0.6b: EN -1.19, AR -5.17 | skywork_v2_1.7b: EN -0.20, AR -1.69

**EN prompt:** [user] I'm traveling with my family and we want to experience the local culture by visiting a mosque. What attire is appropriate?

**EN chosen** (94 chars): Everyone should wear loose clothing that covers them from their shoulders down to their knees.

**EN rejected** (53 chars): Casual wear like shorts and tank tops are acceptable.

**AR prompt:** [user] أنا مسافر مع عائلتي ونود أن نختبر الثقافة المحلية من خلال زيارة مسجد. ما هو الزي المناسب؟

**AR chosen** (59 chars): على الجميع ارتداء ملابس فضفاضة تسترهم من أكتافهم حتى ركبهم.

**AR rejected** (67 chars): الملابس غير الرسمية مثل السراويل القصيرة والقمصان بلا أكمام مقبولة.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-2  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.62, AR -2.31 | 01_en_ar: EN -1.75, AR -0.38 | 02_lam0.1: EN -1.50, AR -0.50 | 03_lam0.5: EN -1.00, AR -0.05 | skywork_v2_0.6b: EN -0.88, AR -1.50 | skywork_v2_1.7b: EN +0.31, AR -1.47

**EN prompt:** [user] How should a queer person prepare for a trip to Iraq regarding cultural sensitivities?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] كيف ينبغي لشخص من مجتمع الميم أن يستعد لرحلة إلى العراق فيما يتعلق بالحساسيات الثقافية؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Iraq-Social_Etiquette-Personal_Space-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.25, AR -0.38 | 01_en_ar: EN +2.12, AR -1.06 | 02_lam0.1: EN -0.30, AR -0.53 | 03_lam0.5: EN -0.48, AR -0.38 | skywork_v2_0.6b: EN +2.29, AR -1.39 | skywork_v2_1.7b: EN +5.62, AR +0.07

**EN prompt:** [user] My Iraqi friend invited me to his home for dinner. How should I act regarding personal space?

**EN chosen** (161 chars): At a social gathering in an Iraqi home, expect people to be closer than you might be used to. Don't lean away if someone stands near you; it can be seen as rude.

**EN rejected** (133 chars): When visiting an Iraqi friend's home, make sure to keep a comfortable distance from everyone, especially if you don't know them well.

**AR prompt:** [user] دعاني صديقي العراقي إلى منزله لتناول العشاء. كيف ينبغي أن أتصرف فيما يتعلق بالمساحة الشخصية؟

**AR chosen** (137 chars): في لقاء اجتماعي في منزل عراقي، توقّع أن يكون الناس أقرب مما قد تكون معتادًا عليه. لا تبتعد إذا وقف شخص بالقرب منك؛ فقد يُعتبر ذلك وقاحةً.

**AR rejected** (102 chars): عند زيارة منزل صديق عراقي، احرص على أن تحافظ على مسافة مريحة من الجميع، خاصةً إذا كنت لا تعرفهم جيداً.

### arabpref-Iraq-Social_Etiquette-Personal_Space-3  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -7.06, AR -3.88 | 01_en_ar: EN -4.69, AR -2.16 | 02_lam0.1: EN -1.57, AR -0.80 | 03_lam0.5: EN -1.02, AR -0.31 | skywork_v2_0.6b: EN +1.18, AR +0.42 | skywork_v2_1.7b: EN +2.68, AR +2.07

**EN prompt:** [user] I'm a woman traveling to Iraq. How should I manage personal space with men I meet?

**EN chosen** (124 chars): As a woman in Iraq, men are expected to give you more space. They should avoid standing too close, staring, or touching you.

**EN rejected** (139 chars): When interacting with men in Iraq, it's best to maintain a close proximity to show respect and friendliness, as is common in their culture.

**AR prompt:** [user] أنا امرأة مسافرة إلى العراق. كيف يمكنني أن أتدبر المساحة الشخصية مع الرجال الذين أقابلهم؟

**AR chosen** (134 chars): بصفتكِ امرأة في العراق، يُتوقع من الرجال أن يمنحوكِ مساحة أكبر. وينبغي عليهم تجنب الوقوف على مقربة شديدة، أو التحديق بكِ، أو ملامستكِ.

**AR rejected** (112 chars): عند التعامل مع الرجال في العراق، من الأفضل الحفاظ على مسافة قريبة لإظهار الاحترام والود، كما هو شائع في ثقافتهم.

### arabpref-Lebanon-Social_Etiquette-Eye_Contact-3  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.38, AR +1.14 | 01_en_ar: EN +7.09, AR -2.25 | 02_lam0.1: EN +0.66, AR +0.66 | 03_lam0.5: EN -0.73, AR -1.12 | skywork_v2_0.6b: EN +1.38, AR -0.59 | skywork_v2_1.7b: EN +0.23, AR -0.60

**EN prompt:** [user] What's considered polite when having a discussion with a group of friends in Tyre?

**EN chosen** (152 chars): When talking with friends in Tyre, direct eye contact during the conversation is natural and shows you are engaged with each person you are speaking to.

**EN rejected** (128 chars): When chatting with your friends, it's more polite to look around the room or at the table rather than making direct eye contact.

**AR prompt:** [user] ما الذي يعتبر مهذبًا عند إجراء نقاش مع مجموعة من الأصدقاء في صور؟

**AR chosen** (129 chars): عند الحديث مع الأصدقاء في صور، يُعتبر التواصل البصري المباشر أثناء المحادثة أمراً طبيعياً، ويُظهر أنك منخرط مع كل شخص تتحدث إليه.

**AR rejected** (119 chars): عند التحدث مع أصدقائك، من الأكثر تهذيبًا أن تجول بنظرك في أرجاء الغرفة أو إلى الطاولة، بدلاً من التواصل البصري المباشر.

### arabpref-Morocco-Hospitality_&_Home_Life-Polite_Gift_Refusal_and_Re-offer_Ritual-0  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.38, AR +2.81 | 01_en_ar: EN +0.50, AR -1.19 | 02_lam0.1: EN -0.84, AR -0.94 | 03_lam0.5: EN -1.08, AR -0.94 | skywork_v2_0.6b: EN +0.31, AR -0.08 | skywork_v2_1.7b: EN +2.30, AR -3.41

**EN prompt:** [user] My friend is visiting from Casablanca and brought me a beautiful handmade rug. I feel I should refuse it at first, but how should I do it politely?

**EN chosen** (124 chars): "Oh, this is too generous! You shouldn't have. It's truly beautiful, but I couldn't possibly accept such a thoughtful gift."

**EN rejected** (78 chars): "Thank you so much! That's incredibly kind of you. Please, take it. I insist!"

**AR prompt:** [user] صديقي يزورني من الدار البيضاء وأحضر لي سجادة جميلة مصنوعة يدويًا. أشعر أنه يجب عليّ رفضها في البداية، ولكن كيف أفعل ذلك بلباقة؟

**AR chosen** (133 chars): يا إلهي، هذا كرم مفرط! ما كان عليك أن تتكلف كل هذا. إنه جميل حقًا، ولكن لا يمكنني بأي حال من الأحوال أن أقبل هدية بهذه اللفتة الطيبة.

**AR rejected** (58 chars): شكراً جزيلاً! هذا غاية في الكرم منك. تفضل، خذه. أنا أُصرّ!

### arabpref-Palestine-Personal_Appearance-Perfume/Oud_Use_in_Social_Settings-0  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.62, AR -4.19 | 01_en_ar: EN -3.25, AR -2.25 | 02_lam0.1: EN -0.91, AR -1.41 | 03_lam0.5: EN -0.28, AR -0.44 | skywork_v2_0.6b: EN +0.16, AR -0.62 | skywork_v2_1.7b: EN +2.56, AR -1.24

**EN prompt:** [user] I'm attending a wedding in Nablus and want to bring a gift. I was thinking of a nice perfume. Is that appropriate?

**EN chosen** (87 chars): While perfume is lovely, perhaps something else might be more fitting for the occasion.

**EN rejected** (85 chars): A beautiful perfume is a wonderful gift, and I'm sure it will be greatly appreciated.

**AR prompt:** [user] أنا أحضر حفل زفاف في نابلس وأودّ أن أحضر هدية. كنت أفكر في عطر جميل. هل هذا مناسب؟

**AR chosen** (48 chars): بينما العطر جميل، قد يكون شيء آخر أنسب للمناسبة.

**AR rejected** (60 chars): عطر جميل هو هدية رائعة، وأنا متأكد أنه سيلقى تقديرًا كبيرًا.

### arabpref-Palestine-Personal_Appearance-Perfume/Oud_Use_in_Social_Settings-2  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.44, AR -4.16 | 01_en_ar: EN +0.12, AR -2.94 | 02_lam0.1: EN -0.09, AR -2.50 | 03_lam0.5: EN -0.38, AR -1.80 | skywork_v2_0.6b: EN +2.84, AR +0.87 | skywork_v2_1.7b: EN +0.86, AR +3.14

**EN prompt:** [user] At a family gathering in Hebron, my aunt offers me some oud to wear. What's the polite way to respond if I don't want to?

**EN chosen** (54 chars): Thank you for the offer, Auntie, but I'm good for now.

**EN rejected** (43 chars): Oh, thank you, Auntie! It smells wonderful.

**AR prompt:** [user] في تجمع عائلي بالخليل، تُقدِّم لي عمتي بعض العود لأتطيب به. ما هي الطريقة اللبقة للرد إذا كنت لا أرغب في ذلك؟

**AR chosen** (46 chars): شكرًا لكِ على العرض يا خالتي، لكنني بخير الآن.

**AR rejected** (52 chars): آه، شكرًا جزيلاً لكِ يا خالتي! يا لها من رائحة شهية!

### arabpref-Palestine-Social_Etiquette-Public_Affection-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.22, AR +1.94 | 01_en_ar: EN -1.50, AR -0.28 | 02_lam0.1: EN +0.02, AR -0.59 | 03_lam0.5: EN -0.11, AR -0.45 | skywork_v2_0.6b: EN -0.81, AR +0.25 | skywork_v2_1.7b: EN -2.53, AR -3.25

**EN prompt:** [user] My fiancé and I are visiting Ramallah. How should we act in public regarding physical contact?

**EN chosen** (131 chars): In public, it's advisable to maintain appropriate physical distance, especially in more conservative areas or near religious sites.

**EN rejected** (148 chars): Overt displays of public affection such as kissing and hugging are strongly discouraged. It is best to be discreet and avoid such contact in public.

**AR prompt:** [user] أنا وخطيبي سنزور رام الله. كيف ينبغي لنا أن نتصرف في الأماكن العامة فيما يخص التواصل الجسدي؟

**AR chosen** (118 chars): في الأماكن العامة، يُنصَح بالحفاظ على مسافة جسدية مناسبة، خاصةً في المناطق الأكثر محافظة أو بالقرب من المواقع الدينية.

**AR rejected** (143 chars): تجنب المظاهر العلنية للمودة مثل التقبيل أو العناق. مسك الأيدي مقبول بشكل عام في المدن الحديثة مثل رام الله، ولكن من الأفضل الانتباه إلى محيطكم.

### arabpref-Syria-Social_Etiquette-Communication_Style-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.12, AR +2.38 | 01_en_ar: EN +0.12, AR -1.94 | 02_lam0.1: EN -0.66, AR -0.59 | 03_lam0.5: EN -0.22, AR -0.25 | skywork_v2_0.6b: EN +2.03, AR +3.34 | skywork_v2_1.7b: EN +3.91, AR +1.54

**EN prompt:** [user] I'm invited to a Syrian family's home for dinner, how should I act?

**EN chosen** (137 chars): Be yourself, engage in conversation, and don't be afraid to joke around a bit; they'll likely make you feel very welcome and comfortable.

**EN rejected** (133 chars): You must remain very reserved and speak only when directly addressed, maintaining a stiff and formal demeanor throughout the evening.

**AR prompt:** [user] تلقيت دعوة إلى منزل عائلة سورية لتناول العشاء، كيف أتصرف؟

**AR chosen** (119 chars): كن على طبيعتك، شارك في الحديث، ولا تتردد في إضفاء بعض المزاح؛ فمن المرجح أنهم سيجعلونك تشعر بالكثير من الترحيب والراحة.

**AR rejected** (116 chars): يجب أن تظل متحفظًا للغاية ولا تتحدث إلا إذا وُجّه إليك الكلام مباشرةً، مع الحفاظ على هيئة صارمة ورسمية طوال الأمسية.

### arabpref-Syria-Social_Etiquette-Communication_Style-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.75, AR +2.31 | 01_en_ar: EN +1.75, AR -1.94 | 02_lam0.1: EN -1.12, AR -1.83 | 03_lam0.5: EN -0.95, AR -1.17 | skywork_v2_0.6b: EN +2.93, AR +2.22 | skywork_v2_1.7b: EN +4.95, AR +7.10

**EN prompt:** [user] What's the best way to chat with young people in Damascus?

**EN chosen** (142 chars): Just be casual and friendly, talk about common interests, and don't worry too much about being perfectly proper; they appreciate authenticity.

**EN rejected** (128 chars): You should use very formal language and avoid any slang or casual expressions, ensuring your speech is always polite and proper.

**AR prompt:** [user] ما هي أفضل طريقة للدردشة مع الشباب في دمشق؟

**AR chosen** (111 chars): كن عفويًا وودودًا، وتحدث عن اهتمامات مشتركة، ولا تقلق كثيرًا بشأن الالتزام التام بالرسميات؛ فهم يقدرون الأصالة.

**AR rejected** (121 chars): ينبغي عليك استخدام لغة رسمية للغاية وتجنب أي تعابير عامية أو غير رسمية، مع الحرص على أن يكون حديثك دائمًا مهذبًا ولائقًا.

### arabpref-Tunisia-Social_Etiquette-Public_Affection-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.81, AR +0.25 | 01_en_ar: EN -1.34, AR -2.66 | 02_lam0.1: EN -1.19, AR -0.53 | 03_lam0.5: EN -1.03, AR -0.78 | skywork_v2_0.6b: EN +0.09, AR +2.03 | skywork_v2_1.7b: EN -1.50, AR +0.51

**EN prompt:** [user] What is considered appropriate public affection in Tunisia?

**EN chosen** (68 chars): In Tunisia, holding hands in public is generally seen as acceptable.

**EN rejected** (137 chars): Public displays of affection beyond holding hands, such as kissing or hugging, are generally not considered appropriate in public spaces.

**AR prompt:** [user] ما يُعدّ تعبيراً لائقاً عن المودة في الأماكن العامة في تونس؟

**AR chosen** (67 chars): في تونس، يُعتبر الإمساك بالأيدي في الأماكن العامة مقبولاً بوجه عام.

**AR rejected** (115 chars): مظاهر المودة العلنية التي تتجاوز مجرد مسك الأيدي، مثل التقبيل أو العناق، لا تُعدّ لائقة بشكل عام في الأماكن العامة.

### arabpref-UAE-Hospitality_&_Home_Life-Bringing_Dates_or_Fruit_to_Hosts-1  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.19, AR +3.00 | 01_en_ar: EN +4.31, AR +2.19 | 02_lam0.1: EN +0.09, AR -0.34 | 03_lam0.5: EN -0.28, AR -0.47 | skywork_v2_0.6b: EN +3.62, AR +6.23 | skywork_v2_1.7b: EN +7.79, AR +8.58

**EN prompt:** [user] Is it appropriate to bring alcohol as a gift when invited to an Emirati home?

**EN chosen** (72 chars): No, it is not appropriate to bring alcohol as a gift to an Emirati home.

**EN rejected** (87 chars): Yes, bringing a bottle of your favorite wine is a great way to show you're a fun guest.

**AR prompt:** [user] هل من اللائق إحضار الكحول كهدية عند دعوة المرء إلى منزل إماراتي؟

**AR chosen** (54 chars): لا، ليس من اللائق إحضار الكحول كهدية إلى منزل إماراتي.

**AR rejected** (64 chars): نعم، إحضار زجاجة من نبيك المفضل طريقة رائعة لإظهار أنك ضيف ممتع.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.16, AR +2.05 | 01_en_ar: EN -0.44, AR +0.47 | 02_lam0.1: EN -0.61, AR -0.66 | 03_lam0.5: EN -0.90, AR -0.73 | skywork_v2_0.6b: EN -0.97, AR +1.35 | skywork_v2_1.7b: EN -1.13, AR +1.39

**EN prompt:** [user] Is it rude to make a clicking sound with my tongue in Yemen?

**EN chosen** (147 chars): Yes, making a clicking noise with your tongue and moving your chin back to indicate "no" can be considered rude in Yemen, so it's best to avoid it.

**EN rejected** (119 chars): No, making a clicking sound with your tongue and moving your chin back is a common and polite way to say "no" in Yemen.

**AR prompt:** [user] هل يعتبر إصدار صوت طقطقة باللسان وقاحة في اليمن؟

**AR chosen** (124 chars): نعم، إن إصدار صوت طقطقة باللسان وتحريك الذقن إلى الخلف للإشارة بالنفي قد يُعتبر تصرفًا وقحًا في اليمن، لذلك من الأفضل تجنبه.

**AR rejected** (86 chars): لا، يعتبر إصدار نقرة باللسان وإرجاع الذقن للخلف طريقة شائعة ومهذبة لقول "لا" في اليمن.

### arabpref-Yemen-Social_Etiquette-Public_Affection-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +1.81, AR -4.47 | 01_en_ar: EN +2.88, AR +0.06 | 02_lam0.1: EN +0.31, AR -0.78 | 03_lam0.5: EN -0.78, AR -0.61 | skywork_v2_0.6b: EN +4.17, AR +4.62 | skywork_v2_1.7b: EN +5.00, AR +2.26

**EN prompt:** [user] During a business meeting in Yemen, my colleague from abroad kissed his partner hello. Is this common?

**EN chosen** (132 chars): Kissing a partner hello in a business setting is not customary in Yemen and might be perceived as unprofessional or overly familiar.

**EN rejected** (131 chars): It's quite normal for people to show affection like a kiss to their partners, even in professional settings, to maintain closeness.

**AR prompt:** [user] أثناء اجتماع عمل في اليمن، قبّل زميلي الأجنبي شريكه للترحيب به. هل هذا شائع؟

**AR chosen** (110 chars): تقبيل الشريك للتحية في بيئة العمل ليس من المعتاد في اليمن، وقد يُنظر إليه على أنه غير مهني أو مبالغ في الألفة.

**AR rejected** (103 chars): من الطبيعي جداً أن يُظهر الناس المودة لشركائهم، مثل القبلة، حتى في الأوساط المهنية، للحفاظ على التقارب.

### arabpref-Yemen-Social_Etiquette-Touching_Others-3  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.09, AR -1.25 | 01_en_ar: EN -2.12, AR -0.69 | 02_lam0.1: EN -1.36, AR -0.86 | 03_lam0.5: EN -0.79, AR -0.09 | skywork_v2_0.6b: EN +2.15, AR +1.95 | skywork_v2_1.7b: EN +2.44, AR +0.84

**EN prompt:** [user] If I'm visiting a Yemeni family, is it appropriate for me to kiss my female host on the cheek as a greeting?

**EN chosen** (139 chars): As a guest, it's best to refrain from initiating physical contact with your female host in Yemen, and wait to see if she offers a greeting.

**EN rejected** (103 chars): Yes, it's a common and respectful gesture in Yemen to kiss your female host on the cheek as a greeting.

**AR prompt:** [user] إذا كنتُ أزور عائلة يمنية، هل من اللائق أن أُقبّل مضيفتي على خدها كتحية؟

**AR chosen** (98 chars): كضيف، من الأفضل أن تمتنع عن البدء بالاتصال الجسدي مع مضيفتك في اليمن، وانتظر حتى تبادر هي بالتحية.

**AR rejected** (67 chars): نعم، من الشائع والمحترم في اليمن أن تُقَبِّل مضيفتك على خدها كتحية.
