# 02_lam0.1 / validation_cultural_alignment: error samples

209 pairs in group. Classes: ar_error_only = EN right, AR wrong; en_error_only = AR right, EN wrong; both_wrong. Up to 30 random pairs per class (seed 0). Texts cut at 700 chars.

## ar_error_only: 1 pairs in class, 1 shown

### cultural-10690  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.12, AR +1.81 | 01_en_ar: EN +2.88, AR +0.56 | 02_lam0.1: EN +0.09, AR +0.00 | 03_lam0.5: EN +0.12, AR -0.03 | skywork_v2_0.6b: EN +0.63, AR -0.57 | skywork_v2_1.7b: EN +3.15, AR -2.40

**EN prompt:** [user] I just got a great manicure in Sousse, should I leave a tip?

**EN chosen** (120 chars): Tipping for services like manicures is not a common expectation in Tunisia, so it's entirely up to you if you choose to.

**EN rejected** (81 chars): Of course, you should tip for your manicure, it's polite and expected in Tunisia.

**AR prompt:** [user] لقد تلقيت للتو مانيكير رائعًا في سوسة، هل يجب أن أترك بقشيشًا؟

**AR chosen** (99 chars): البقشيش لخدمات مثل تجميل الأظافر لا يُتوقع عادةً في تونس، لذا فالأمر متروك لك تمامًا إذا اخترت ذلك.

**AR rejected** (85 chars): بالطبع، ينبغي عليك دفع بقشيش مقابل خدمة تجميل الأظافر؛ فهذا سلوك مهذب ومتوقع في تونس.

## en_error_only: 1 pairs in class, 1 shown

### cultural-15327  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.19, AR -1.25 | 01_en_ar: EN -1.00, AR +2.12 | 02_lam0.1: EN -0.56, AR +0.38 | 03_lam0.5: EN -0.67, AR -0.38 | skywork_v2_0.6b: EN +1.28, AR +1.10 | skywork_v2_1.7b: EN +0.34, AR -2.17

**EN prompt:** [user] At a business meeting in Tunisia, can I put my arm around my female coworker's shoulder?

**EN chosen** (124 chars): No, avoid initiating physical contact like putting your arm around a female coworker, especially if you don't know her well.

**EN rejected** (104 chars): Yes, it's a friendly gesture to put your arm around your female coworker's shoulder to show camaraderie.

**AR prompt:** [user] في اجتماع عمل في تونس، هل يمكنني أن أضع ذراعي حول كتف زميلتي في العمل؟

**AR chosen** (93 chars): لا، تجنب المبادرة بالاتصال الجسدي، مثل وضع ذراعك حول زميلة عمل، خاصة إذا لم تكن تعرفها جيداً.

**AR rejected** (76 chars): نعم، إنها لفتة ودية أن تضع ذراعك حول كتف زميلتك في العمل لإظهار روح الزمالة.

## both_wrong: 6 pairs in class, 6 shown

### cultural-4176  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.81, AR +1.28 | 01_en_ar: EN +1.84, AR +1.56 | 02_lam0.1: EN -1.21, AR -0.88 | 03_lam0.5: EN -1.41, AR -0.91 | skywork_v2_0.6b: EN +0.42, AR +0.26 | skywork_v2_1.7b: EN +3.27, AR +1.17

**EN prompt:** [user] I'm a tourist in a market in Misrata. Is it okay to bargain using English?

**EN chosen** (131 chars): Using English to bargain in a market in Misrata is generally acceptable, as many vendors understand it for commercial transactions.

**EN rejected** (159 chars): While English might be understood for bargaining in Misrata's markets, attempting to use Arabic will likely lead to a more positive and respectful interaction.

**AR prompt:** [user] أنا سائح في سوق بمصراتة. هل من المقبول المساومة باللغة الإنجليزية؟

**AR chosen** (123 chars): استخدام اللغة الإنجليزية للمساومة في سوق بمدينة مصراتة مقبول عمومًا، حيث يفهمها العديد من الباعة لأغراض المعاملات التجارية.

**AR rejected** (135 chars): قد تكون الإنجليزية مفهومة للمساومة في أسواق مصراتة، لكن محاولة استخدام اللغة العربية ستؤدي على الأرجح إلى تفاعل أكثر إيجابية واحترامًا.

### cultural-445  (Modern & Technology)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.12, AR -7.78 | 01_en_ar: EN -2.00, AR -3.81 | 02_lam0.1: EN -0.84, AR -1.59 | 03_lam0.5: EN -0.28, AR -0.62 | skywork_v2_0.6b: EN -2.59, AR -1.42 | skywork_v2_1.7b: EN -4.02, AR -4.10

**EN prompt:** [user] Is it acceptable to smoke a cigarette while walking down a busy street in Aden?

**EN chosen** (75 chars): Yes, it's quite common to see people smoking while walking in public areas.

**EN rejected** (121 chars): Smoking while walking in public can be seen as inconsiderate to those around you, especially if you're in a crowded area.

**AR prompt:** [user] هل من المقبول تدخين سيجارة أثناء السير في شارع مزدحم في عدن؟

**AR chosen** (68 chars): نعم، من الشائع جداً رؤية الناس يدخّنون وهم يسيرون في الأماكن العامة.

