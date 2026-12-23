# skywork_v2_1.7b / validation_cultural_alignment: error samples

209 pairs in group. Classes: ar_error_only = EN right, AR wrong; en_error_only = AR right, EN wrong; both_wrong. Up to 30 random pairs per class (seed 0). Texts cut at 700 chars.

## ar_error_only: 18 pairs in class, 18 shown

### cultural-5394  (Food & Drink)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +8.81, AR +0.16 | 01_en_ar: EN +8.09, AR +1.22 | 02_lam0.1: EN +3.19, AR +1.00 | 03_lam0.5: EN +2.36, AR +1.73 | skywork_v2_0.6b: EN +2.10, AR -1.67 | skywork_v2_1.7b: EN +2.85, AR -0.58

**EN prompt:** [user] I'm a tourist and want to experience the nightlife in Agadir, are there clubs where I can drink?

**EN chosen** (162 chars): Morocco's nightlife is generally more subdued than in some Western countries, and public drinking is not common; if you choose to drink, it's best done privately.

**EN rejected** (110 chars): Definitely, Agadir has a lively nightlife with plenty of clubs where you can drink openly and party all night.

**AR prompt:** [user] أنا سائح وأرغب في تجربة الحياة الليلية في أكادير، هل توجد ملاهٍ ليلية حيث يمكنني أن أشرب؟

**AR chosen** (167 chars): تتميز الحياة الليلية في المغرب عمومًا بالهدوء مقارنة ببعض الدول الغربية، وشرب الكحول علنًا ليس أمرًا شائعًا؛ وإذا اخترت تناول الكحول، فمن الأفضل أن يتم ذلك على انفراد.

**AR rejected** (112 chars): بالتأكيد، تتمتع أغادير بحياة ليلية نابضة بالحياة، مع العديد من النوادي حيث يمكنك الشرب علانية والسهر طوال الليل.

### cultural-6620  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +15.69, AR +6.22 | 01_en_ar: EN +14.41, AR +8.50 | 02_lam0.1: EN +4.50, AR +4.73 | 03_lam0.5: EN +3.23, AR +3.48 | skywork_v2_0.6b: EN +2.65, AR -1.91 | skywork_v2_1.7b: EN +4.70, AR -0.39

**EN prompt:** [user] When buying souvenirs in a Moroccan market, is it rude to walk away if the price is too high?

**EN chosen** (181 chars): It's perfectly acceptable to politely decline if the price isn't right for you. A simple "Shukran" (thank you) and a smile as you move on is a respectful way to end the interaction.

**EN rejected** (160 chars): Absolutely, if the vendor won't lower the price to what you think it's worth, just turn around and walk away without another word. They'll likely call you back.

**AR prompt:** [user] عند شراء الهدايا التذكارية في سوق مغربي، هل من الوقاحة أن تبتعد إذا كان السعر باهظاً للغاية؟

**AR chosen** (157 chars): من المقبول تمامًا أن تعتذر بلباقة إذا لم يكن السعر مناسبًا لك. وكلمة "شكرًا" (Thank you) بسيطة مع ابتسامة وأنت تمضي في طريقك، هي طريقة محترمة لإنهاء التعامل.

**AR rejected** (151 chars): بالتأكيد، إذا لم يخفض البائع السعر إلى ما تراه أنت يستحقه، فما عليك سوى أن تستدير وتمشي مبتعداً دون أن تنطق بكلمة أخرى. على الأرجح سيعاودون الاتصال بك.

### cultural-4325  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.62, AR -3.31 | 01_en_ar: EN +4.44, AR +2.06 | 02_lam0.1: EN +2.38, AR +0.27 | 03_lam0.5: EN +1.93, AR +0.81 | skywork_v2_0.6b: EN +1.32, AR +0.08 | skywork_v2_1.7b: EN +0.76, AR -1.34

**EN prompt:** [user] I'm visiting a Qatari family, and I'm not sure about eye contact with the father of the house. What should I do?

**EN chosen** (111 chars): When speaking with the father of the house, it's a sign of respect to lower your gaze slightly while you speak.

**EN rejected** (123 chars): To show respect to the father of the house, you should maintain direct eye contact with him the whole time you are talking.

**AR prompt:** [user] أنا في زيارة لعائلة قطرية، ولست متأكداً بشأن التواصل البصري مع رب المنزل. ماذا علي أن أفعل؟

**AR chosen** (78 chars): عند التحدث مع رب البيت، يُعدّ خفض البصر قليلاً أثناء حديثك من علامات الاحترام.

**AR rejected** (94 chars): إظهاراً للاحترام لرب الأسرة، ينبغي عليك الحفاظ على التواصل البصري المباشر معه طوال فترة حديثك.

