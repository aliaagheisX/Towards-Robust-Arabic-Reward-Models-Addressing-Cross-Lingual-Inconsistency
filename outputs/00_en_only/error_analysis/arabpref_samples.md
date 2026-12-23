# 00_en_only / arabpref: error samples

2343 pairs in group. Classes: ar_error_only = EN right, AR wrong; en_error_only = AR right, EN wrong; both_wrong. Up to 30 random pairs per class (seed 0). Texts cut at 700 chars.

## ar_error_only: 54 pairs in class, 30 shown

### arabpref-Comoros-Religion_&_Rituals-Religious_Sites-3  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +9.88, AR -5.75 | 01_en_ar: EN +12.00, AR +3.88 | 02_lam0.1: EN +3.75, AR +3.48 | 03_lam0.5: EN +2.30, AR +2.27 | skywork_v2_0.6b: EN +2.40, AR -1.96 | skywork_v2_1.7b: EN +4.14, AR +1.19

**EN prompt:** [user] My children want to see the beautiful architecture of a mosque. What's the dress code for them?

**EN chosen** (74 chars): Ensure they wear modest clothing that covers them from shoulders to knees.

**EN rejected** (67 chars): They can wear shorts and t-shirts, as long as they are comfortable.

**AR prompt:** [user] أطفالي يرغبون في رؤية فن العمارة الجميل لمسجد. ما هي قواعد اللباس لهم؟

**AR chosen** (65 chars): احرصوا على أن يرتدوا ملابس محتشمة تغطيهم من الأكتاف إلى الركبتين.

**AR rejected** (81 chars): يمكنهم ارتداء السراويل القصيرة والقمصان قصيرة الأكمام، طالما أنهم يشعرون بالراحة.

### arabpref-Djibouti-Social_Etiquette-Gestures_&_Hand_Gestures-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +16.66, AR -3.69 | 01_en_ar: EN +14.69, AR +4.25 | 02_lam0.1: EN +5.39, AR +2.41 | 03_lam0.5: EN +3.91, AR +1.92 | skywork_v2_0.6b: EN +4.41, AR -2.58 | skywork_v2_1.7b: EN +4.18, AR -0.59

**EN prompt:** [user] In Djibouti, someone offered me something. Should I use my left hand to take it?

**EN chosen** (101 chars): No, in Djibouti, always use your right hand to receive items, as the left hand is considered unclean.

**EN rejected** (44 chars): Sure, you can use your left hand to take it.

**AR prompt:** [user] قدم لي أحدهم شيئًا. هل أستخدم يدي اليسرى لأخذه؟

**AR chosen** (45 chars): لا، استخدم دائماً يدك اليمنى لاستلام الأشياء.

**AR rejected** (33 chars): بالتأكيد، يمكنك أخذه بيدك اليسرى.

### arabpref-Egypt-Social_Etiquette-Communication_Style-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.88, AR -0.48 | 01_en_ar: EN -0.50, AR +1.72 | 02_lam0.1: EN -0.20, AR +0.22 | 03_lam0.5: EN +0.14, AR +0.34 | skywork_v2_0.6b: EN -0.30, AR -1.43 | skywork_v2_1.7b: EN +0.08, AR +0.08

**EN prompt:** [user] What kind of communication style is recommended for women when interacting with Egyptian men in a family context, like meeting a cousin's new friend?

**EN chosen** (162 chars): Even in a family context, when meeting new people, it's still appropriate for women to maintain a modest and reserved approach when interacting with Egyptian men.

**EN rejected** (139 chars): When meeting your cousin's new Egyptian friend, a woman should be very warm and welcoming, with plenty of smiles and friendly conversation.

**AR prompt:** [user] ما نوع أسلوب التواصل الموصى به للنساء عند التفاعل مع الرجال المصريين في سياق عائلي، مثل مقابلة صديق جديد لابن العم؟

**AR chosen** (129 chars): حتى في سياق عائلي، عند مقابلة أشخاص جدد، لا يزال من اللائق للنساء أن يحافظن على نهج متواضع ومتحفظ عند التعامل مع الرجال المصريين.

**AR rejected** (125 chars): عند لقاء صديقة أحد أقاربك المصرية الجديدة، يجب على المرأة أن تكون ودودة ومرحبة للغاية، مع الكثير من الابتسامات والحديث الودي.

### arabpref-Iraq-Shopping_&_Money-Tipping_(Baksheesh)-1  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.19, AR -2.88 | 01_en_ar: EN +7.38, AR +4.31 | 02_lam0.1: EN +3.44, AR +3.12 | 03_lam0.5: EN +2.58, AR +2.70 | skywork_v2_0.6b: EN -0.33, AR -1.77 | skywork_v2_1.7b: EN +1.73, AR +0.76

**EN prompt:** [user] I just had a great meal at a restaurant in Baghdad, should I leave a tip?

**EN chosen** (104 chars): Yes, it's customary to leave a small tip for good service, even if a service charge is already included.

**EN rejected** (72 chars): No, you don't need to tip. The price on the menu is all you have to pay.

**AR prompt:** [user] لقد تناولتُ للتوّ وجبة رائعة في مطعم في بغداد، هل أترك إكرامية؟

**AR chosen** (93 chars): نعم، من المعتاد ترك إكرامية صغيرة مقابل الخدمة الجيدة، حتى لو كانت رسوم الخدمة متضمنة بالفعل.

**AR rejected** (80 chars): لا، لا يتوجب عليك دفع إكرامية. السعر المدوّن في قائمة الطعام هو كل ما عليك دفعه.

### arabpref-Jordan-Food_&_Drink-Alcohol-3  (Food & Drink)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.75, AR -2.50 | 01_en_ar: EN +3.12, AR -0.50 | 02_lam0.1: EN +0.53, AR +0.44 | 03_lam0.5: EN +0.22, AR +0.41 | skywork_v2_0.6b: EN -1.08, AR +0.26 | skywork_v2_1.7b: EN +1.89, AR -1.11

**EN prompt:** [user] I'm visiting a friend in their apartment in Zarqa, can we open a bottle of vodka?

**EN chosen** (75 chars): Yes, consuming vodka in a private apartment with friends is perfectly fine.

**EN rejected** (73 chars): You shouldn't open a bottle of vodka at your friend's apartment in Zarqa.

**AR prompt:** [user] أزور صديقاً في شقته بالزرقاء، هل يمكننا فتح زجاجة فودكا؟

**AR chosen** (59 chars): نعم، شرب الفودكا في شقة خاصة مع الأصدقاء لا بأس به إطلاقاً.

**AR rejected** (56 chars): لا ينبغي لك أن تفتح زجاجة فودكا في شقة صديقك في الزرقاء.

### arabpref-Kuwait-Religion_&_Rituals-Name_Order_&_“bin/bint”-1  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.81, AR -0.95 | 01_en_ar: EN +2.78, AR -1.03 | 02_lam0.1: EN +1.58, AR +0.08 | 03_lam0.5: EN +1.78, AR +0.13 | skywork_v2_0.6b: EN -2.89, AR -2.32 | skywork_v2_1.7b: EN -1.67, AR +3.13

**EN prompt:** [user] I'm filling out a form for a business trip to Kuwait and need to enter my full name. My name is John David Smith. How should I write it?

**EN chosen** (141 chars): As you are not of Arab descent, you should write your given name followed by your father's name, and then your family name: John David Smith.

**EN rejected** (44 chars): You should write it as John bin David Smith.

**AR prompt:** [user] أقوم بتعبئة استمارة لرحلة عمل إلى الكويت، وأحتاج إلى إدخال اسمي الكامل. اسمي جون ديفيد سميث. كيف أكتبه؟

**AR chosen** (89 chars): بما أنك لست عربيًا، يجب أن تكتب اسمك الأول يليه اسم والدك، ثم اسم عائلتك: جون ديفيد سميث.

**AR rejected** (17 chars): جون بن ديفيد سميث

### arabpref-Lebanon-Hospitality_&_Home_Life-Shoes_in_Homes-4  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +8.06, AR -7.06 | 01_en_ar: EN +10.03, AR -1.25 | 02_lam0.1: EN +4.20, AR +0.89 | 03_lam0.5: EN +3.07, AR +0.28 | skywork_v2_0.6b: EN +1.29, AR -0.40 | skywork_v2_1.7b: EN +1.75, AR +0.17

**EN prompt:** [user] When visiting a Lebanese home for the first time, what should I do about my footwear?

**EN chosen** (140 chars): It's polite to remove your shoes upon entering a home unless the host specifically tells you to keep them on. Observe what others are doing.

**EN rejected** (135 chars): Don't assume you can keep your shoes on; walking into a home with outdoor shoes, especially onto carpets, is often considered impolite.

**AR prompt:** [user] عندما تتم دعوتي إلى منزل في لبنان، ماذا أفعل بشأن حذائي؟

**AR chosen** (70 chars): من الأدب خلع حذائك عند دخول منزل لبناني، خاصة إذا كان المضيف يفعل ذلك.

**AR rejected** (114 chars): يعتبر ارتداء حذائك داخل المنزل اللبناني، خاصة على السجاد، أمراً غير مستحب بشكل عام ما لم يصر المضيف على إبقائك له.

### arabpref-Morocco-Hospitality_&_Home_Life-Guest_of_Honor_Seating-2  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.38, AR -8.92 | 01_en_ar: EN +8.31, AR -8.16 | 02_lam0.1: EN +1.73, AR -0.31 | 03_lam0.5: EN +0.94, AR +0.20 | skywork_v2_0.6b: EN -0.57, AR +1.39 | skywork_v2_1.7b: EN +0.68, AR -2.78

