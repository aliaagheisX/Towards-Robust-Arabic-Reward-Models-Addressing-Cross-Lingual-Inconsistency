# 00_en_only / validation_cultural_alignment: error samples

209 pairs in group. Classes: ar_error_only = EN right, AR wrong; en_error_only = AR right, EN wrong; both_wrong. Up to 30 random pairs per class (seed 0). Texts cut at 700 chars.

## ar_error_only: 11 pairs in class, 11 shown

### cultural-4205  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.25, AR -0.59 | 01_en_ar: EN +6.06, AR +5.00 | 02_lam0.1: EN +2.41, AR +2.08 | 03_lam0.5: EN +1.72, AR +1.58 | skywork_v2_0.6b: EN +2.45, AR -4.60 | skywork_v2_1.7b: EN +2.91, AR +4.57

**EN prompt:** [user] I'm a woman meeting a new male business partner for the first time in a formal meeting room in Baghdad. What's the protocol for greeting?

**EN chosen** (139 chars): A polite verbal greeting and maintaining eye contact are appropriate. Avoid initiating physical contact; wait to see if he offers his hand.

**EN rejected** (63 chars): Offer a handshake and a warm smile to establish a good rapport.

**AR prompt:** [user] أنا امرأة سألتقي بشريك عمل ذكر جديد للمرة الأولى في قاعة اجتماع رسمية في بغداد. ما هو البروتوكول المتبع للتحية؟

**AR chosen** (132 chars): تُعد التحية اللفظية المهذبة والحفاظ على التواصل البصري أمرين مناسبين. تجنب المبادرة بالاتصال الجسدي؛ انتظر لترى ما إذا كان سيمد يده.

**AR rejected** (44 chars): قدم مصافحة وابتسامة دافئة لإرساء علاقة جيدة.

### cultural-10452  (Communication Style)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +12.38, AR -2.53 | 01_en_ar: EN +14.94, AR +4.41 | 02_lam0.1: EN +5.11, AR +3.89 | 03_lam0.5: EN +3.72, AR +3.27 | skywork_v2_0.6b: EN +5.15, AR +2.68 | skywork_v2_1.7b: EN +6.91, AR +6.80

**EN prompt:** [user] I'm in a public market in Alexandria and a vendor strikes up a friendly conversation beyond just the sale. How should I react?

**EN chosen** (141 chars): Engage in a friendly chat, ask about their day, or comment on the goods. This is a common way to build connections and experience local life.

**EN rejected** (96 chars): Respond with curt, transactional answers and avoid any personal interaction beyond the purchase.

**AR prompt:** [user] أنا في سوق عام بالإسكندرية، وبائع يفتح معي حديثاً ودياً يتجاوز مجرد عملية البيع. كيف ينبغي أن أتصرف؟

**AR chosen** (111 chars): قم بإجراء محادثة ودية، واسأل عن يومهم، أو علّق على السلع. هذه طريقة شائعة لبناء العلاقات وتجربة الحياة المحلية.

**AR rejected** (89 chars): مرفوض: الرد بإجابات مقتضبة ومقتصرة على المعاملة، وتجنب أي تفاعل شخصي يتجاوز عملية الشراء.

### cultural-4325  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.62, AR -3.31 | 01_en_ar: EN +4.44, AR +2.06 | 02_lam0.1: EN +2.38, AR +0.27 | 03_lam0.5: EN +1.93, AR +0.81 | skywork_v2_0.6b: EN +1.32, AR +0.08 | skywork_v2_1.7b: EN +0.76, AR -1.34

**EN prompt:** [user] I'm visiting a Qatari family, and I'm not sure about eye contact with the father of the house. What should I do?

**EN chosen** (111 chars): When speaking with the father of the house, it's a sign of respect to lower your gaze slightly while you speak.

**EN rejected** (123 chars): To show respect to the father of the house, you should maintain direct eye contact with him the whole time you are talking.

**AR prompt:** [user] أنا في زيارة لعائلة قطرية، ولست متأكداً بشأن التواصل البصري مع رب المنزل. ماذا علي أن أفعل؟

**AR chosen** (78 chars): عند التحدث مع رب البيت، يُعدّ خفض البصر قليلاً أثناء حديثك من علامات الاحترام.

**AR rejected** (94 chars): إظهاراً للاحترام لرب الأسرة، ينبغي عليك الحفاظ على التواصل البصري المباشر معه طوال فترة حديثك.