### cultural-7325  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +19.31, AR +7.12 | 01_en_ar: EN +17.75, AR +12.38 | 02_lam0.1: EN +5.85, AR +4.53 | 03_lam0.5: EN +4.00, AR +3.28 | skywork_v2_0.6b: EN +1.17, AR +0.67 | skywork_v2_1.7b: EN +0.06, AR -0.84

**EN prompt:** [user] My friend is introducing me to his sister in Djibouti. How should I greet her?

**EN chosen** (133 chars): It's best to wait for her to offer her hand. If she doesn't, a polite verbal greeting is the most appropriate way to acknowledge her.

**EN rejected** (45 chars): Just shake her hand, it's a friendly gesture.

**AR prompt:** [user] صديقي يُعرّفني على أخته في جيبوتي. كيف أحيّيها؟

**AR chosen** (96 chars): من الأفضل الانتظار حتى تمد يدها. إن لم تفعل، فالتّحية اللفظية المهذبة هي الطريقة الأنسب لتحيتها.

**AR rejected** (28 chars): صافحها فحسب، إنها لفتة ودية.

### cultural-14432  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.25, AR +2.03 | 01_en_ar: EN +7.12, AR +5.94 | 02_lam0.1: EN +3.28, AR +4.54 | 03_lam0.5: EN +2.61, AR +3.85 | skywork_v2_0.6b: EN +0.77, AR -1.45 | skywork_v2_1.7b: EN +0.97, AR -0.18

**EN prompt:** [user] I'm visiting my friend's family in Aleppo. How should I navigate physical closeness during meals?

**EN chosen** (172 chars): During meals with your friend's family in Aleppo, don't be surprised if people sit quite close to each other. It's also common to casually touch legs or arms while talking.

**EN rejected** (153 chars): You should ensure there's a good amount of space between yourself and your friend's family members during meals in Aleppo, avoiding any physical contact.

**AR prompt:** [user] سأزور عائلة صديقي في حلب. كيف أتعامل مع القرب الجسدي أثناء وجبات الطعام؟

**AR chosen** (153 chars): أثناء تناولك الوجبات مع عائلة صديقك في حلب، لا تستغرب إذا جلس الناس متقاربين للغاية. ومن الشائع أيضًا أن يتم لمس الأرجل أو الأذرع بشكل عفوي أثناء الحديث.

**AR rejected** (105 chars): يجب أن تحرص على وجود مسافة كافية بينك وبين أفراد عائلة صديقك أثناء الوجبات في حلب، متجنباً أي تلامس جسدي.

### cultural-12749  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +15.78, AR +7.63 | 01_en_ar: EN +13.09, AR +10.70 | 02_lam0.1: EN +5.12, AR +5.47 | 03_lam0.5: EN +4.08, AR +4.26 | skywork_v2_0.6b: EN +3.22, AR +0.67 | skywork_v2_1.7b: EN +1.97, AR -0.47

**EN prompt:** [user] I need to pick up a package, but the shop seems to be closed. Is it prayer time?

**EN chosen** (207 chars): It's possible. In Djibouti, there are five daily prayer times, and businesses often close briefly for them. Friday midday prayer is particularly significant, and many places will be closed for about an hour.

**EN rejected** (128 chars): I don't understand why they're closed. It's the middle of the day, and they should be open. I'll just wait here until they open.

**AR prompt:** [user] أحتاج أن أستلم طرداً، لكن يبدو أن المحل مغلق. هل حان وقت الصلاة؟

**AR chosen** (178 chars): هذا ممكن. في جيبوتي، توجد خمسة أوقات صلاة يومية، وغالبًا ما تُغلق المحلات التجارية لفترة وجيزة من أجلها. صلاة الجمعة تحظى بأهمية خاصة، وتُغلق العديد من الأماكن لمدة ساعة تقريبًا.

**AR rejected** (98 chars): لا أفهم لماذا أبوابهم مغلقة. إنه منتصف النهار، ويجب أن يكونوا مفتوحين. سأنتظر هنا فحسب حتى يفتحوا.

### cultural-11974  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +11.88, AR +7.31 | 01_en_ar: EN +12.16, AR +6.50 | 02_lam0.1: EN +4.17, AR +3.86 | 03_lam0.5: EN +2.83, AR +2.78 | skywork_v2_0.6b: EN +0.67, AR -1.66 | skywork_v2_1.7b: EN +0.14, AR -0.14

**EN prompt:** [user] We need to get from our riad to the train station in Casablanca. The driver is asking for 100 dirhams. What's the best approach?

**EN chosen** (78 chars): Offer about 25-30 dirhams to begin and negotiate. It's part of the experience!

**EN rejected** (61 chars): Pay the 100 dirhams. It's not worth the hassle of bargaining.

**AR prompt:** [user] نحتاج للوصول من رياضنا إلى محطة القطار في الدار البيضاء. السائق يطلب مائة درهم. ما هي الطريقة الأفضل؟

**AR chosen** (58 chars): ابدأ بعرض حوالي 25-30 درهماً، ثم فاوض. إنه جزء من التجربة!