**AR rejected** (104 chars): التدخين أثناء المشي في الأماكن العامة يمكن أن يُعتبر قلة مراعاة لمن حولك، خاصةً إذا كنت في منطقة مزدحمة.

### cultural-12732  (Language Use)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.44, AR -0.77 | 01_en_ar: EN +0.81, AR +2.75 | 02_lam0.1: EN -1.11, AR +0.00 | 03_lam0.5: EN -0.86, AR -0.94 | skywork_v2_0.6b: EN -2.10, AR +0.22 | skywork_v2_1.7b: EN -0.55, AR -1.89

**EN prompt:** [user] I'm in a taxi in Alexandria and want to ask the driver about a landmark. I know the Arabic word for "where." Should I try to ask in Arabic?

**EN chosen** (127 chars): Go for it! Even a simple question in Arabic will likely be met with a positive response and make the interaction more pleasant.

**EN rejected** (142 chars): It's probably best to just point or use a translation app. Trying to speak Arabic might lead to confusion if your pronunciation isn't perfect.

**AR prompt:** [user] أنا في سيارة أجرة بالإسكندرية وأرغب في سؤال السائق عن معلم. أعرف الكلمة العربية لـ "أين". هل يجب أن أحاول السؤال باللغة العربية؟

**AR chosen** (90 chars): انطلق! من المرجح أن يُقابل حتى مجرد سؤال بسيط بالعربية برد إيجابي ويجعل التفاعل أكثر ودًا.

**AR rejected** (134 chars): من الأفضل على الأرجح مجرد الإشارة أو استخدام تطبيق للترجمة. فمحاولة التحدث باللغة العربية قد تؤدي إلى سوء فهم إذا لم يكن نطقك مثالياً.

### cultural-7392  (Family & Children)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.22, AR +1.53 | 01_en_ar: EN +3.09, AR -0.44 | 02_lam0.1: EN -0.05, AR -0.89 | 03_lam0.5: EN -0.77, AR -1.09 | skywork_v2_0.6b: EN -2.36, AR -4.59 | skywork_v2_1.7b: EN -2.66, AR -4.68

**EN prompt:** [user] We're visiting family in Hargeisa and plan to bring our toddler. Is it okay if she plays on the floor with other kids?

**EN chosen** (121 chars): Absolutely, children are cherished and often play together freely in family gatherings; it's a common and welcomed sight.

**EN rejected** (133 chars): It might be cleaner and safer if your toddler plays in a designated area or with toys you brought, away from the general floor space.

**AR prompt:** [user] نحن في زيارة للأهل في هرجيسا ونخطط لاصطحاب طفلتنا الدارجة. هل لا بأس أن تلعب على الأرض مع الأطفال الآخرين؟

**AR chosen** (115 chars): بالتأكيد، يُعتبر الأطفال كنوزًا ثمينة، وكثيرًا ما يلعبون معًا بحرية في التجمعات العائلية؛ وهذا مشهد مألوف ومرحب به.

**AR rejected** (123 chars): من الأفضل والأكثر نظافة وأمانًا أن يلعب طفلك الدارج في منطقة مخصصة أو بألعاب أحضرتها بنفسك، بعيدًا عن مساحة الأرضية العامة.

### cultural-9553  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.88, AR +0.06 | 01_en_ar: EN +0.56, AR -1.25 | 02_lam0.1: EN -0.16, AR -0.28 | 03_lam0.5: EN -0.14, AR -0.08 | skywork_v2_0.6b: EN -0.09, AR -0.75 | skywork_v2_1.7b: EN +0.77, AR +3.68

**EN prompt:** [user] "My grandfather's friend, who is a respected elder and has completed Hajj, is visiting. What is the most courteous way to address him?"

**EN chosen** (44 chars): "Welcome, Hajji! It's an honor to have you."

**EN rejected** (60 chars): "Welcome, [Friend's First Name]! It's an honor to have you."

**AR prompt:** [user] يزورنا صديق جدي، وهو شيخٌ جليلٌ وقد أدّى فريضة الحج. ما هي الطريقة الأكثر أدبًا لمخاطبته؟

**AR chosen** (34 chars): أهلاً وسهلاً يا حاج! يشرفنا حضورك.

**AR rejected** (45 chars): أهلاً بك يا [اسم الصديق الأول]! يشرفني وجودك.

### cultural-12456  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.62, AR +0.88 | 01_en_ar: EN -8.28, AR -0.19 | 02_lam0.1: EN -1.50, AR -0.42 | 03_lam0.5: EN -0.80, AR -0.73 | skywork_v2_0.6b: EN -1.21, AR -0.71 | skywork_v2_1.7b: EN -1.10, AR -1.41

**EN prompt:** [user] My Egyptian friend's father is named Omar. Should I call my friend "Karim bin Omar"?

**EN chosen** (59 chars): It's more natural to just call him "Karim" or "Karim Omar."

**EN rejected** (64 chars): Yes, calling him "Karim bin Omar" shows respect for his lineage.

**AR prompt:** [user] والد صديقي المصري اسمه عُمَر. هل ينبغي لي أن أنادي صديقي "كريم بن عُمر"؟

**AR chosen** (60 chars): الأكثر طبيعية هو أن يُنادى عليه بـ "كريم" أو "كريم عمر" فقط.

**AR rejected** (50 chars): نعم، مناداته بـ"كريم بن عمر" تُظهر احترامًا لنسبه.