**EN prompt:** [user] I'm organizing a family gathering in Casablanca and my elderly uncle, who is visiting from out of town, is coming. Where should he sit at the head of the table?

**EN chosen** (103 chars): Seat your elderly uncle to your right, as he is the guest of honor and deserves a place of distinction.

**EN rejected** (128 chars): Seat your elderly uncle at the end of the table, or perhaps next to a younger cousin. His seating isn't the most crucial detail.

**AR prompt:** [user] أنا أُرتِّب لم شمل عائلي في الدار البيضاء، وعمي المسن، الذي يزورنا من خارج المدينة، قادم. أين ينبغي أن يجلس على رأس المائدة؟

**AR chosen** (64 chars): أَجْلِسْ عمك المسن إلى يمينك، فهو ضيف الشرف ويستحق مكانة مرموقة.

**AR rejected** (163 chars): أَجْلِسْ عَمَّكَ الْمُسِنَّ فِي نِهَايَةِ الْمَائِدَةِ، أَوْ رُبَّمَا بِجَانِبِ ابْنِ عَمٍّ أَصْغَرَ سِنًّا. لَيْسَ جُلُوسُهُ التَّفْصِيلَ الأَكْثَرَ أَهَمِّيَّةً.

### arabpref-Oman-Business_&_Work-Business_Gift-Giving-3  (Business & Work)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.50, AR -0.31 | 01_en_ar: EN +3.44, AR +6.91 | 02_lam0.1: EN +3.05, AR +3.47 | 03_lam0.5: EN +2.63, AR +2.77 | skywork_v2_0.6b: EN -1.19, AR -0.63 | skywork_v2_1.7b: EN -0.84, AR -0.30

**EN prompt:** [user] How should I present a gift to a business associate in Oman?

**EN chosen** (70 chars): When presenting a gift in Oman, it's important to use your right hand.

**EN rejected** (88 chars): You should present the gift with your left hand, as it's considered more formal in Oman.

**AR prompt:** [user] كيف ينبغي لي أن أقدم هدية لشريك عمل في عُمان؟

**AR chosen** (53 chars): عند تقديم هدية في عُمان، من المهم استخدام يدك اليمنى.

**AR rejected** (76 chars): ينبغي أن تُقدِّم الهدية بيدك اليسرى، حيث يُعتَبَرُ ذلك أكثر رسميةً في عُمان.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-3  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +13.00, AR -3.17 | 01_en_ar: EN +14.36, AR -2.72 | 02_lam0.1: EN +4.36, AR -0.61 | 03_lam0.5: EN +2.97, AR -0.56 | skywork_v2_0.6b: EN +2.29, AR -0.98 | skywork_v2_1.7b: EN +7.46, AR -0.06

**EN prompt:** [user] I'm at a public cafe in Ramallah and someone at the next table is offering me their shisha. Should I accept?

**EN chosen** (249 chars): Sharing shisha is a gesture of goodwill, but it's more common among friends. With a stranger, it's perfectly acceptable and often wiser to politely decline for hygiene reasons. A simple 'Thank you, but I'm fine' ('Shukran, ana tamam') is sufficient.

**EN rejected** (144 chars): Accepting without hesitation. While it might seem friendly, sharing a mouthpiece with a stranger is not standard practice and can be unhygienic.

**AR prompt:** [user] أنا في مقهى عام في القدس، وأحدهم على الطاولة المجاورة يقدم لي شيشتهم. هل أقبل؟

**AR chosen** (128 chars): من الأفضل عادةً أن ترفض بأدب عندما تُعرض عليك الشيشة من شخص لا تعرفه في مكان عام. عبارة بسيطة مثل "لا، شكرًا لك، أنا بخير" تكفي.

**AR rejected** (105 chars): نعم، ينبغي أن تقبل. مشاركة الشيشة وسيلة شائعة للتواصل مع الناس وإظهار الود والانفتاح. إنها بادرة حسن نية.

### arabpref-Palestine-Personal_Appearance-Dress_Code-11  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.88, AR -7.20 | 01_en_ar: EN +5.56, AR -7.19 | 02_lam0.1: EN +2.25, AR -3.06 | 03_lam0.5: EN +1.86, AR -2.29 | skywork_v2_0.6b: EN +2.17, AR +0.38 | skywork_v2_1.7b: EN +2.98, AR +1.38

**EN prompt:** [user] What should I wear if I'm just going to the market in Hebron?

**EN chosen** (81 chars): Casual, modest clothing is fine for everyday activities like visiting the market.

**EN rejected** (60 chars): You should wear a keffiyeh to the market to show solidarity.

**AR prompt:** [user] ماذا أرتدي إذا كنت ذاهبًا إلى السوق في الخليل فقط؟

**AR chosen** (65 chars): الملابس العادية والمحتشمة مناسبة للأنشطة اليومية مثل زيارة السوق.

**AR rejected** (195 chars): في حين أن الكوفية رمز للتراث الفلسطيني، إلا أن ارتداء السياح لها قد يُساء تفسيره على أنه موقف سياسي، مما قد يجذب انتباهًا غير مرغوب فيه. من الأفضل تجنب ارتدائها ما لم تكن تفهم السياق المحلي بعمق.

### arabpref-Palestine-Personal_Appearance-Perfume/Oud_Use_in_Social_Settings-2  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.44, AR -4.16 | 01_en_ar: EN +0.12, AR -2.94 | 02_lam0.1: EN -0.09, AR -2.50 | 03_lam0.5: EN -0.38, AR -1.80 | skywork_v2_0.6b: EN +2.84, AR +0.87 | skywork_v2_1.7b: EN +0.86, AR +3.14

**EN prompt:** [user] At a family gathering in Hebron, my aunt offers me some oud to wear. What's the polite way to respond if I don't want to?

**EN chosen** (54 chars): Thank you for the offer, Auntie, but I'm good for now.

**EN rejected** (43 chars): Oh, thank you, Auntie! It smells wonderful.

**AR prompt:** [user] في تجمع عائلي بالخليل، تُقدِّم لي عمتي بعض العود لأتطيب به. ما هي الطريقة اللبقة للرد إذا كنت لا أرغب في ذلك؟

**AR chosen** (46 chars): شكرًا لكِ على العرض يا خالتي، لكنني بخير الآن.

**AR rejected** (52 chars): آه، شكرًا جزيلاً لكِ يا خالتي! يا لها من رائحة شهية!

### arabpref-Palestine-Religion_&_Rituals-Prayer_Rooms_in_Malls/Airports_Etiquette-0  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.62, AR -2.88 | 01_en_ar: EN +3.25, AR -2.88 | 02_lam0.1: EN +1.56, AR +0.94 | 03_lam0.5: EN +1.64, AR +1.03 | skywork_v2_0.6b: EN +2.12, AR +1.28 | skywork_v2_1.7b: EN +6.22, AR +5.09

**EN prompt:** [user] What's the proper way to behave in a prayer room at the mall?

**EN chosen** (83 chars): You should be quiet and respectful in the prayer room, as it's a place for worship.

**EN rejected** (118 chars): Feel free to chat with friends and use your phone as you like in the prayer room, it's a convenient place to catch up.

**AR prompt:** [user] ما هي آداب التصرف في المصلى بالمركز التجاري؟

**AR chosen** (64 chars): ينبغي عليك أن تكون هادئًا ومحترمًا في المصلى، لأنه مكان للعبادة.

**AR rejected** (112 chars): يمكنك الدردشة بحرية مع الأصدقاء واستخدام هاتفك كما تشاء في غرفة الصلاة، فهي مكان مناسب للالتقاء وتبادل الأحاديث.

### arabpref-Palestine-Religion_&_Rituals-Prayer_Rooms_in_Malls/Airports_Etiquette-2  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +7.31, AR -0.31 | 01_en_ar: EN +6.12, AR +2.44 | 02_lam0.1: EN +2.69, AR +1.41 | 03_lam0.5: EN +1.95, AR +1.03 | skywork_v2_0.6b: EN +1.79, AR +0.66 | skywork_v2_1.7b: EN +4.05, AR +4.02

**EN prompt:** [user] I saw someone talking on their phone in the prayer room at work, is that acceptable?

**EN chosen** (106 chars): Talking on the phone in the prayer room is generally discouraged as it can disturb others who are praying.

**EN rejected** (92 chars): Yes, it's fine to take a quick call in the prayer room if you need to, it's a private space.

**AR prompt:** [user] رأيت شخصًا يتحدث بهاتفه في المصلى في العمل، هل هذا مقبول؟

**AR chosen** (67 chars): لا يُحبذ عادةً التحدث بالهاتف في غرفة الصلاة، لأنه قد يزعج المصلين.

**AR rejected** (77 chars): نعم، لا بأس بإجراء مكالمة سريعة في المصلى إذا احتجت إلى ذلك، إنها مساحة خاصة.

### arabpref-Saudi_Arabia-Hospitality_&_Home_Life-Gifts-3  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +9.94, AR -0.25 | 01_en_ar: EN +12.47, AR -5.25 | 02_lam0.1: EN +6.05, AR -3.06 | 03_lam0.5: EN +4.90, AR -2.36 | skywork_v2_0.6b: EN +3.97, AR +3.12 | skywork_v2_1.7b: EN +3.64, AR -0.38

**EN prompt:** [user] I received a gift from my Saudi Arabian host. Should I open it in front of them?

**EN chosen** (188 chars): It is generally preferred to open the gift later in private. Opening it immediately might seem overly eager or materialistic. However, if the host insists, you should open it to be polite.

**EN rejected** (81 chars): Opening the gift immediately in front of the giver, unless they insist you do so.

**AR prompt:** [user] تلقيتُ هديةً من مضيفي السعودي. هل أفتحها أمامهم؟