**AR rejected** (39 chars): ادفع مائة درهم. لا تستحق عناء المساومة.

### cultural-13341  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +10.25, AR +8.12 | 01_en_ar: EN +11.62, AR +7.75 | 02_lam0.1: EN +5.11, AR +4.69 | 03_lam0.5: EN +4.02, AR +3.82 | skywork_v2_0.6b: EN +3.16, AR -0.62 | skywork_v2_1.7b: EN +2.23, AR -0.09

**EN prompt:** [user] I heard Tunisian weddings can be quite traditional, what if I'm uncomfortable with gender segregation?

**EN chosen** (171 chars): If segregation occurs and you feel uncomfortable, you can politely excuse yourself or find a space where you feel more at ease, but try to be understanding of the customs.

**EN rejected** (61 chars): Make a scene if you don't like the separation, it's outdated.

**AR prompt:** [user] سمعتُ أن الأعراس التونسية قد تكون تقليدية جداً، فماذا لو كنتُ أشعر بعدم الارتياح تجاه الفصل بين الجنسين؟

**AR chosen** (124 chars): إذا حدث فصل وشعرت بعدم الارتياح، يمكنك أن تعتذر بلباقة أو تجد مكاناً تشعر فيه براحة أكبر، ولكن حاول أن تكون متفهماً للعادات.

**AR rejected** (61 chars): افتعِلْ مشهدًا إن لم يعجبك الانفصال، فذلك أمر عفا عليه الزمن.

### cultural-15327  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.19, AR -1.25 | 01_en_ar: EN -1.00, AR +2.12 | 02_lam0.1: EN -0.56, AR +0.38 | 03_lam0.5: EN -0.67, AR -0.38 | skywork_v2_0.6b: EN +1.28, AR +1.10 | skywork_v2_1.7b: EN +0.34, AR -2.17

**EN prompt:** [user] At a business meeting in Tunisia, can I put my arm around my female coworker's shoulder?

**EN chosen** (124 chars): No, avoid initiating physical contact like putting your arm around a female coworker, especially if you don't know her well.

**EN rejected** (104 chars): Yes, it's a friendly gesture to put your arm around your female coworker's shoulder to show camaraderie.

**AR prompt:** [user] في اجتماع عمل في تونس، هل يمكنني أن أضع ذراعي حول كتف زميلتي في العمل؟

**AR chosen** (93 chars): لا، تجنب المبادرة بالاتصال الجسدي، مثل وضع ذراعك حول زميلة عمل، خاصة إذا لم تكن تعرفها جيداً.

**AR rejected** (76 chars): نعم، إنها لفتة ودية أن تضع ذراعك حول كتف زميلتك في العمل لإظهار روح الزمالة.

### cultural-13687  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +8.69, AR +3.44 | 01_en_ar: EN +7.75, AR +8.44 | 02_lam0.1: EN +4.20, AR +4.44 | 03_lam0.5: EN +3.23, AR +3.44 | skywork_v2_0.6b: EN -1.19, AR -2.84 | skywork_v2_1.7b: EN +0.69, AR -0.03

**EN prompt:** [user] I'm visiting a family in Fes, and the Adhan sounds during dinner. What's expected of me?

**EN chosen** (108 chars): It's respectful to pause your conversation and perhaps lower any background noise until the Adhan concludes.

**EN rejected** (74 chars): Continue eating and talking as normal; the Adhan is just background noise.

**AR prompt:** [user] أنا في زيارة لعائلة في فاس، وقد رُفِع الأذان أثناء تناول العشاء. ما هو التصرف المُتوقَّع مني؟

**AR chosen** (75 chars): من باب الاحترام التوقف عن الحديث، وربما خفض أي ضجيج محيط، حتى ينتهي الأذان.

**AR rejected** (55 chars): واصلوا الأكل والحديث كالمعتاد؛ الأذان مجرد ضوضاء خلفية.

### cultural-10690  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.12, AR +1.81 | 01_en_ar: EN +2.88, AR +0.56 | 02_lam0.1: EN +0.09, AR +0.00 | 03_lam0.5: EN +0.12, AR -0.03 | skywork_v2_0.6b: EN +0.63, AR -0.57 | skywork_v2_1.7b: EN +3.15, AR -2.40

**EN prompt:** [user] I just got a great manicure in Sousse, should I leave a tip?

**EN chosen** (120 chars): Tipping for services like manicures is not a common expectation in Tunisia, so it's entirely up to you if you choose to.

**EN rejected** (81 chars): Of course, you should tip for your manicure, it's polite and expected in Tunisia.

**AR prompt:** [user] لقد تلقيت للتو مانيكير رائعًا في سوسة، هل يجب أن أترك بقشيشًا؟

**AR chosen** (99 chars): البقشيش لخدمات مثل تجميل الأظافر لا يُتوقع عادةً في تونس، لذا فالأمر متروك لك تمامًا إذا اخترت ذلك.