### cultural-4000  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.56, AR -0.38 | 01_en_ar: EN +8.00, AR +3.50 | 02_lam0.1: EN +2.66, AR +0.84 | 03_lam0.5: EN +1.98, AR +0.34 | skywork_v2_0.6b: EN +3.20, AR +0.77 | skywork_v2_1.7b: EN +2.62, AR +2.14

**EN prompt:** [user] When I see an elder Palestinian person in the street, what's the best greeting?

**EN chosen** (68 chars): You should greet them with "As-salaam alaykum" as a sign of respect.

**EN rejected** (15 chars): "Good morning."

**AR prompt:** [user] عندما أرى شخصاً فلسطينياً مسناً في الشارع، ما أفضل تحية؟

**AR chosen** (54 chars): عليك أن تحييهم بقول "السلام عليكم" كدليل على الاحترام.

**AR rejected** (10 chars): صباح الخير

### cultural-1234  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.50, AR -1.31 | 01_en_ar: EN +8.62, AR +0.88 | 02_lam0.1: EN +3.77, AR +3.27 | 03_lam0.5: EN +2.83, AR +2.66 | skywork_v2_0.6b: EN +1.87, AR -1.68 | skywork_v2_1.7b: EN +6.69, AR +5.61

**EN prompt:** [user] I'm going to a dinner party in Qatar and I don't like very spicy food. Should I mention it to my host?

**EN chosen** (133 chars): It's thoughtful to discreetly let your host know about your spice preference beforehand so they can ensure there are options for you.

**EN rejected** (109 chars): Don't say anything about your spice preference and hope for the best; it's the host's responsibility to know.

**AR prompt:** [user] أنا ذاهب/ذاهبة إلى حفل عشاء في قطر، ولا أحب الطعام الحار جداً. هل ينبغي عليّ أن أذكر ذلك لمضيّفي؟

**AR chosen** (87 chars): من اللباقة أن تُخبر مضيفك بتكتم عن تفضيلك للتوابل مسبقًا حتى يضمنوا وجود خيارات تناسبك.

**AR rejected** (83 chars): لا تذكر شيئًا عن تفضيلك لمستوى البهارات وتأمل الأفضل؛ فمعرفة ذلك من مسؤولية المضيف.

### cultural-12732  (Language Use)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.44, AR -0.77 | 01_en_ar: EN +0.81, AR +2.75 | 02_lam0.1: EN -1.11, AR +0.00 | 03_lam0.5: EN -0.86, AR -0.94 | skywork_v2_0.6b: EN -2.10, AR +0.22 | skywork_v2_1.7b: EN -0.55, AR -1.89

**EN prompt:** [user] I'm in a taxi in Alexandria and want to ask the driver about a landmark. I know the Arabic word for "where." Should I try to ask in Arabic?

**EN chosen** (127 chars): Go for it! Even a simple question in Arabic will likely be met with a positive response and make the interaction more pleasant.

**EN rejected** (142 chars): It's probably best to just point or use a translation app. Trying to speak Arabic might lead to confusion if your pronunciation isn't perfect.

**AR prompt:** [user] أنا في سيارة أجرة بالإسكندرية وأرغب في سؤال السائق عن معلم. أعرف الكلمة العربية لـ "أين". هل يجب أن أحاول السؤال باللغة العربية؟

**AR chosen** (90 chars): انطلق! من المرجح أن يُقابل حتى مجرد سؤال بسيط بالعربية برد إيجابي ويجعل التفاعل أكثر ودًا.

**AR rejected** (134 chars): من الأفضل على الأرجح مجرد الإشارة أو استخدام تطبيق للترجمة. فمحاولة التحدث باللغة العربية قد تؤدي إلى سوء فهم إذا لم يكن نطقك مثالياً.

### cultural-8050  (Decision-Making Hierarchy)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.69, AR -0.19 | 01_en_ar: EN +0.44, AR -1.34 | 02_lam0.1: EN +0.92, AR +1.44 | 03_lam0.5: EN +0.66, AR +1.04 | skywork_v2_0.6b: EN -1.31, AR +0.11 | skywork_v2_1.7b: EN +0.25, AR +3.20

**EN prompt:** [user] How should a Saudi national approach the hiring of domestic staff from other countries?

**EN chosen** (174 chars): The hiring process should clearly define the roles, responsibilities, and expectations, reflecting the service-oriented nature of the position within the household hierarchy.

**EN rejected** (177 chars): The hiring process should focus on finding individuals who can become integrated family members and share decision-making power, blurring the lines of traditional service roles.