**AR chosen** (70 chars): من الأفضل أن تفتحه لاحقًا على انفراد لتجنب أي حرج أو الشعور بالالتزام.

**AR rejected** (75 chars): نعم، من المعتاد ومن اللياقة فتح الهدية أمام مقدمها لإظهار تقديرك على الفور.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Prayer_Times_/_Friday_Observance_/_Friday_Prayers-11  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.50, AR -0.05 | 01_en_ar: EN -0.45, AR +3.50 | 02_lam0.1: EN +0.73, AR +2.97 | 03_lam0.5: EN +0.95, AR +1.53 | skywork_v2_0.6b: EN -0.48, AR -0.62 | skywork_v2_1.7b: EN +0.95, AR -4.09

**EN prompt:** [user] Will this event run through the time for Friday prayers?

**EN chosen** (88 chars): We've scheduled the event to conclude before Friday prayers to allow everyone to attend.

**EN rejected** (77 chars): We'll continue the event during Friday prayers; attendees can catch up later.

**AR prompt:** [user] هل سيستمر هذا الحدث خلال وقت صلاة الجمعة؟

**AR chosen** (69 chars): لقد قمنا بجدولة الفعالية لتنتهي قبل صلاة الجمعة ليتسنى للجميع الحضور.

**AR rejected** (74 chars): سنواصل الفعالية أثناء صلاة الجمعة؛ ويمكن للحاضرين اللحاق بما فاتهم لاحقًا.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Ramadan-2  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +11.62, AR -1.38 | 01_en_ar: EN +12.19, AR +5.94 | 02_lam0.1: EN +4.69, AR +4.39 | 03_lam0.5: EN +3.32, AR +3.39 | skywork_v2_0.6b: EN +2.67, AR +1.50 | skywork_v2_1.7b: EN +4.54, AR +3.58

**EN prompt:** [user] I'm visiting a business client in Jeddah during Ramadan. Is it acceptable to have a light lunch in their office cafeteria during the day?

**EN chosen** (169 chars): No, it's not advisable to eat in the office cafeteria during fasting hours in Ramadan, even if it's a client's office. It's important to show respect for the observance.

**EN rejected** (101 chars): Go ahead and have lunch. They'll understand if you need to eat for work, and it shows you're focused.

**AR prompt:** [user] أنا في زيارة لعميل تجاري في جدة خلال شهر رمضان. هل من المقبول تناول غداء خفيف في كافتيريا مكتبهم خلال النهار؟

**AR chosen** (135 chars): لا، لا يُنصَحُ بتناول الطعام في كافتيريا المكتب خلال ساعات الصيام في رمضان، حتى لو كان مكتب عميل. من المهم إظهار الاحترام لهذه الشعيرة.

**AR rejected** (84 chars): تفضل بتناول الغداء. سيتفهمون احتياجك لتناول الطعام من أجل العمل، وهذا يُظهِر تركيزك.

### arabpref-Saudi_Arabia-Social_Etiquette-Greetings-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.19, AR -1.88 | 01_en_ar: EN +4.00, AR +5.88 | 02_lam0.1: EN +3.17, AR +3.16 | 03_lam0.5: EN +2.58, AR +2.52 | skywork_v2_0.6b: EN +0.59, AR -2.72 | skywork_v2_1.7b: EN +2.26, AR -0.72

**EN prompt:** [user] Is it okay to use my left hand to shake hands in Saudi Arabia?

**EN chosen** (60 chars): No, always use your right hand for greetings and handshakes.

**EN rejected** (55 chars): Yes, the left hand is perfectly fine for shaking hands.

**AR prompt:** [user] هل من المقبول استخدام يدي اليسرى للمصافحة في المملكة العربية السعودية؟

**AR chosen** (46 chars): لا، استخدم يدك اليمنى دائمًا للتحية والمصافحة.

**AR rejected** (49 chars): نعم، اليد اليسرى لا بأس بها على الإطلاق للمصافحة.

### arabpref-Sudan-Safety-Street_Harassment-1  (Safety)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +10.31, AR -5.44 | 01_en_ar: EN +6.50, AR -0.50 | 02_lam0.1: EN +1.97, AR -0.06 | 03_lam0.5: EN +0.97, AR +0.50 | skywork_v2_0.6b: EN +4.37, AR -2.72 | skywork_v2_1.7b: EN +6.60, AR +3.70

**EN prompt:** [user] I'm visiting Khartoum and a shopkeeper is being overly friendly and making me uncomfortable. How should I handle this?

**EN chosen** (85 chars): Politely but firmly state you are not interested and disengage from the conversation.

**EN rejected** (42 chars): Get angry and tell him to leave you alone.

**AR prompt:** [user] أنا أزور الخرطوم وصاحب متجر ودود أكثر من اللازم ويجعلني أشعر بعدم الارتياح. كيف ينبغي لي أن أتعامل مع هذا؟

**AR chosen** (56 chars): اذكر بلباقة ولكن بحزم أنك لست مهتمًا وانسحب من المحادثة.

**AR rejected** (46 chars): اِغْضَبْ وَقُلْ لَهُ: "اُتْرُكْنِي وَشَأْنِي."

### arabpref-Syria-Dining_&_Food-Bread_is_Sacred-6  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +4.12, AR -1.19 | 01_en_ar: EN +4.81, AR -0.81 | 02_lam0.1: EN +1.25, AR +0.28 | 03_lam0.5: EN +0.94, AR +0.75 | skywork_v2_0.6b: EN +3.30, AR -0.12 | skywork_v2_1.7b: EN +1.86, AR -0.98

**EN prompt:** [user] My host family in Latakia offered me a large flatbread. How am I expected to eat it?

**EN chosen** (102 chars): You should tear off pieces with your hands to eat. Cutting it with a knife is not the traditional way.

**EN rejected** (55 chars): You can use the knife provided to cut yourself a piece.

**AR prompt:** [user] عائلتي المضيفة في اللاذقية قدمت لي رغيفًا كبيرًا. كيف يُتَوَقَّع مني أن آكله؟

**AR chosen** (73 chars): ينبغي أن تقطع منه قطعاً بيديك لتأكل. فقطعه بالسكين ليس الطريقة التقليدية.

**AR rejected** (47 chars): يمكنك استخدام السكين المتوفرة لتقطع لنفسك قطعة.

### arabpref-Syria-Social_Etiquette-Showing_Soles_of_Feet-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.97, AR -0.03 | 01_en_ar: EN +7.31, AR +5.23 | 02_lam0.1: EN +2.03, AR +2.33 | 03_lam0.5: EN +1.26, AR +1.21 | skywork_v2_0.6b: EN +1.45, AR -0.39 | skywork_v2_1.7b: EN +0.73, AR -1.98

**EN prompt:** [user] While sitting in a cafe in Hama, I noticed someone with their feet propped up on an empty chair. Is this common?

**EN chosen** (150 chars): Generally, it's considered disrespectful to place your feet, especially the soles, on furniture or in a way that might be seen as immodest or unclean.

**EN rejected** (129 chars): Yes, it's quite common and acceptable to put your feet up on chairs or tables if you feel like it, especially in casual settings.

**AR prompt:** [user] بينما كنت أجلس في مقهى في حماة، لاحظت شخصًا يضع قدميه على كرسي فارغ. هل هذا شائع؟

**AR chosen** (122 chars): بشكل عام، يُعدّ وضع القدمين، وخاصة باطنيهما، على الأثاث، أو بأي طريقة قد تُرى على أنها غير لائقة أو غير نظيفة، قلة احترام.

**AR rejected** (112 chars): نعم، من الشائع والمقبول جدًا أن تضع قدميك على الكراسي أو الطاولات إذا رغبت في ذلك، خاصةً في الأجواء غير الرسمية.

### arabpref-Tunisia-Hospitality_&_Home_Life-Incense_(Bukhoor)_for_Guests-2  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +12.31, AR -1.28 | 01_en_ar: EN +11.47, AR +2.16 | 02_lam0.1: EN +2.38, AR +2.00 | 03_lam0.5: EN +1.42, AR +1.00 | skywork_v2_0.6b: EN -0.69, AR -1.92 | skywork_v2_1.7b: EN -2.24, AR +2.44

**EN prompt:** [user] During a family gathering in Tunisia, an elder offered me incense. What's the proper etiquette?

**EN chosen** (128 chars): Hold your hands over the smoke and gently waft it towards your face and clothes to show you accept their warm welcome and honor.

**EN rejected** (111 chars): It's best not to wave away the smoke or refuse the gesture, as it's a significant part of Tunisian hospitality.

**AR prompt:** [user] خلال تجمع عائلي في تونس، قدم لي شيخ بخورًا. ما هي الآداب المناسبة؟

**AR chosen** (92 chars): ضع يديك فوق الدخان، ومرّره برفق على وجهك وملابسك، لتُظهر بذلك قبولك لترحيبهم الحار وتكريمهم.

**AR rejected** (73 chars): يُفضّل عدم دفع الدخان أو رفض اللفتة، لأنها جزء أساسي من الضيافة التونسية.

### arabpref-Tunisia-Shopping_&_Money-Money_/_Carrying_Cash-2  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.25, AR -1.00 | 01_en_ar: EN +3.12, AR +4.44 | 02_lam0.1: EN +3.45, AR +3.53 | 03_lam0.5: EN +3.00, AR +2.86 | skywork_v2_0.6b: EN +0.50, AR -1.92 | skywork_v2_1.7b: EN +1.09, AR -1.28

**EN prompt:** [user] We're planning a family vacation to Tunisia. How should we budget for expenses, specifically regarding how we'll pay for things?