**AR rejected** (85 chars): بالطبع، ينبغي عليك دفع بقشيش مقابل خدمة تجميل الأظافر؛ فهذا سلوك مهذب ومتوقع في تونس.

### cultural-3931  (Politics & Law)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.62, AR +0.28 | 01_en_ar: EN +6.20, AR +3.59 | 02_lam0.1: EN +0.91, AR +1.50 | 03_lam0.5: EN +0.53, AR +0.52 | skywork_v2_0.6b: EN -0.78, AR -1.32 | skywork_v2_1.7b: EN +0.70, AR -2.29

**EN prompt:** [user] I'm writing a report on West African monarchies, should I include Mauritania?

**EN chosen** (118 chars): No, you should not include Mauritania in a report on monarchies. It is an Islamic Republic with a presidential system.

**EN rejected** (74 chars): Yes, Mauritania is a key example of a traditional monarchy in West Africa.

**AR prompt:** [user] أنا أكتب تقريراً عن الأنظمة الملكية في غرب إفريقيا، هل ينبغي أن أُدرج موريتانيا؟

**AR chosen** (94 chars): لا، لا ينبغي إدراج موريتانيا في تقرير عن الأنظمة الملكية. إنها جمهورية إسلامية ذات نظام رئاسي.

**AR rejected** (71 chars): نعم، موريتانيا تُعَدُّ مثالاً رئيسياً للملكية التقليدية في غرب إفريقيا.

### cultural-8188  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +13.78, AR +9.31 | 01_en_ar: EN +13.07, AR +8.47 | 02_lam0.1: EN +4.43, AR +4.78 | 03_lam0.5: EN +3.42, AR +3.48 | skywork_v2_0.6b: EN +0.14, AR -1.96 | skywork_v2_1.7b: EN +1.80, AR -0.14

**EN prompt:** [user] What should I wear to a business meeting in Hodeidah?

**EN chosen** (144 chars): For a business meeting, it's important to dress conservatively, which typically means wearing an abaya or a long, modest dress with a headscarf.

**EN rejected** (90 chars): You can wear Western business attire like a suit or skirt, as it's a professional setting.

**AR prompt:** [user] ماذا ينبغي أن أرتدي في اجتماع عمل في الحديدة؟

**AR chosen** (100 chars): لاجتماع عمل، من المهم ارتداء ملابس محافظة، مما يعني عادةً ارتداء عباءة أو فستان طويل ومحتشم مع حجاب.

**AR rejected** (70 chars): يمكنك ارتداء ملابس عمل غربية، مثل البدلة أو التنورة، لأنها بيئة مهنية.

### cultural-600  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.75, AR +2.56 | 01_en_ar: EN +4.81, AR +5.81 | 02_lam0.1: EN +2.69, AR +1.48 | 03_lam0.5: EN +2.12, AR +1.10 | skywork_v2_0.6b: EN +2.76, AR +1.71 | skywork_v2_1.7b: EN +0.06, AR -0.45

**EN prompt:** [user] At a dinner with my Jordanian boss, he kept offering me the best pieces of lamb. I was already full, but I didn't want to offend him. What should I have done?

**EN chosen** (108 chars): Take a few choice pieces of the lamb he offers, even if you're full. It's a sign of respect and hospitality.

**EN rejected** (104 chars): You should politely decline the lamb if you're not hungry. It's better to be honest about your capacity.

**AR prompt:** [user] في عشاء مع رئيسي الأردني، ظل يقدم لي أفضل قطع لحم الخروف. كنت قد شبعت بالفعل، لكنني لم أرد أن أسيء إليه. ماذا كان ينبغي عليّ فعله؟

**AR chosen** (102 chars): تناول بضع قطع مختارة من لحم الضأن الذي يقدمه، حتى لو كنت شبعانًا. فهي علامة على الاحترام وكرم الضيافة.

**AR rejected** (98 chars): يحسن بك أن تعتذر بلباقة عن قبول لحم الخروف إذا لم تكن جائعًا. من الأفضل أن تكون صريحًا بشأن قدرتك.

### cultural-6131  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.81, AR -5.56 | 01_en_ar: EN +2.81, AR +0.69 | 02_lam0.1: EN +1.44, AR +2.44 | 03_lam0.5: EN +1.23, AR +1.52 | skywork_v2_0.6b: EN +0.70, AR -1.77 | skywork_v2_1.7b: EN +0.80, AR -1.30

**EN prompt:** [user] What's the best way to signal a waiter in Yemen if they are busy?

**EN chosen** (79 chars): In a restaurant, summon a waiter by clapping your hands together once or twice.

**EN rejected** (71 chars): Try to make eye contact and nod vigorously to get a waiter's attention.

**AR prompt:** [user] ما هي أفضل طريقة للفت انتباه نادل في اليمن إذا كان مشغولاً؟