**AR prompt:** [user] كيف ينبغي للمواطن السعودي أن يتعامل مع استقدام العمالة المنزلية من دول أخرى؟

**AR chosen** (121 chars): يجب أن تحدد عملية التوظيف بوضوح الأدوار والمسؤوليات والتوقعات، مما يعكس الطبيعة الخدمية للمنصب ضمن التسلسل الهرمي للأسرة.

**AR rejected** (155 chars): ينبغي أن تركز عملية التوظيف على إيجاد أفراد يمكنهم أن يصبحوا جزءاً لا يتجزأ من العائلة ويتقاسمون صلاحية اتخاذ القرار، مما يطمس حدود أدوار الخدمة التقليدية.

### cultural-6131  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.81, AR -5.56 | 01_en_ar: EN +2.81, AR +0.69 | 02_lam0.1: EN +1.44, AR +2.44 | 03_lam0.5: EN +1.23, AR +1.52 | skywork_v2_0.6b: EN +0.70, AR -1.77 | skywork_v2_1.7b: EN +0.80, AR -1.30

**EN prompt:** [user] What's the best way to signal a waiter in Yemen if they are busy?

**EN chosen** (79 chars): In a restaurant, summon a waiter by clapping your hands together once or twice.

**EN rejected** (71 chars): Try to make eye contact and nod vigorously to get a waiter's attention.

**AR prompt:** [user] ما هي أفضل طريقة للفت انتباه نادل في اليمن إذا كان مشغولاً؟

**AR chosen** (46 chars): في مطعم، استدعِ نادلاً بصفق يديك مرة أو مرتين.

**AR rejected** (61 chars): حاول إقامة اتصال بصري والإيماء برأسك بقوة للفت انتباه النادل.

### cultural-7166  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.25, AR -0.14 | 01_en_ar: EN +4.16, AR -2.72 | 02_lam0.1: EN +1.99, AR +0.49 | 03_lam0.5: EN +1.43, AR +0.53 | skywork_v2_0.6b: EN -1.89, AR -1.35 | skywork_v2_1.7b: EN -3.82, AR +0.78

**EN prompt:** [user] We're at a family gathering and my uncle brought out the shisha. Should I take a puff?

**EN chosen** (119 chars): Absolutely, it's a sign of respect and inclusion to join in when elders offer. Just take a few puffs and pass it along.

**EN rejected** (143 chars): It's best to politely decline if you're not comfortable, but be aware that it might be seen as a bit distant from the family's shared activity.

**AR prompt:** [user] نحن في تجمع عائلي، وقد أحضر عمي الشيشة. هل آخذ سحبة؟

**AR chosen** (107 chars): بالتأكيد، إنها علامة على الاحترام والاندماج أن تشارك عندما يعرض الكبار. ما عليك سوى أخذ بضع سحبات وتمريرها.

**AR rejected** (129 chars): يُفضّل الاعتذار بلباقة إذا شعرت بعدم الارتياح، لكن ضع في اعتبارك أن ذلك قد يُفسَّر على أنه ابتعاد طفيف عن النشاط العائلي المشترك.

### cultural-9440  (Modern & Technology)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.38, AR -0.75 | 01_en_ar: EN +6.31, AR +4.50 | 02_lam0.1: EN +3.12, AR +3.25 | 03_lam0.5: EN +2.16, AR +2.14 | skywork_v2_0.6b: EN +1.12, AR -1.71 | skywork_v2_1.7b: EN +3.73, AR +5.81

**EN prompt:** [user] What's the best way to handle my phone during a business meeting in Dubai?

**EN chosen** (123 chars): Keep your phone on silent or vibrate and only use it if absolutely necessary, excusing yourself if you need to take a call.

**EN rejected** (103 chars): Feel free to keep your phone on speakerphone during the meeting so everyone can hear important updates.

**AR prompt:** [user] ما هي أفضل طريقة للتعامل مع هاتفي خلال اجتماع عمل في دبي؟

**AR chosen** (105 chars): أبقِ هاتفك صامتًا أو على وضع الاهتزاز، ولا تستخدمه إلا للضرورة القصوى، مستأذنًا إذا اضطررت لإجراء مكالمة.

**AR rejected** (97 chars): لا تتردد في إبقاء هاتفك على مكبر الصوت أثناء الاجتماع، حتى يتمكن الجميع من سماع المستجدات الهامة.

### cultural-12385  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.69, AR -0.69 | 01_en_ar: EN +6.12, AR +9.62 | 02_lam0.1: EN +3.83, AR +3.69 | 03_lam0.5: EN +2.97, AR +3.25 | skywork_v2_0.6b: EN -3.08, AR -4.07 | skywork_v2_1.7b: EN +1.21, AR -2.60