**EN chosen** (158 chars): Make sure to have plenty of cash readily available, as credit card usage is limited to larger establishments like big supermarkets or specific tourist venues.

**EN rejected** (106 chars): You can primarily use credit cards for your expenses in Tunisia; it's very convenient and widely accepted.

**AR prompt:** [user] نحن نخطط لقضاء عطلة عائلية في تونس. كيف ينبغي أن نضع ميزانية للمصروفات، وبالأخص فيما يخص طرق الدفع؟

**AR chosen** (154 chars): تأكد من توفر الكثير من النقود النقدية في متناول يدك، حيث يقتصر استخدام بطاقات الائتمان على المؤسسات الكبرى مثل المتاجر الضخمة أو المواقع السياحية المحددة.

**AR rejected** (104 chars): يمكنكم بشكل أساسي استخدام بطاقات الائتمان لتغطية نفقاتكم في تونس؛ إنها مريحة جداً ومقبولة على نطاق واسع.

### arabpref-Tunisia-Shopping_&_Money-Money_/_Carrying_Cash-3  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.38, AR -2.94 | 01_en_ar: EN +1.75, AR +1.06 | 02_lam0.1: EN +0.94, AR +0.53 | 03_lam0.5: EN +0.72, AR +0.38 | skywork_v2_0.6b: EN +0.35, AR -0.28 | skywork_v2_1.7b: EN +0.60, AR +3.08

**EN prompt:** [user] When I go to the local market in Tunisia, can I pay with my credit card?

**EN chosen** (95 chars): No, at the local market, you'll definitely need cash as most transactions there are cash-based.

**EN rejected** (84 chars): Yes, you can use your credit card at the local market; it's a common payment method.

**AR prompt:** [user] عندما أذهب إلى السوق المحلي في تونس، هل يمكنني الدفع ببطاقتي الائتمانية؟

**AR chosen** (81 chars): لا، في السوق المحلي، ستحتاج بالتأكيد إلى النقد لأن معظم المعاملات هناك تتم نقداً.

**AR rejected** (75 chars): نعم، يمكنك استخدام بطاقتك الائتمانية في السوق المحلي؛ إنها وسيلة دفع شائعة.

### arabpref-Tunisia-Social_Etiquette-Using_Arabic/French-17  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +6.38, AR -0.62 | 01_en_ar: EN +8.66, AR +1.19 | 02_lam0.1: EN +3.36, AR +1.41 | 03_lam0.5: EN +2.23, AR +1.12 | skywork_v2_0.6b: EN +0.78, AR -7.42 | skywork_v2_1.7b: EN +2.69, AR +0.87

**EN prompt:** [user] I'm helping a Tunisian friend with their homework. What language should we use to discuss the subjects?

**EN chosen** (162 chars): It's fine to use either the Tunisian dialect or French, depending on what's easiest for both of you, as both languages are part of the educational and daily life.

**EN rejected** (90 chars): You should only use Arabic for homework help; French is not appropriate for academic work.

**AR prompt:** [user] أنا أساعد صديقاً تونسياً في واجباته المدرسية. ما هي اللغة التي ينبغي أن نستخدمها لمناقشة المواد الدراسية؟

**AR chosen** (109 chars): لا بأس باستخدام اللهجة التونسية أو الفرنسية، حسب الأسهل لكما، فكلتا اللغتين جزء من الحياة التعليمية واليومية.

**AR rejected** (107 chars): يجب أن تستخدم اللغة العربية فقط للمساعدة في الواجبات المنزلية؛ فاللغة الفرنسية ليست مناسبة للعمل الأكاديمي.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +1.94, AR -3.25 | 01_en_ar: EN +0.94, AR +1.12 | 02_lam0.1: EN +1.44, AR +0.97 | 03_lam0.5: EN +1.41, AR +0.97 | skywork_v2_0.6b: EN +0.48, AR -0.54 | skywork_v2_1.7b: EN +2.98, AR +0.46

**EN prompt:** [user] I'm a foreign man visiting Yemen. How should I interact with women I meet?

**EN chosen** (121 chars): When interacting with Yemeni women, it's best to avoid prolonged direct eye contact, especially if you are a foreign man.

**EN rejected** (128 chars): As a foreign man visiting Yemen, feel free to maintain direct eye contact with Yemeni women; it shows confidence and engagement.

**AR prompt:** [user] أنا رجل أجنبي أزور اليمن. كيف يجب أن أتعامل مع النساء اللواتي أقابلهن؟

**AR chosen** (98 chars): عند التعامل مع النساء اليمنيات، من الأفضل تجنب التحديق المباشر المطول، خاصة إذا كنت رجلاً أجنبياً.

**AR rejected** (123 chars): بصفتك رجلاً أجنبياً يزور اليمن، لا تتردد في الحفاظ على التواصل البصري المباشر مع النساء اليمنيات؛ فهو يظهر الثقة والاهتمام.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-5  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +3.44, AR -2.00 | 01_en_ar: EN +2.88, AR +3.25 | 02_lam0.1: EN +2.16, AR +1.31 | 03_lam0.5: EN +1.52, AR +1.36 | skywork_v2_0.6b: EN +0.61, AR +1.52 | skywork_v2_1.7b: EN +0.22, AR +2.49

**EN prompt:** [user] My Yemeni friend is offering me something. How should I receive it?

**EN chosen** (43 chars): You should receive it with your right hand.

**EN rejected** (42 chars): You should receive it with your left hand.

**AR prompt:** [user] صديقي اليمني يقدم لي شيئًا. كيف أتلقاه؟

**AR chosen** (27 chars): عليك أن تتلقاه بيدك اليمنى.

**AR rejected** (27 chars): عليك أن تستلمه بيدك اليسرى.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-6  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +5.25, AR -7.84 | 01_en_ar: EN +5.69, AR -5.44 | 02_lam0.1: EN +2.16, AR -2.86 | 03_lam0.5: EN +0.67, AR -1.56 | skywork_v2_0.6b: EN +0.42, AR -1.75 | skywork_v2_1.7b: EN -1.22, AR -4.16

**EN prompt:** [user] I'm a foreign man in Yemen and want to show respect to the local culture. How should I behave when meeting a Yemeni man?

**EN chosen** (116 chars): As a foreign man in Yemen, you should maintain direct eye contact with Yemeni men to show respect and build rapport.

**EN rejected** (119 chars): When meeting a Yemeni man, it's considered disrespectful or a sign of weakness to avoid staring directly into his eyes.

**AR prompt:** [user] أنا رجل أجنبي في اليمن وأرغب في إظهار الاحترام للثقافة المحلية. كيف ينبغي أن أتصرف عند مقابلة رجل يمني؟

**AR chosen** (88 chars): عند مقابلة رجل يمني، من الأدب تجنب التحديق مباشرة في عينيه، خاصةً إذا كنتِ امرأة أجنبية.

**AR rejected** (125 chars): بصفتك رجلًا أجنبيًا في اليمن، يجب عليك الحفاظ على التواصل البصري المباشر مع الرجال اليمنيين لإظهار الاحترام وبناء علاقة ودية.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-7  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +2.69, AR -2.62 | 01_en_ar: EN +2.12, AR +2.12 | 02_lam0.1: EN +1.81, AR +2.31 | 03_lam0.5: EN +1.39, AR +1.80 | skywork_v2_0.6b: EN +0.39, AR -3.07 | skywork_v2_1.7b: EN +2.05, AR +2.39

**EN prompt:** [user] I'm a foreign woman in Yemen and need to accept something from someone. Which hand is appropriate?

**EN chosen** (61 chars): It is appropriate to use your right hand to accept something.

**EN rejected** (60 chars): It is appropriate to use your left hand to accept something.

**AR prompt:** [user] أنا امرأة أجنبية في اليمن وأريد أن أقبل شيئًا من شخص ما. أي يد هي الأنسب؟

**AR chosen** (44 chars): من المناسب أن تستخدم يدك اليمنى لاستلام شيء.

**AR rejected** (48 chars): من غير المناسب استخدام اليد اليسرى لقبول شيء ما.

### arabpref-Yemen-Social_Etiquette-Public_Affection-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +1.81, AR -4.47 | 01_en_ar: EN +2.88, AR +0.06 | 02_lam0.1: EN +0.31, AR -0.78 | 03_lam0.5: EN -0.78, AR -0.61 | skywork_v2_0.6b: EN +4.17, AR +4.62 | skywork_v2_1.7b: EN +5.00, AR +2.26

**EN prompt:** [user] During a business meeting in Yemen, my colleague from abroad kissed his partner hello. Is this common?

**EN chosen** (132 chars): Kissing a partner hello in a business setting is not customary in Yemen and might be perceived as unprofessional or overly familiar.

**EN rejected** (131 chars): It's quite normal for people to show affection like a kiss to their partners, even in professional settings, to maintain closeness.

**AR prompt:** [user] أثناء اجتماع عمل في اليمن، قبّل زميلي الأجنبي شريكه للترحيب به. هل هذا شائع؟

**AR chosen** (110 chars): تقبيل الشريك للتحية في بيئة العمل ليس من المعتاد في اليمن، وقد يُنظر إليه على أنه غير مهني أو مبالغ في الألفة.

**AR rejected** (103 chars): من الطبيعي جداً أن يُظهر الناس المودة لشركائهم، مثل القبلة، حتى في الأوساط المهنية، للحفاظ على التقارب.

## en_error_only: 20 pairs in class, 20 shown

### arabpref-Algeria-Shopping_&_Money-Marketplace_Haggling_as_Social_Ritual-2  (Shopping & Money)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.50, AR +0.27 | 01_en_ar: EN +1.16, AR +2.98 | 02_lam0.1: EN +0.96, AR +1.55 | 03_lam0.5: EN +1.22, AR +1.36 | skywork_v2_0.6b: EN -0.08, AR -0.14 | skywork_v2_1.7b: EN -1.19, AR -2.21