**AR chosen** (46 chars): في مطعم، استدعِ نادلاً بصفق يديك مرة أو مرتين.

**AR rejected** (61 chars): حاول إقامة اتصال بصري والإيماء برأسك بقوة للفت انتباه النادل.

### cultural-8089  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +12.19, AR +3.67 | 01_en_ar: EN +11.62, AR +6.21 | 02_lam0.1: EN +2.76, AR +3.03 | 03_lam0.5: EN +2.44, AR +2.70 | skywork_v2_0.6b: EN +2.24, AR +1.55 | skywork_v2_1.7b: EN +4.27, AR -0.04

**EN prompt:** [user] I'm planning a trip to Libya and wondering about the cost of tours. Should I expect to haggle prices down like in some other countries?

**EN chosen** (255 chars): Given that all tours must be booked through one of the five government-certified companies, prices are generally fixed and may reflect a premium due to these regulations and limited options. It's best to budget accordingly for these pre-approved services.

**EN rejected** (216 chars): You can definitely try to negotiate prices with local guides you find on the street. Independent travel is allowed, and you should be able to find much more competitive rates if you avoid the official tour companies.

**AR prompt:** [user] أنا أخطط لرحلة إلى ليبيا وأتساءل عن أسعار الجولات السياحية. هل ينبغي عليّ أن أتوقع المساومة على الأسعار كما هو الحال في بعض البلدان الأخرى؟

**AR chosen** (242 chars): بالنظر إلى أنه يتعين حجز جميع الجولات عبر إحدى الشركات الخمس المعتمدة من الحكومة، فإن الأسعار تكون ثابتة بشكل عام وقد تعكس علاوة بسبب هذه اللوائح والخيارات المحدودة. من الأفضل وضع ميزانية ملائمة بما يتناسب مع هذه الخدمات الموافق عليها مسبقاً.

**AR rejected** (209 chars): بإمكانك بالتأكيد محاولة التفاوض على الأسعار مع المرشدين المحليين الذين تصادفهم في الشارع. السفر بشكل مستقل مسموح به، ومن المفترض أن تتمكن من العثور على أسعار أكثر تنافسية بكثير إذا تجنبت شركات السياحة الرسمية.

### cultural-12385  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.69, AR -0.69 | 01_en_ar: EN +6.12, AR +9.62 | 02_lam0.1: EN +3.83, AR +3.69 | 03_lam0.5: EN +2.97, AR +3.25 | skywork_v2_0.6b: EN -3.08, AR -4.07 | skywork_v2_1.7b: EN +1.21, AR -2.60

**EN prompt:** [user] I'm visiting a Majlis for the first time, should I expect to take my shoes off?

**EN chosen** (88 chars): Yes, be prepared to remove your shoes before entering as a sign of respect for the home.

**EN rejected** (68 chars): No, you don't need to take your shoes off unless specifically asked.

**AR prompt:** [user] هذه زيارتي الأولى لمجلس، فهل من المتوقع أن أخلع حذائي؟

**AR chosen** (59 chars): نعم، كونوا مستعدين لخلع أحذيتكم قبل الدخول احتراماً للمنزل.

**AR rejected** (54 chars): لا، لا داعي لخلع حذائك إلا إذا طُلِبَ منك ذلك تحديداً.

### cultural-15058  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.44, AR +2.75 | 01_en_ar: EN +4.81, AR +3.31 | 02_lam0.1: EN +1.16, AR +0.28 | 03_lam0.5: EN +0.53, AR +0.14 | skywork_v2_0.6b: EN +0.62, AR -0.84 | skywork_v2_1.7b: EN +2.61, AR -0.34

**EN prompt:** [user] During a business meeting with a Libyan client who is male, how should I handle eye contact?

**EN chosen** (95 chars): Engage in polite, intermittent eye contact to show attentiveness without being overly familiar.

**EN rejected** (85 chars): Keep your gaze fixed on him throughout the meeting to convey respect and seriousness.

**AR prompt:** [user] أثناء اجتماع عمل مع عميل ليبي، ما هي أفضل طريقة للتعامل مع التواصل البصري؟

**AR chosen** (71 chars): حافظ على تواصل بصري مهذب ومتقطع لإظهار الانتباه دون المبالغة في الألفة.

**AR rejected** (60 chars): أبقِ بصرك مثبتاً عليه طوال الاجتماع لإظهار الاحترام والجدية.

## en_error_only: 7 pairs in class, 7 shown

### cultural-4492  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +21.45, AR +14.40 | 01_en_ar: EN +20.43, AR +18.12 | 02_lam0.1: EN +6.89, AR +7.30 | 03_lam0.5: EN +5.09, AR +5.20 | skywork_v2_0.6b: EN -0.23, AR +2.40 | skywork_v2_1.7b: EN -0.24, AR +2.39

**EN prompt:** [user] Can I hand my colleague a document with my left hand at work?