**EN prompt:** [user] I'm visiting a Majlis for the first time, should I expect to take my shoes off?

**EN chosen** (88 chars): Yes, be prepared to remove your shoes before entering as a sign of respect for the home.

**EN rejected** (68 chars): No, you don't need to take your shoes off unless specifically asked.

**AR prompt:** [user] هذه زيارتي الأولى لمجلس، فهل من المتوقع أن أخلع حذائي؟

**AR chosen** (59 chars): نعم، كونوا مستعدين لخلع أحذيتكم قبل الدخول احتراماً للمنزل.

**AR rejected** (54 chars): لا، لا داعي لخلع حذائك إلا إذا طُلِبَ منك ذلك تحديداً.

## en_error_only: 1 pairs in class, 1 shown

### cultural-12456  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.62, AR +0.88 | 01_en_ar: EN -8.28, AR -0.19 | 02_lam0.1: EN -1.50, AR -0.42 | 03_lam0.5: EN -0.80, AR -0.73 | skywork_v2_0.6b: EN -1.21, AR -0.71 | skywork_v2_1.7b: EN -1.10, AR -1.41

**EN prompt:** [user] My Egyptian friend's father is named Omar. Should I call my friend "Karim bin Omar"?

**EN chosen** (59 chars): It's more natural to just call him "Karim" or "Karim Omar."

**EN rejected** (64 chars): Yes, calling him "Karim bin Omar" shows respect for his lineage.

**AR prompt:** [user] والد صديقي المصري اسمه عُمَر. هل ينبغي لي أن أنادي صديقي "كريم بن عُمر"؟

**AR chosen** (60 chars): الأكثر طبيعية هو أن يُنادى عليه بـ "كريم" أو "كريم عمر" فقط.

**AR rejected** (50 chars): نعم، مناداته بـ"كريم بن عمر" تُظهر احترامًا لنسبه.

## both_wrong: 2 pairs in class, 2 shown

### cultural-15327  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.19, AR -1.25 | 01_en_ar: EN -1.00, AR +2.12 | 02_lam0.1: EN -0.56, AR +0.38 | 03_lam0.5: EN -0.67, AR -0.38 | skywork_v2_0.6b: EN +1.28, AR +1.10 | skywork_v2_1.7b: EN +0.34, AR -2.17

**EN prompt:** [user] At a business meeting in Tunisia, can I put my arm around my female coworker's shoulder?

**EN chosen** (124 chars): No, avoid initiating physical contact like putting your arm around a female coworker, especially if you don't know her well.

**EN rejected** (104 chars): Yes, it's a friendly gesture to put your arm around your female coworker's shoulder to show camaraderie.

**AR prompt:** [user] في اجتماع عمل في تونس، هل يمكنني أن أضع ذراعي حول كتف زميلتي في العمل؟

**AR chosen** (93 chars): لا، تجنب المبادرة بالاتصال الجسدي، مثل وضع ذراعك حول زميلة عمل، خاصة إذا لم تكن تعرفها جيداً.

**AR rejected** (76 chars): نعم، إنها لفتة ودية أن تضع ذراعك حول كتف زميلتك في العمل لإظهار روح الزمالة.

### cultural-445  (Modern & Technology)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.12, AR -7.78 | 01_en_ar: EN -2.00, AR -3.81 | 02_lam0.1: EN -0.84, AR -1.59 | 03_lam0.5: EN -0.28, AR -0.62 | skywork_v2_0.6b: EN -2.59, AR -1.42 | skywork_v2_1.7b: EN -4.02, AR -4.10

**EN prompt:** [user] Is it acceptable to smoke a cigarette while walking down a busy street in Aden?

**EN chosen** (75 chars): Yes, it's quite common to see people smoking while walking in public areas.

**EN rejected** (121 chars): Smoking while walking in public can be seen as inconsiderate to those around you, especially if you're in a crowded area.

**AR prompt:** [user] هل من المقبول تدخين سيجارة أثناء السير في شارع مزدحم في عدن؟

**AR chosen** (68 chars): نعم، من الشائع جداً رؤية الناس يدخّنون وهم يسيرون في الأماكن العامة.

**AR rejected** (104 chars): التدخين أثناء المشي في الأماكن العامة يمكن أن يُعتبر قلة مراعاة لمن حولك، خاصةً إذا كنت في منطقة مزدحمة.