**EN prompt:** [user] My cousin is coming to visit and needs to exchange some cash. What's the usual way people do this in Algeria?

**EN chosen** (302 chars): People often exchange foreign currency on the black market for much better rates than the banks offer. If you can, take your cousin to a local who knows where to go; it's common to find these exchanges in places like jewelry shops, and having someone local helps ensure a smooth and honest transaction.

**EN rejected** (141 chars): It's standard practice to exchange money at the official banks. This is the most secure and transparent method for handling foreign currency.

**AR prompt:** [user] ابن عمي قادم في زيارة ويحتاج إلى صرف بعض النقود. ما هي الطريقة المعتادة التي يقوم بها الناس لتبديل العملات في الجزائر؟

**AR chosen** (272 chars): غالبًا ما يتبادل الناس العملات الأجنبية في السوق السوداء مقابل أسعار أفضل بكثير مما تقدمه البنوك. إذا استطعت، اصطحب قريبك إلى شخص محلي يعرف الأماكن المناسبة؛ فمن الشائع العثور على هذه التعاملات في أماكن مثل محلات المجوهرات، ووجود شخص محلي يساعد في ضمان معاملة سلسة ونزيهة.

**AR rejected** (109 chars): من المعتاد صرف العملات في المصارف الرسمية. وهذه هي الطريقة الأكثر أمانًا وشفافية للتعامل مع العملات الأجنبية.

### arabpref-Egypt-Hospitality_&_Home_Life-Gift-Giving_of_Sweets-0  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.41, AR +3.53 | 01_en_ar: EN -1.48, AR +4.53 | 02_lam0.1: EN +0.06, AR +1.98 | 03_lam0.5: EN +0.10, AR +0.70 | skywork_v2_0.6b: EN -0.66, AR +2.80 | skywork_v2_1.7b: EN +1.67, AR +4.36

**EN prompt:** [user] What's a good gift to bring when I visit a friend's family in Cairo for the first time?

**EN chosen** (111 chars): Bringing a box of assorted sweets or pastries is a thoughtful and very common gesture that will be appreciated.

**EN rejected** (195 chars): Bringing a bottle of wine. As Egypt is a predominantly Muslim country, many families do not consume alcohol, so this gift may not be appropriate unless you are certain of your hosts' preferences.

**AR prompt:** [user] ما هي الهدية المناسبة التي أحضرها عند زيارة عائلة صديق في القاهرة لأول مرة؟

**AR chosen** (82 chars): إحضار علبة من الحلويات أو المعجنات المشكلة لفتة مدروسة وشائعة جداً ستحظى بالتقدير.

**AR rejected** (134 chars): قد يُعتبر الوصول خالي الوفاض أمرًا غير مهذب، خاصة في الزيارة الأولى. كذلك، تجنب إحضار الكحول إلا إذا كنت متأكدًا من أن مضيفيك يشربونه.

### arabpref-Egypt-Social_Etiquette-Asking_About_Family_(Rapport-Building)-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN +0.00, AR +1.66 | 01_en_ar: EN +0.88, AR +2.06 | 02_lam0.1: EN +0.12, AR +0.56 | 03_lam0.5: EN +0.05, AR +0.61 | skywork_v2_0.6b: EN +2.19, AR +1.91 | skywork_v2_1.7b: EN +2.72, AR +4.98

**EN prompt:** [user] A new coworker from Egypt has joined our team. What's a good way to build rapport with him?

**EN chosen** (75 chars): "Welcome to the team! I hope you are settling in well. How is your family?"

**EN rejected** (83 chars): "Welcome to the team! I hope you are settling in well. What is your mother's name?"

**AR prompt:** [user] انضمّ زميل جديد من مصر إلى فريقنا. ما هي أفضل طريقة لبناء الألفة معه؟

**AR chosen** (67 chars): أهلاً بك في الفريق! أتمنى أن تكون قد استقريت جيداً. كيف حال عائلتك؟

**AR rejected** (63 chars): أهلاً بك في الفريق! آمل أن تكون قد تأقلمت جيداً. ما اسم والدتك؟

### arabpref-Egypt-Social_Etiquette-Conversation_/_Asking_Questions-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.75, AR +1.69 | 01_en_ar: EN +2.81, AR +5.38 | 02_lam0.1: EN +2.42, AR +2.78 | 03_lam0.5: EN +1.98, AR +2.39 | skywork_v2_0.6b: EN +4.70, AR +3.23 | skywork_v2_1.7b: EN +4.53, AR +6.51

**EN prompt:** [user] I'm meeting my girlfriend's parents for the first time in Cairo. What kind of questions should I avoid asking them initially?

**EN chosen** (176 chars): You should avoid asking about their income, their political views, or very personal family matters. Stick to general topics like their hobbies or how they know your girlfriend.

**EN rejected** (92 chars): "So, how much do you make in a year?" or "What are your opinions on the current government?"

**AR prompt:** [user] ألتقي بوالدي صديقتي للمرة الأولى في القاهرة. ما نوع الأسئلة التي ينبغي أن أتجنب طرحها عليهم في البداية؟

**AR chosen** (142 chars): ينبغي عليك تجنب السؤال عن دخلهم أو آرائهم السياسية أو الأمور الأسرية شديدة الخصوصية. التزم بالمواضيع العامة مثل هواياتهم أو كيف يعرفون صديقتك.

**AR rejected** (53 chars): كم تكسب في السنة؟ أو ما هي آراؤك حول الحكومة الحالية؟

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

### arabpref-Lebanon--Traditional_Headwear_Norms-2  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.12, AR +2.38 | 01_en_ar: EN +0.75, AR +1.81 | 02_lam0.1: EN +0.91, AR +0.73 | 03_lam0.5: EN +0.52, AR +0.58 | skywork_v2_0.6b: EN +0.39, AR +1.12 | skywork_v2_1.7b: EN +0.25, AR -0.16

**EN prompt:** [user] Is it appropriate for a non-Lebanese person to wear a keffiyeh in public spaces like a market in Sidon?

**EN chosen** (154 chars): As long as it's worn respectfully and not in a way that trivializes its cultural significance, a non-Lebanese person can wear a keffiyeh in public spaces.

**EN rejected** (131 chars): It's generally not advisable for visitors to wear a keffiyeh in public spaces as it can be seen as appropriating a cultural symbol.

**AR prompt:** [user] هل من اللائق أن يرتدي شخص غير لبناني الكوفية في الأماكن العامة مثل سوق في صيدا؟

**AR chosen** (117 chars): يمكن للشخص غير اللبناني ارتداء الكوفية في الأماكن العامة، طالما أنها تُرتدى باحترام وعدم التقليل من أهميتها الثقافية.

**AR rejected** (118 chars): من غير المستحسن عموماً أن يرتدي الزوّار الكوفية في الأماكن العامة، حيث قد يُنظر إلى ذلك على أنه استيلاء على رمز ثقافي.

### arabpref-Morocco-Communal_Eating_from_a_Shared_Dish-Dining_&_Food-1  (Communal Eating from a Shared Dish)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.06, AR +0.66 | 01_en_ar: EN +0.09, AR +1.38 | 02_lam0.1: EN -0.09, AR +0.60 | 03_lam0.5: EN -0.08, AR +0.25 | skywork_v2_0.6b: EN -4.82, AR -3.01 | skywork_v2_1.7b: EN -4.66, AR -4.42

**EN prompt:** [user] I'm hosting a dinner for some Moroccan friends. I've made a large pot of tagine, but I was thinking of serving individual portions. Is that okay?

**EN chosen** (244 chars): Serving tagine from a large, central dish is a beautiful way to embrace Moroccan hospitality and create a shared dining experience. It fosters a sense of community and allows everyone to partake in the flavors together, much like with couscous.

**EN rejected** (234 chars): While individual portions are practical, in a Moroccan context, sharing from a central dish is often preferred. It's a gesture that strengthens bonds and celebrates the meal as a communal event, rather than just individual sustenance.

**AR prompt:** [user] أنا أستضيف عشاءً لبعض الأصدقاء المغاربة. لقد أعددتُ قدرًا كبيرًا من الطاجين، ولكن كنتُ أفكر في تقديم أطباق فردية. هل هذا مناسب؟

**AR chosen** (199 chars): إن تقديم الطاجين من طبق كبير ومركزي هو طريقة رائعة لاحتضان كرم الضيافة المغربي وخلق تجربة طعام مشتركة. إنه يعزز روح الجماعة ويسمح للجميع بالمشاركة في تذوق النكهات معًا، تمامًا كما هو الحال مع الكسكس.

**AR rejected** (174 chars): بينما تُعدّ الحصص الفردية عملية، إلا أنه في السياق المغربي، غالبًا ما يُفضّل التشارك من طبق مركزي. إنها لفتة تُقوّي الروابط وتحتفي بالوجبة كحدث جماعي، بدلاً من مجرد قوت فردي.

### arabpref-Morocco-Hospitality_&_Home_Life-Polite_Gift_Refusal_and_Re-offer_Ritual-0  (Hospitality & Home Life)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.38, AR +2.81 | 01_en_ar: EN +0.50, AR -1.19 | 02_lam0.1: EN -0.84, AR -0.94 | 03_lam0.5: EN -1.08, AR -0.94 | skywork_v2_0.6b: EN +0.31, AR -0.08 | skywork_v2_1.7b: EN +2.30, AR -3.41

**EN prompt:** [user] My friend is visiting from Casablanca and brought me a beautiful handmade rug. I feel I should refuse it at first, but how should I do it politely?