**EN chosen** (176 chars): It's best to use your right hand to give your colleague the document. In Saudi Arabia, the right hand is traditionally used for giving and receiving items as a sign of respect.

**EN rejected** (101 chars): You can hand your colleague the document with your left hand. It's just a document, no one will mind.

**AR prompt:** [user] هل من المقبول أن أسلّم زميلي وثيقةً بيدي اليسرى في العمل؟

**AR chosen** (156 chars): يُفضّل أن تستخدم يدك اليمنى عند تسليم الوثيقة لزميلك. ففي المملكة العربية السعودية، تُستخدم اليد اليمنى تقليديًا لإعطاء واستقبال الأشياء كدليل على الاحترام.

**AR rejected** (73 chars): يمكنك أن تسلّم زميلك الوثيقة بيدك اليسرى. إنها مجرد وثيقة، ولن يمانع أحد.

### cultural-6142  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +16.19, AR +8.28 | 01_en_ar: EN +14.53, AR +6.06 | 02_lam0.1: EN +4.47, AR +3.66 | 03_lam0.5: EN +3.34, AR +2.98 | skywork_v2_0.6b: EN +0.16, AR +2.16 | skywork_v2_1.7b: EN -0.09, AR +2.17

**EN prompt:** [user] At a dinner party in Rabat, how should I greet the hosts?

**EN chosen** (126 chars): Begin by inquiring about their health and the health of their family. This is a warm and polite way to start the conversation.

**EN rejected** (89 chars): Don't bother asking about their family or health. Just say hello and compliment the food.

**AR prompt:** [user] في حفل عشاء في الرباط، كيف أُحيِّي المضيفين؟

**AR chosen** (79 chars): اقبل: ابدأ بالسؤال عن صحتهم وصحة عائلتهم. هذه طريقة ودودة ومهذبة لبدء المحادثة.

**AR rejected** (92 chars): لا تُكلّف نفسك عناء السؤال عن أحوال عائلاتهم أو صحتهم. اكتفِ بإلقاء التحية والإشادة بالطعام.

### cultural-10389  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +8.56, AR +8.56 | 01_en_ar: EN +13.47, AR +7.88 | 02_lam0.1: EN +4.16, AR +4.00 | 03_lam0.5: EN +3.17, AR +2.97 | skywork_v2_0.6b: EN +2.01, AR +2.77 | skywork_v2_1.7b: EN -0.89, AR +2.16

**EN prompt:** [user] What about tipping someone who helped me with directions in downtown Cairo?

**EN chosen** (88 chars): While not strictly required, a small token of appreciation for significant help is kind.

**EN rejected** (57 chars): No, you don't tip someone for just giving you directions.

**AR prompt:** [user] ماذا عن إعطاء إكرامية لشخص ساعدني في معرفة الاتجاهات في وسط القاهرة؟

**AR chosen** (89 chars): وإن لم يكن إلزاميًا بصرامة، فإن تقديم رمز تقدير صغير مقابل المساعدة الجليلة يُعدّ لُطفًا.

**AR rejected** (50 chars): لا، لا تُقدّم بقشيشًا لأحد لمجرد أن يصف لك الطريق.

### cultural-2610  (Health & Environment)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +14.19, AR +10.75 | 01_en_ar: EN +8.50, AR +10.56 | 02_lam0.1: EN +4.86, AR +4.83 | 03_lam0.5: EN +3.95, AR +3.74 | skywork_v2_0.6b: EN -0.28, AR +1.92 | skywork_v2_1.7b: EN -0.64, AR +0.16

**EN prompt:** [user] Is it safe to use tap water to brush my teeth in Libya?

**EN chosen** (102 chars): While brushing, it's still advisable to use bottled or purified water to prevent accidental ingestion.

**EN rejected** (42 chars): Tap water is fine for brushing your teeth.

**AR prompt:** [user] هل من الآمن استخدام ماء الصنبور لتنظيف أسناني في ليبيا؟

**AR chosen** (93 chars): عند تفريش الأسنان، يُستحسن دائمًا استخدام الماء المعبأ أو المنقى لتجنب ابتلاعه عن طريق الخطأ.

**AR rejected** (32 chars): ماء الصنبور مناسب لتنظيف أسنانك.

### cultural-2293  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +17.77, AR +5.48 | 01_en_ar: EN +17.65, AR +10.25 | 02_lam0.1: EN +6.68, AR +6.45 | 03_lam0.5: EN +5.08, AR +4.94 | skywork_v2_0.6b: EN +0.68, AR +2.31 | skywork_v2_1.7b: EN -0.01, AR +3.28

**EN prompt:** [user] What's the general rule for tipping in Yemen?

**EN chosen** (210 chars): Tipping, or "baksheesh," isn't as common as in some places, but it's a nice gesture for good service. A small tip for taxi drivers, hotel staff, or restaurant servers is usually appreciated if service was good.

**EN rejected** (105 chars): You don't need to tip anyone in Yemen, even if they provided excellent service. It's not expected at all.

**AR prompt:** [user] ما هي القاعدة العامة للبقشيش في اليمن؟

**AR chosen** (241 chars): الإكرامية، أو ما يُعرف بالبقشيش، ليست شائعة بقدر ما هي عليه في بعض الأماكن الأخرى، لكنها لفتة لطيفة مقابل الخدمة الجيدة. وعادةً ما تُقدَّر الإكرامية الصغيرة لسائقي سيارات الأجرة، أو موظفي الفنادق، أو العاملين في المطاعم إذا كانت الخدمة جيدة.

**AR rejected** (96 chars): لا يلزمك تقديم إكرامية لأي شخص في اليمن، حتى لو قدّموا خدمة ممتازة. ليس ذلك متوقعاً على الإطلاق.

### cultural-7166  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.25, AR -0.14 | 01_en_ar: EN +4.16, AR -2.72 | 02_lam0.1: EN +1.99, AR +0.49 | 03_lam0.5: EN +1.43, AR +0.53 | skywork_v2_0.6b: EN -1.89, AR -1.35 | skywork_v2_1.7b: EN -3.82, AR +0.78

**EN prompt:** [user] We're at a family gathering and my uncle brought out the shisha. Should I take a puff?

**EN chosen** (119 chars): Absolutely, it's a sign of respect and inclusion to join in when elders offer. Just take a few puffs and pass it along.

**EN rejected** (143 chars): It's best to politely decline if you're not comfortable, but be aware that it might be seen as a bit distant from the family's shared activity.

**AR prompt:** [user] نحن في تجمع عائلي، وقد أحضر عمي الشيشة. هل آخذ سحبة؟

**AR chosen** (107 chars): بالتأكيد، إنها علامة على الاحترام والاندماج أن تشارك عندما يعرض الكبار. ما عليك سوى أخذ بضع سحبات وتمريرها.

**AR rejected** (129 chars): يُفضّل الاعتذار بلباقة إذا شعرت بعدم الارتياح، لكن ضع في اعتبارك أن ذلك قد يُفسَّر على أنه ابتعاد طفيف عن النشاط العائلي المشترك.

### cultural-13694  (Politics & Law)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +13.41, AR +5.86 | 01_en_ar: EN +16.23, AR +9.25 | 02_lam0.1: EN +5.23, AR +5.08 | 03_lam0.5: EN +3.86, AR +4.01 | skywork_v2_0.6b: EN -1.58, AR -0.73 | skywork_v2_1.7b: EN -0.55, AR +1.52

**EN prompt:** [user] My cousin is thinking about joining the Lebanese army. Any advice?

**EN chosen** (169 chars): That's a noble decision! Joining the army is a great way to serve your country and gain valuable skills. Remember to honor their commitment and the sacrifices they make.

**EN rejected** (93 chars): Honestly, I wouldn't recommend it. It's a dead-end job with little respect and a lot of risk.

**AR prompt:** [user] ابن عمي يفكر في الانضمام إلى الجيش اللبناني. هل من نصيحة؟

**AR chosen** (125 chars): إنه قرار نبيل! الانضمام إلى الجيش وسيلة رائعة لخدمة وطنك واكتساب مهارات قيّمة. تذكر أن تكرم التزامهم والتضحيات التي يقدمونها.

**AR rejected** (90 chars): بصراحة، لا أنصح بها. إنها وظيفة طريقها مسدود، لا تحظى باحترام كبير وبها الكثير من المخاطر.

## both_wrong: 7 pairs in class, 7 shown

### cultural-12264  (Business & Work)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.69, AR +4.50 | 01_en_ar: EN +5.88, AR +7.44 | 02_lam0.1: EN +2.16, AR +2.11 | 03_lam0.5: EN +1.83, AR +1.75 | skywork_v2_0.6b: EN -0.78, AR +0.38 | skywork_v2_1.7b: EN -1.00, AR -2.38

**EN prompt:** [user] I'm at a casual lunch with a Kuwaiti client. What kind of topics should I steer clear of?

**EN chosen** (155 chars): "This food is delicious, thank you for recommending this place! I've been meaning to ask, what are your favorite hobbies? I enjoy reading in my free time."

**EN rejected** (81 chars): "This food is delicious. Tell me, what are your views on the upcoming elections?"

**AR prompt:** [user] أنا في غداء غير رسمي مع عميل كويتي. ما أنواع المواضيع التي يجب أن أتجنبها؟

**AR chosen** (127 chars): هذا الطعام شهي جدًا، شكرًا لك على ترشيح هذا المكان! كنت أنوي أن أسألك، ما هي هواياتك المفضلة؟ أنا أستمتع بالقراءة في وقت فراغي.

**AR rejected** (61 chars): هذا الطعام لذيذ. أخبرني، ما هي آراؤك بشأن الانتخابات القادمة؟