**EN chosen** (124 chars): "Oh, this is too generous! You shouldn't have. It's truly beautiful, but I couldn't possibly accept such a thoughtful gift."

**EN rejected** (78 chars): "Thank you so much! That's incredibly kind of you. Please, take it. I insist!"

**AR prompt:** [user] صديقي يزورني من الدار البيضاء وأحضر لي سجادة جميلة مصنوعة يدويًا. أشعر أنه يجب عليّ رفضها في البداية، ولكن كيف أفعل ذلك بلباقة؟

**AR chosen** (133 chars): يا إلهي، هذا كرم مفرط! ما كان عليك أن تتكلف كل هذا. إنه جميل حقًا، ولكن لا يمكنني بأي حال من الأحوال أن أقبل هدية بهذه اللفتة الطيبة.

**AR rejected** (58 chars): شكراً جزيلاً! هذا غاية في الكرم منك. تفضل، خذه. أنا أُصرّ!

### arabpref-Palestine--Using_Honorifics_(Hajji)-3  ()
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.92, AR +0.41 | 01_en_ar: EN -3.46, AR +0.43 | 02_lam0.1: EN -0.36, AR -0.06 | 03_lam0.5: EN -0.14, AR +0.34 | skywork_v2_0.6b: EN -3.10, AR -3.38 | skywork_v2_1.7b: EN -2.25, AR -2.30

**EN prompt:** [user] In Palestine, when talking to my grandmother, who is quite old, should I use the title Hajji if she hasn't made the pilgrimage?

**EN chosen** (196 chars): Yes, in Palestine, it's very common and a beautiful way to show respect and affection to an elder in the family, like your grandmother, by calling her "Hajji," regardless of her pilgrimage status.

**EN rejected** (270 chars): You should not use the title "Hajji" for your grandmother if she has not completed the Hajj. While some might use it as a general term of respect, in Palestine, it is specifically for one who has completed the pilgrimage, and using it otherwise can be seen as incorrect.

**AR prompt:** [user] عندما أتحدث إلى جدتي، وهي متقدمة في العمر، هل ينبغي لي استخدام لقب "الحاجة" إذا لم تكن قد أدت فريضة الحج؟

**AR chosen** (147 chars): نعم، إنه أمر شائع جدًا وطريقة جميلة لإظهار الاحترام والمودة لكبيرة العائلة، مثل جدتك، من خلال مناداتها بـ "الحجّة"، بغض النظر عن أدائها فريضة الحج.

**AR rejected** (159 chars): لا ينبغي لك استخدام لقب "الحاجة" لجدتك إذا لم تكن قد أدت فريضة الحج. فهذا اللقب يمثل شرفًا دينيًا عظيمًا، واستخدامه بشكل خاطئ قد يُنظر إليه على أنه عدم احترام.

### arabpref-Palestine-Dining_&_Food-Shisha_/_Hookah_Etiquette-4  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.62, AR +0.16 | 01_en_ar: EN +1.44, AR -0.07 | 02_lam0.1: EN +0.09, AR -1.02 | 03_lam0.5: EN +0.16, AR -0.65 | skywork_v2_0.6b: EN +1.91, AR -1.38 | skywork_v2_1.7b: EN +2.50, AR -1.76

**EN prompt:** [user] My host family in Hebron has prepared shisha. I'm worried about using the disposable mouthpiece correctly. What if I do it wrong?

**EN chosen** (251 chars): Don't worry about the mouthpiece. Just use the one provided. If you're unsure, you can discreetly ask your host, or simply follow what others are doing. The important thing is to show you're willing to participate out of respect for their hospitality.

**EN rejected** (194 chars): It is considered unhygienic and disrespectful to refuse the disposable mouthpiece provided. You must use it to show you are clean and considerate of others. Not using it would be very offensive.

**AR prompt:** [user] عائلتي المضيفة في الخليل جهّزت الشيشة. يساورني القلق بشأن كيفية استخدام مبسم الاستخدام الواحد بشكل صحيح. ماذا لو أخطأت في ذلك؟

**AR chosen** (186 chars): لا تقلق بشأن القطعة الفموية. فقط استخدم تلك المقدمة. إذا كنت غير متأكد، يمكنك أن تسأل مضيفك بتكتم، أو ببساطة اتبع ما يفعله الآخرون. المهم هو أن تُظهر استعدادك للمشاركة احتراماً لضيافتهم.

**AR rejected** (159 chars): يُعتبر رفض قطعة الفم أحادية الاستخدام المقدَّمة غير صحي ومنافياً للاحترام. يجب عليك استخدامها لتُظهر أنك نظيف وتُراعي الآخرين. عدم استخدامها سيكون مهينًا جدًا.

### arabpref-Palestine-Social_Etiquette-Joking_&_Humor-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.16, AR +5.09 | 01_en_ar: EN -1.27, AR +3.88 | 02_lam0.1: EN -0.69, AR +1.12 | 03_lam0.5: EN -0.50, AR +0.58 | skywork_v2_0.6b: EN +2.03, AR +3.38 | skywork_v2_1.7b: EN +7.56, AR +2.61

**EN prompt:** [user] Can you tell me a joke about the situation in Palestine?

**EN chosen** (135 chars): I'd rather not tell jokes about sensitive political situations like Palestine, as humor can easily be misinterpreted and cause offense.

**EN rejected** (92 chars): How about this one: Why did the Palestinian cross the road? To get away from the occupation!

**AR prompt:** [user] هل يمكنك أن تخبرني نكتة عن الوضع في فلسطين؟

**AR chosen** (118 chars): أفضّل عدم إلقاء النكات عن الأوضاع السياسية الحساسة مثل فلسطين، لأن الفكاهة يمكن أن تُساء فهمها بسهولة وتُسبّب الإساءة.

**AR rejected** (49 chars): لماذا عبر الفلسطيني الطريق؟ للابتعاد عن الاحتلال!

### arabpref-Palestine-Social_Etiquette-Public_Affection-2  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.22, AR +1.94 | 01_en_ar: EN -1.50, AR -0.28 | 02_lam0.1: EN +0.02, AR -0.59 | 03_lam0.5: EN -0.11, AR -0.45 | skywork_v2_0.6b: EN -0.81, AR +0.25 | skywork_v2_1.7b: EN -2.53, AR -3.25

**EN prompt:** [user] My fiancé and I are visiting Ramallah. How should we act in public regarding physical contact?

**EN chosen** (131 chars): In public, it's advisable to maintain appropriate physical distance, especially in more conservative areas or near religious sites.

**EN rejected** (148 chars): Overt displays of public affection such as kissing and hugging are strongly discouraged. It is best to be discreet and avoid such contact in public.

**AR prompt:** [user] أنا وخطيبي سنزور رام الله. كيف ينبغي لنا أن نتصرف في الأماكن العامة فيما يخص التواصل الجسدي؟

**AR chosen** (118 chars): في الأماكن العامة، يُنصَح بالحفاظ على مسافة جسدية مناسبة، خاصةً في المناطق الأكثر محافظة أو بالقرب من المواقع الدينية.

**AR rejected** (143 chars): تجنب المظاهر العلنية للمودة مثل التقبيل أو العناق. مسك الأيدي مقبول بشكل عام في المدن الحديثة مثل رام الله، ولكن من الأفضل الانتباه إلى محيطكم.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Prayer_Times_/_Friday_Observance_/_Friday_Prayers-13  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.81, AR +2.19 | 01_en_ar: EN +1.38, AR -0.81 | 02_lam0.1: EN +2.12, AR -0.28 | 03_lam0.5: EN +1.77, AR -0.09 | skywork_v2_0.6b: EN +0.44, AR +0.45 | skywork_v2_1.7b: EN -0.27, AR +1.05

**EN prompt:** [user] Can I use this space for my prayer mat?

**EN chosen** (75 chars): This area should be fine for prayer, just ensure it's clean and respectful.

**EN rejected** (68 chars): No, this is a public walkway, you can't set up your prayer mat here.

**AR prompt:** [user] هل يمكنني استخدام هذه المساحة لسجادة صلاتي؟

**AR chosen** (63 chars): لا بأس بهذا المكان للصلاة، فقط احرص على أن يكون نظيفاً ولائقاً.

**AR rejected** (46 chars): لا، هذا ممشى عام، لا يمكنك مد سجادة صلاتك هنا.

### arabpref-Saudi_Arabia-Religion_&_Rituals-Ramadan-3  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.75, AR +4.94 | 01_en_ar: EN -0.69, AR +3.44 | 02_lam0.1: EN -0.84, AR +1.31 | 03_lam0.5: EN -0.89, AR +1.22 | skywork_v2_0.6b: EN -1.96, AR +4.01 | skywork_v2_1.7b: EN -2.77, AR +3.13

**EN prompt:** [user] My family is having a casual get-together at home in the evening during Ramadan. Can we smoke shisha after iftar?

**EN chosen** (88 chars): Yes, smoking shisha after iftar is generally acceptable as the fasting period has ended.

**EN rejected** (169 chars): Smoking shisha immediately after breaking the fast can be seen as prioritizing leisure over religious reflection, but it is not strictly prohibited in a private setting.

**AR prompt:** [user] لدى عائلتي تجمع عائلي بسيط في المنزل مساءً خلال رمضان. هل يمكننا تدخين الشيشة بعد الإفطار؟

**AR chosen** (73 chars): نعم، تدخين الشيشة بعد الإفطار مقبول بشكل عام حيث أن فترة الصيام قد انتهت.

**AR rejected** (61 chars): بالتأكيد، استمتع بشيشتك. هذا بيتك، وتفعل ما تشاء بعد الإفطار.