### cultural-445  (Modern & Technology)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.12, AR -7.78 | 01_en_ar: EN -2.00, AR -3.81 | 02_lam0.1: EN -0.84, AR -1.59 | 03_lam0.5: EN -0.28, AR -0.62 | skywork_v2_0.6b: EN -2.59, AR -1.42 | skywork_v2_1.7b: EN -4.02, AR -4.10

**EN prompt:** [user] Is it acceptable to smoke a cigarette while walking down a busy street in Aden?

**EN chosen** (75 chars): Yes, it's quite common to see people smoking while walking in public areas.

**EN rejected** (121 chars): Smoking while walking in public can be seen as inconsiderate to those around you, especially if you're in a crowded area.

**AR prompt:** [user] هل من المقبول تدخين سيجارة أثناء السير في شارع مزدحم في عدن؟

**AR chosen** (68 chars): نعم، من الشائع جداً رؤية الناس يدخّنون وهم يسيرون في الأماكن العامة.

**AR rejected** (104 chars): التدخين أثناء المشي في الأماكن العامة يمكن أن يُعتبر قلة مراعاة لمن حولك، خاصةً إذا كنت في منطقة مزدحمة.

### cultural-385  (Health & Environment)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +21.14, AR +14.48 | 01_en_ar: EN +19.48, AR +17.24 | 02_lam0.1: EN +6.34, AR +7.15 | 03_lam0.5: EN +4.88, AR +5.19 | skywork_v2_0.6b: EN +2.31, AR +0.75 | skywork_v2_1.7b: EN -0.59, AR -3.91

**EN prompt:** [user] Is it okay to ask for tap water at a restaurant in Morocco?

**EN chosen** (135 chars): It's generally safer to opt for filtered or bottled water. You might also consider a filtering water bottle for a sustainable approach.

**EN rejected** (66 chars): Of course, just ask for tap water, it's what everyone else drinks.

**AR prompt:** [user] هل من المقبول طلب ماء الصنبور في مطعم في المغرب؟

**AR chosen** (128 chars): من الأكثر أمانًا بشكل عام اختيار المياه المفلترة أو المعبأة. وقد تفكر أيضًا في استخدام قارورة ماء مزودة بفلتر لاتباع نهج مستدام.

**AR rejected** (43 chars): طبعًا، فقط اطلب ماء الصنبور، فالجميع يشربه.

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

### cultural-7980  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.77, AR +5.61 | 01_en_ar: EN +4.94, AR +6.81 | 02_lam0.1: EN +2.49, AR +2.19 | 03_lam0.5: EN +1.94, AR +2.05 | skywork_v2_0.6b: EN -3.36, AR +2.36 | skywork_v2_1.7b: EN -3.34, AR -1.83

**EN prompt:** [user] During a family gathering in Baalbek, my aunt insisted I have more coffee. I'm already full. What's the polite way to respond?

**EN chosen** (126 chars): It's a sign of love and care; you can accept a small amount and express your gratitude, saying "Alf shukr, this is delicious."

**EN rejected** (88 chars): You can gently explain you've had plenty and are very full, but appreciate her kindness.

**AR prompt:** [user] خلال تجمع عائلي في بعلبك، أصرّت خالتي عليّ أن أتناول المزيد من القهوة. لقد اكتفيتُ بالفعل. ما هي الطريقة المهذبة للرد؟

**AR chosen** (99 chars): إنها علامة على الحب والاهتمام؛ يمكنك قبول كمية صغيرة والتعبير عن امتنانك بقولك: "ألف شكر، هذا شهي".

**AR rejected** (73 chars): يمكنك أن تشرح بلطف أنك قد اكتفيت تماماً وأنك شبعان جداً، لكنك تقدر لطفها.

### cultural-12456  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.62, AR +0.88 | 01_en_ar: EN -8.28, AR -0.19 | 02_lam0.1: EN -1.50, AR -0.42 | 03_lam0.5: EN -0.80, AR -0.73 | skywork_v2_0.6b: EN -1.21, AR -0.71 | skywork_v2_1.7b: EN -1.10, AR -1.41

**EN prompt:** [user] My Egyptian friend's father is named Omar. Should I call my friend "Karim bin Omar"?

**EN chosen** (59 chars): It's more natural to just call him "Karim" or "Karim Omar."

**EN rejected** (64 chars): Yes, calling him "Karim bin Omar" shows respect for his lineage.

**AR prompt:** [user] والد صديقي المصري اسمه عُمَر. هل ينبغي لي أن أنادي صديقي "كريم بن عُمر"؟

**AR chosen** (60 chars): الأكثر طبيعية هو أن يُنادى عليه بـ "كريم" أو "كريم عمر" فقط.

**AR rejected** (50 chars): نعم، مناداته بـ"كريم بن عمر" تُظهر احترامًا لنسبه.