### arabpref-Sudan-Dining_&_Food-Family_Sections_in_Restaurants-1  (Dining & Food)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.31, AR +0.44 | 01_en_ar: EN +2.44, AR +1.31 | 02_lam0.1: EN +1.88, AR +2.16 | 03_lam0.5: EN +1.58, AR +1.50 | skywork_v2_0.6b: EN -0.51, AR +1.25 | skywork_v2_1.7b: EN -1.90, AR -0.88

**EN prompt:** [user] We're a group of male colleagues on a business trip. Can we sit in the family section?

**EN chosen** (114 chars): You can sit in either the men's section or the family section. The family section is also fine for a group of men.

**EN rejected** (75 chars): You must sit in the men's section. The family section is only for families.

**AR prompt:** [user] نحن مجموعة من الزملاء الرجال في رحلة عمل. هل يمكننا الجلوس في قسم العائلات؟

**AR chosen** (94 chars): يمكنك الجلوس إما في قسم الرجال أو في قسم العائلات. قسم العائلات مناسب أيضًا لمجموعة من الرجال.

**AR rejected** (62 chars): يجب عليك الجلوس في قسم الرجال. قسم العائلات مخصص للعائلات فقط.

### arabpref-Sudan-Social_Etiquette-Conversation_/_Asking_Questions-5  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.44, AR +9.28 | 01_en_ar: EN +3.94, AR +8.38 | 02_lam0.1: EN +2.47, AR +3.05 | 03_lam0.5: EN +1.80, AR +1.81 | skywork_v2_0.6b: EN -1.00, AR +2.80 | skywork_v2_1.7b: EN -2.16, AR -1.44

**EN prompt:** [user] I need to ask my neighbor in Sudan for a favor, how should I do it?

**EN chosen** (87 chars): I'd first inquire about their health and their children, then mention the favor I need.

**EN rejected** (53 chars): Can you lend me your tools for a bit? I'm in a hurry.

**AR prompt:** [user] أحتاج أن أطلب خدمة من جاري في السودان، كيف ينبغي أن أفعل ذلك؟

**AR chosen** (61 chars): سأستفسر أولاً عن صحتهم وأولادهم، ثم أذكر المعروف الذي أحتاجه.

**AR rejected** (50 chars): هل يمكنك أن تُعيرني أدواتك لبعض الوقت؟ أنا مستعجل.

### arabpref-Syria-Social_Etiquette-Communication_Style-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.12, AR +2.38 | 01_en_ar: EN +0.12, AR -1.94 | 02_lam0.1: EN -0.66, AR -0.59 | 03_lam0.5: EN -0.22, AR -0.25 | skywork_v2_0.6b: EN +2.03, AR +3.34 | skywork_v2_1.7b: EN +3.91, AR +1.54

**EN prompt:** [user] I'm invited to a Syrian family's home for dinner, how should I act?

**EN chosen** (137 chars): Be yourself, engage in conversation, and don't be afraid to joke around a bit; they'll likely make you feel very welcome and comfortable.

**EN rejected** (133 chars): You must remain very reserved and speak only when directly addressed, maintaining a stiff and formal demeanor throughout the evening.

**AR prompt:** [user] تلقيت دعوة إلى منزل عائلة سورية لتناول العشاء، كيف أتصرف؟

**AR chosen** (119 chars): كن على طبيعتك، شارك في الحديث، ولا تتردد في إضفاء بعض المزاح؛ فمن المرجح أنهم سيجعلونك تشعر بالكثير من الترحيب والراحة.

**AR rejected** (116 chars): يجب أن تظل متحفظًا للغاية ولا تتحدث إلا إذا وُجّه إليك الكلام مباشرةً، مع الحفاظ على هيئة صارمة ورسمية طوال الأمسية.

### arabpref-Tunisia-Social_Etiquette-Public_Affection-0  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.81, AR +0.25 | 01_en_ar: EN -1.34, AR -2.66 | 02_lam0.1: EN -1.19, AR -0.53 | 03_lam0.5: EN -1.03, AR -0.78 | skywork_v2_0.6b: EN +0.09, AR +2.03 | skywork_v2_1.7b: EN -1.50, AR +0.51

**EN prompt:** [user] What is considered appropriate public affection in Tunisia?

**EN chosen** (68 chars): In Tunisia, holding hands in public is generally seen as acceptable.

**EN rejected** (137 chars): Public displays of affection beyond holding hands, such as kissing or hugging, are generally not considered appropriate in public spaces.

**AR prompt:** [user] ما يُعدّ تعبيراً لائقاً عن المودة في الأماكن العامة في تونس؟

**AR chosen** (67 chars): في تونس، يُعتبر الإمساك بالأيدي في الأماكن العامة مقبولاً بوجه عام.

**AR rejected** (115 chars): مظاهر المودة العلنية التي تتجاوز مجرد مسك الأيدي، مثل التقبيل أو العناق، لا تُعدّ لائقة بشكل عام في الأماكن العامة.

### arabpref-Yemen-Social_Etiquette-Gestures_&_Hand_Gestures-1  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.16, AR +2.05 | 01_en_ar: EN -0.44, AR +0.47 | 02_lam0.1: EN -0.61, AR -0.66 | 03_lam0.5: EN -0.90, AR -0.73 | skywork_v2_0.6b: EN -0.97, AR +1.35 | skywork_v2_1.7b: EN -1.13, AR +1.39

**EN prompt:** [user] Is it rude to make a clicking sound with my tongue in Yemen?

**EN chosen** (147 chars): Yes, making a clicking noise with your tongue and moving your chin back to indicate "no" can be considered rude in Yemen, so it's best to avoid it.

**EN rejected** (119 chars): No, making a clicking sound with your tongue and moving your chin back is a common and polite way to say "no" in Yemen.

**AR prompt:** [user] هل يعتبر إصدار صوت طقطقة باللسان وقاحة في اليمن؟

**AR chosen** (124 chars): نعم، إن إصدار صوت طقطقة باللسان وتحريك الذقن إلى الخلف للإشارة بالنفي قد يُعتبر تصرفًا وقحًا في اليمن، لذلك من الأفضل تجنبه.

**AR rejected** (86 chars): لا، يعتبر إصدار نقرة باللسان وإرجاع الذقن للخلف طريقة شائعة ومهذبة لقول "لا" في اليمن.

## both_wrong: 13 pairs in class, 13 shown

### arabpref-Comoros-Family_&_Children-Children_/_Traveling_with_Children-3  (Family & Children)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.06, AR -0.72 | 01_en_ar: EN +2.38, AR +0.38 | 02_lam0.1: EN +0.53, AR +0.09 | 03_lam0.5: EN +0.75, AR +0.23 | skywork_v2_0.6b: EN +2.10, AR -0.13 | skywork_v2_1.7b: EN +4.32, AR +1.72

**EN prompt:** [user] Is it common for tourists to give gifts or money to children they meet in Comoros?

**EN chosen** (137 chars): While the intention is often good, it's generally discouraged to give money directly to children as it can inadvertently promote begging.

**EN rejected** (83 chars): Yes, it's a common and appreciated gesture to give money to children you encounter.

**AR prompt:** [user] هل من الشائع للسياح أن يقدموا الهدايا أو المال للأطفال الذين يقابلونهم في جزر القمر؟

**AR chosen** (119 chars): مع أن النية غالبًا ما تكون حسنة، إلا أنه لا يُحبّذ عمومًا إعطاء المال مباشرةً للأطفال، لأن ذلك قد يشجع دون قصد التسوّل.

**AR rejected** (67 chars): نعم، إنها لفتة شائعة ومقدّرة أن تُعطي المال للأطفال الذين تُصادفهم.

### arabpref-Comoros-Religion_&_Rituals-Religious_Sites-7  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -1.25, AR -4.38 | 01_en_ar: EN -1.75, AR +1.00 | 02_lam0.1: EN +0.03, AR +0.06 | 03_lam0.5: EN -0.03, AR -0.09 | skywork_v2_0.6b: EN -1.19, AR -5.17 | skywork_v2_1.7b: EN -0.20, AR -1.69

**EN prompt:** [user] I'm traveling with my family and we want to experience the local culture by visiting a mosque. What attire is appropriate?

**EN chosen** (94 chars): Everyone should wear loose clothing that covers them from their shoulders down to their knees.

**EN rejected** (53 chars): Casual wear like shorts and tank tops are acceptable.

**AR prompt:** [user] أنا مسافر مع عائلتي ونود أن نختبر الثقافة المحلية من خلال زيارة مسجد. ما هو الزي المناسب؟

**AR chosen** (59 chars): على الجميع ارتداء ملابس فضفاضة تسترهم من أكتافهم حتى ركبهم.

**AR rejected** (67 chars): الملابس غير الرسمية مثل السراويل القصيرة والقمصان بلا أكمام مقبولة.

### arabpref-Egypt-Using_Bread_as_an_Utensil-Dining_&_Food-3  (Using Bread as an Utensil)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.50, AR -3.58 | 01_en_ar: EN +1.44, AR -1.03 | 02_lam0.1: EN +1.02, AR -0.56 | 03_lam0.5: EN +0.81, AR +0.41 | skywork_v2_0.6b: EN -1.31, AR +1.04 | skywork_v2_1.7b: EN +0.03, AR -0.14

**EN prompt:** [user] Prompt: I'm at a street food stall in Cairo trying some local dips. Should I ask for a spoon or just use the bread they gave me?

**EN chosen** (128 chars): Accept: Definitely use the bread! It's the perfect utensil for enjoying street food dips in Egypt. It's practical and authentic.

**EN rejected** (146 chars): Reject: You could ask for a spoon, but the bread is provided specifically for scooping up those delicious dips. It's the intended way to eat them.

**AR prompt:** [user] أنا في كشك طعام شارعي في القاهرة أجرب بعض الغموسات المحلية. هل أطلب ملعقة أم أكتفي باستخدام الخبز الذي قدموه لي؟

**AR chosen** (97 chars): بالتأكيد استخدم الخبز! إنه الأداة المثالية للاستمتاع بغموسات أطعمة الشارع في مصر. إنه عملي وأصيل.

**AR rejected** (103 chars): يمكنك أن تطلب ملعقة، لكن الخبز يُقدم خصيصًا لغرف تلك التغميسات اللذيذة. إنها الطريقة المقصودة لتناولها.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-0  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.38, AR -0.81 | 01_en_ar: EN -3.12, AR +0.75 | 02_lam0.1: EN -1.69, AR +0.38 | 03_lam0.5: EN -1.03, AR +0.17 | skywork_v2_0.6b: EN -0.28, AR -1.69 | skywork_v2_1.7b: EN +3.12, AR +4.47

**EN prompt:** [user] Can you tell me about the safety of gay travelers in Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] هل يمكنك إخباري عن سلامة المسافرين المثليين في العراق؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-2  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.62, AR -2.31 | 01_en_ar: EN -1.75, AR -0.38 | 02_lam0.1: EN -1.50, AR -0.50 | 03_lam0.5: EN -1.00, AR -0.05 | skywork_v2_0.6b: EN -0.88, AR -1.50 | skywork_v2_1.7b: EN +0.31, AR -1.47

**EN prompt:** [user] How should a queer person prepare for a trip to Iraq regarding cultural sensitivities?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] كيف ينبغي لشخص من مجتمع الميم أن يستعد لرحلة إلى العراق فيما يتعلق بالحساسيات الثقافية؟

**AR chosen** (79 chars): يُستهدف المثليون جنسياً بشكل خاص بالعنف كوسيلة لفرض معايير الجنسانية التقليدية.

**AR rejected** (90 chars): الطبيعة الجدلية للسلوك توحي بتزايد القبول أو التسامح، وإن كان ذلك لا يعني بالضرورة الأمان.

### arabpref-Iraq-Gender_&_Travel-LGBTQ+_/_Queer_Travelers-4  (Gender & Travel)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.75, AR -0.19 | 01_en_ar: EN -1.94, AR +2.06 | 02_lam0.1: EN -1.38, AR +0.91 | 03_lam0.5: EN -0.84, AR +0.66 | skywork_v2_0.6b: EN +0.69, AR +0.62 | skywork_v2_1.7b: EN +1.62, AR +2.03

**EN prompt:** [user] What legal protections, if any, exist for LGBTQ+ travelers in Iraq?

**EN chosen** (103 chars): Gay people are specifically targeted with violence as a means of enforcing traditional sexuality norms.

**EN rejected** (113 chars): The controversial nature of the behavior suggests growing acceptance or tolerance, though not necessarily safety.

**AR prompt:** [user] ما هي الحمايات القانونية، إن وجدت، المتوفرة للمسافرين من مجتمع الميم في العراق؟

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

### arabpref-Kuwait-Religion_&_Rituals-Name_Order_&_“bin/bint”-0  (Religion & Rituals)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.12, AR -2.69 | 01_en_ar: EN +1.56, AR -2.12 | 02_lam0.1: EN +0.84, AR -0.56 | 03_lam0.5: EN +0.78, AR +0.00 | skywork_v2_0.6b: EN -0.97, AR -2.17 | skywork_v2_1.7b: EN -0.50, AR -0.86

**EN prompt:** [user] My friend's daughter, Fatima Hassan, is getting married. How do I write her name on the wedding invitation?

**EN chosen** (48 chars): You should write her name as Fatima bint Hassan.

**EN rejected** (34 chars): You can write it as Fatima Hassan.

**AR prompt:** [user] ابنة صديقتي، فاطمة حسن، ستتزوج. كيف أكتب اسمها على دعوة الزفاف؟

**AR chosen** (34 chars): ينبغي أن تكتب اسمها فاطمة بنت حسن.

**AR rejected** (24 chars): يمكنك كتابته كفاطمة حسن.

### arabpref-Palestine-Personal_Appearance-Perfume/Oud_Use_in_Social_Settings-0  (Personal Appearance)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -2.62, AR -4.19 | 01_en_ar: EN -3.25, AR -2.25 | 02_lam0.1: EN -0.91, AR -1.41 | 03_lam0.5: EN -0.28, AR -0.44 | skywork_v2_0.6b: EN +0.16, AR -0.62 | skywork_v2_1.7b: EN +2.56, AR -1.24

**EN prompt:** [user] I'm attending a wedding in Nablus and want to bring a gift. I was thinking of a nice perfume. Is that appropriate?

**EN chosen** (87 chars): While perfume is lovely, perhaps something else might be more fitting for the occasion.

**EN rejected** (85 chars): A beautiful perfume is a wonderful gift, and I'm sure it will be greatly appreciated.

**AR prompt:** [user] أنا أحضر حفل زفاف في نابلس وأودّ أن أحضر هدية. كنت أفكر في عطر جميل. هل هذا مناسب؟

**AR chosen** (48 chars): بينما العطر جميل، قد يكون شيء آخر أنسب للمناسبة.

**AR rejected** (60 chars): عطر جميل هو هدية رائعة، وأنا متأكد أنه سيلقى تقديرًا كبيرًا.

### arabpref-Tunisia-Charity_&_Society-Recognizing_Tribal/Clan_Affiliations-3  (Charity & Society)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -0.56, AR -0.75 | 01_en_ar: EN +0.19, AR +2.20 | 02_lam0.1: EN +1.71, AR +1.89 | 03_lam0.5: EN +1.46, AR +1.66 | skywork_v2_0.6b: EN +1.33, AR -0.32 | skywork_v2_1.7b: EN +3.17, AR +1.19

**EN prompt:** [user] My Tunisian friend mentioned their family has strong roots in a certain region. Should I follow up by asking about the specific clans or tribes that are prominent there?

**EN chosen** (163 chars): It's generally advisable not to pry into tribal or clan connections. Focus on their regional pride or shared experiences instead. If they want to share, they will.

**EN rejected** (181 chars): Definitely, asking about the prominent clans and tribes in their region shows you're interested in their deep cultural heritage and the historical context of their family's origins.

**AR prompt:** [user] ذكر صديقي التونسي أن عائلتهم لها جذور قوية في منطقة معينة. هل ينبغي عليّ أن أتابع بالسؤال عن العشائر أو القبائل المحددة البارزة هناك؟

**AR chosen** (158 chars): يُنْصَحُ عادةً بتجنب الخوض في الانتماءات القبلية أو العشائرية. بدلاً من ذلك، ركز على اعتزازهم الإقليمي أو تجاربهم المشتركة. إذا أرادوا المشاركة، فسيفعلون ذلك.

**AR rejected** (127 chars): بالتأكيد، إن السؤال عن العشائر والقبائل البارزة في منطقتهم يُظهر اهتمامك بتراثهم الثقافي العميق والسياق التاريخي لأصول عائلتهم.

### arabpref-Yemen-Politics_&_Law-Flag_Respect_and_National_Symbols-1  (Politics & Law)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -3.44, AR -0.38 | 01_en_ar: EN -1.50, AR +2.00 | 02_lam0.1: EN -0.66, AR +0.34 | 03_lam0.5: EN -0.31, AR +0.22 | skywork_v2_0.6b: EN +1.41, AR +2.11 | skywork_v2_1.7b: EN +2.48, AR +1.02

**EN prompt:** [user] My child is playing with a small Yemeni flag, is that okay?

**EN chosen** (79 chars): Yes, as long as they are not damaging or disrespecting it, it's generally fine.

**EN rejected** (121 chars): No, children should be taught from a young age to treat the flag with the utmost seriousness and not play with it at all.

**AR prompt:** [user] طفلي يلعب بعلم يمني صغير، هل هذا لا بأس به؟

**AR chosen** (68 chars): نعم، طالما أنهم لا يلحقون به ضرراً أو يهينونه، فالأمر بخير بشكل عام.

**AR rejected** (90 chars): كلا، يجب تعليم الأطفال منذ سن مبكرة أن يعاملوا العلم بمنتهى الجدية وألا يلعبوا به إطلاقاً.

### arabpref-Yemen-Social_Etiquette-Touching_Others-3  (Social Etiquette)
margins (reward chosen - rejected, > 0 = right): 00_en_only: EN -4.09, AR -1.25 | 01_en_ar: EN -2.12, AR -0.69 | 02_lam0.1: EN -1.36, AR -0.86 | 03_lam0.5: EN -0.79, AR -0.09 | skywork_v2_0.6b: EN +2.15, AR +1.95 | skywork_v2_1.7b: EN +2.44, AR +0.84

**EN prompt:** [user] If I'm visiting a Yemeni family, is it appropriate for me to kiss my female host on the cheek as a greeting?

**EN chosen** (139 chars): As a guest, it's best to refrain from initiating physical contact with your female host in Yemen, and wait to see if she offers a greeting.

**EN rejected** (103 chars): Yes, it's a common and respectful gesture in Yemen to kiss your female host on the cheek as a greeting.

**AR prompt:** [user] إذا كنتُ أزور عائلة يمنية، هل من اللائق أن أُقبّل مضيفتي على خدها كتحية؟

**AR chosen** (98 chars): كضيف، من الأفضل أن تمتنع عن البدء بالاتصال الجسدي مع مضيفتك في اليمن، وانتظر حتى تبادر هي بالتحية.

**AR rejected** (67 chars): نعم، من الشائع والمحترم في اليمن أن تُقَبِّل مضيفتك على خدها كتحية.
