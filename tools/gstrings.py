"""Strings for the BRD-gap screens (screens_g.py). Loaded early because Home, Queue and the visit screens link to them."""
from lib import *

def LL(d):
    for k, (ar, en) in d.items(): L(k, ar, en)

LL({
 'g.guide': ('أعراضي', 'My symptoms'),
 't.symptoms': ('إيه اللي مضايقك · QZero', 'What is bothering you · QZero'), 't.symresult': ('التخصص المقترح · QZero', 'Suggested specialty · QZero'), 't.redflag': ('تنبيه طوارئ · QZero', 'Emergency notice · QZero'),
 't.waitjoin': ('قائمة الانتظار · QZero', 'Waitlist · QZero'), 't.waitoffer': ('ميعاد اتفتح · QZero', 'A slot opened · QZero'), 't.late': ('أنا متأخر · QZero', 'I am running late · QZero'),
 't.resched': ('تغيير الميعاد · QZero', 'Reschedule · QZero'), 't.scanqr': ('تسجيل الوصول · QZero', 'Check in · QZero'), 't.rate': ('قيّم زيارتك · QZero', 'Rate your visit · QZero'),
 't.rxview': ('الروشتة · QZero', 'Prescription · QZero'), 't.medrem': ('تذكير الأدوية · QZero', 'Medicine reminders · QZero'),
 't.chats': ('الرسايل · QZero', 'Messages · QZero'), 't.thread': ('محادثة العيادة · QZero', 'Clinic chat · QZero'), 't.complaint': ('شكوى أو اقتراح · QZero', 'Complaint or suggestion · QZero'), 't.complaintdone': ('اتبعتت · QZero', 'Sent · QZero'),
 't.points': ('نقاطي · QZero', 'My points · QZero'), 't.redeem': ('استبدال النقاط · QZero', 'Redeem points · QZero'), 't.appearance': ('الثيم والمظهر · QZero', 'Theme and appearance · QZero'),
 'common.notifs': ('الإشعارات', 'Notifications'),
 # symptoms FR-18
 'sy.h': ('إيه اللي مضايقك؟', 'What is bothering you?'), 'sy.sub': ('اكتب بكلامك أو سجّل صوتك. هنقترح عليك التخصص المناسب.', 'Write it your way or record your voice. We will suggest the right specialty.'),
 'sy.ph': ('مثلاً: وجع في المعدة من 3 أيام وبيزيد بعد الأكل', 'For example: stomach pain for 3 days, worse after meals'), 'sy.mic': ('سجّل صوتك', 'Record your voice'),
 'sy.warn': ('ده اقتراح تخصص بس، مش تشخيص ولا علاج.', 'This is a specialty suggestion only, not a diagnosis or treatment.'), 'sy.go': ('اقترح لي التخصص', 'Suggest a specialty'),
 'sy.emerg': ('لو الأعراض خطيرة', 'If it is serious'), 'sy.res': ('التخصص المناسب غالباً', 'The most likely fit'), 'sy.resV': ('باطنة', 'Internal medicine'),
 'sy.why': ('بناءً على: وجع في المعدة بيزيد بعد الأكل.', 'Based on: stomach pain that gets worse after meals.'), 'sy.docs': ('دكاترة متاحين', 'Available doctors'),
 'sy.again': ('ابدأ من جديد', 'Start over'), 'sy.conf': ('لو مش متأكد، اسأل العيادة قبل الحجز.', 'If you are not sure, ask the clinic before booking.'),
 'rf.h': ('الأعراض دي ممكن تكون طارئة', 'These symptoms may be an emergency'), 'rf.p': ('ما تستناش حجز. اتصل بالإسعاف دلوقتي أو روح أقرب طوارئ.', 'Do not wait for a booking. Call an ambulance now or go to the nearest emergency room.'),
 'rf.call': ('اتصل بالإسعاف 123', 'Call the ambulance 123'), 'rf.sign': ('ألم في الصدر، صعوبة في التنفس، علامات جلطة (ضعف مفاجئ أو كلام مش واضح).', 'Chest pain, trouble breathing, stroke signs (sudden weakness or slurred speech).'), 'rf.back': ('رجوع', 'Back'),
 # waitlist FR-12
 'wl.h': ('الميعاد مش متاح؟ انضم لقايمة الانتظار', 'No slot? Join the waitlist'), 'wl.p': ('أول ما ميعاد يتفتح هنبعتلك عرض صالح 15 دقيقة.', 'When a slot opens we send you an offer valid for 15 minutes.'),
 'wl.any': ('أي وقت', 'Any time'), 'wl.day': ('يوم معين', 'A preferred day'), 'wl.join': ('انضم للقايمة', 'Join the waitlist'), 'wl.note': ('ممكن تكون في قايمة انتظار واحدة بس لكل دكتور.', 'You can be on one waitlist per doctor.'),
 'wo.h': ('ميعاد اتفتح عند د. منى سعيد', 'A slot opened with Dr. Mona Saeed'), 'wo.when': ('بكره 6:20 م · عيادة الواحة', 'Tomorrow 6:20 PM · Al Waha Clinic'), 'wo.left': ('العرض بينتهي بعد', 'The offer ends in'),
 'wo.take': ('احجز الميعاد', 'Take the slot'), 'wo.skip': ('مش محتاجه', 'No thanks'), 'wo.note': ('لو ما رديتش هيروح للشخص اللي بعدك.', 'If you do not answer, it goes to the next person.'),
 # late EX-01
 'lt.h': ('متأخر قد إيه؟', 'How late will you be?'), 'lt.p': ('مكانك محفوظ لحد فترة السماح، وبعدها بتتأخر ورا المريض اللي بعدك.', 'Your place is kept until the grace period, then you move behind the next patient.'),
 'lt.m1': ('5 دقايق', '5 minutes'), 'lt.m2': ('10 دقايق', '10 minutes'), 'lt.m3': ('15 دقيقة', '15 minutes'), 'lt.send': ('ابلّغ العيادة', 'Tell the clinic'),
 # reschedule FR-01.8
 'rs.h': ('غيّر الميعاد', 'Reschedule'), 'rs.p': ('تقدر تغيّر لحد ساعتين قبل الميعاد من غير رسوم.', 'You can change it up to 2 hours before, at no cost.'), 'rs.cur': ('ميعادك الحالي', 'Your current visit'),
 'rs.t1': ('بكره 6:20 م', 'Tomorrow 6:20 PM'), 'rs.t2': ('بكره 7:00 م', 'Tomorrow 7:00 PM'), 'rs.t3': ('الجمعة 6:00 م', 'Friday 6:00 PM'), 'rs.go': ('أكّد الميعاد الجديد', 'Confirm the new time'),
 # check in FR-25
 'ck.h': ('سجّل وصولك', 'Check in'), 'ck.p': ('وجّه الكاميرا لكود الاستقبال، والدكتورة هتعرف إنك وصلت.', 'Point the camera at the reception code and the doctor will know you arrived.'),
 'ck.manual': ('أدخل الكود يدوي', 'Enter the code manually'), 'ck.go': ('سجّل وصولي', 'Mark me as arrived'), 'ck.note': ('الكود معلّق عند الاستقبال.', 'The code is posted at reception.'),
 # rate FR-16
 'rt.h': ('قيّم زيارتك', 'Rate your visit'), 'rt.sub': ('د. سارة علي · 14 أغسطس', 'Dr. Sara Ali · Aug 14'), 'rt.ver': ('زيارة موثّقة', 'Verified visit'),
 'rt.s1': ('ضعيف', 'Poor'), 'rt.s2': ('مقبول', 'Fair'), 'rt.s3': ('كويس', 'Good'), 'rt.s4': ('كويس جداً', 'Very good'), 'rt.s5': ('ممتاز', 'Excellent'),
 'rt.ph': ('احكي تجربتك (اختياري)', 'Tell us about it (optional)'), 'rt.send': ('ابعت التقييم', 'Send the rating'), 'rt.note': ('التقييم باسمك الأول، والعيادة تقدر ترد عليه بس مش تحذفه.', 'Your first name shows. The clinic can reply but not delete it.'), 'rt.stars': ('التقييم', 'Rating'),
 # digital Rx FR-22 / FR-14
 'rx.h': ('الروشتة', 'Prescription'), 'rx.by': ('د. سارة علي · 14 أغسطس 2026', 'Dr. Sara Ali · Aug 14, 2026'), 'rx.next': ('المتابعة: 21 أغسطس · اتحجزت تلقائي', 'Follow-up: Aug 21 · booked automatically'),
 'rx.stamp': ('اطبعها واختمها من العيادة قبل ما تروح الصيدلية.', 'Print it and have the clinic stamp it before the pharmacy.'), 'rx.rem': ('تذكير الأدوية', 'Medicine reminders'), 'rx.share': ('شارك PDF', 'Share as PDF'),
 'mr.h': ('تذكير الأدوية', 'Medicine reminders'), 'mr.p': ('اتجهّزت من الروشتة. بتقف لوحدها لما الكورس يخلص.', 'Created from the prescription. They stop by themselves at the end of the course.'),
 'mr.1': ('أموكسيسيلين 500 ملجم', 'Amoxicillin 500 mg'), 'mr.1s': ('8:00 ص · 4:00 م · 12:00 ص', '8:00 AM · 4:00 PM · 12:00 AM'), 'mr.2': ('باراسيتامول 500 ملجم', 'Paracetamol 500 mg'), 'mr.2s': ('عند اللزوم', 'When needed'),
 'mr.end': ('ينتهي الكورس: 21 أغسطس', 'Course ends: Aug 21'),
 # chat FR-07
 'cth.h': ('الرسايل', 'Messages'), 'ch.avg': ('متوسط رد العيادة: 6 دقايق', 'Clinic average reply: 6 minutes'), 'ch.c1': ('عيادة النور', 'Al Nour Clinic'), 'ch.c1s': ('الميعاد اتأكد. استنّاك 6:00 م.', 'Your visit is confirmed. See you at 6:00 PM.'),
 'ch.c2': ('معمل الشفاء', 'Al Shifa Lab'), 'ch.c2s': ('النتيجة جاهزة.', 'Your result is ready.'), 'ch.t1': ('5:40 م', '5:40 PM'), 'ch.t2': ('أمس', 'Yesterday'),
 'ch.feedback': ('شكوى أو اقتراح', 'Complaint or suggestion'), 'ch.feedbackS': ('بنتابعه معاك', 'We follow it with you'), 'ch.unread': ('رسالة جديدة', 'New message'),
 'th.a': ('هل أقدر أغيّر الميعاد لبكره؟', 'Can I move my visit to tomorrow?'), 'th.b': ('أكيد. اقترحنا عليك ميعاد بكره 6:20 م.', 'Sure. We suggest tomorrow 6:20 PM.'), 'th.b2': ('الاستقبال · 5:40 م', 'Reception · 5:40 PM'),
 'th.sugg': ('موعد مقترح', 'Suggested time'), 'th.suggV': ('بكره 6:20 م', 'Tomorrow 6:20 PM'), 'th.accept': ('اقبل الميعاد', 'Accept this time'), 'th.ph': ('اكتب رسالتك', 'Write your message'), 'th.send': ('إرسال', 'Send'),
 'th.attach': ('إرفاق', 'Attach'),
 # complaint FR-06.1
 'cp.h': ('شكوى أو اقتراح', 'Complaint or suggestion'), 'cp.type': ('النوع', 'Type'), 'cp.t1': ('شكوى', 'Complaint'), 'cp.t2': ('اقتراح', 'Suggestion'), 'cp.clinic': ('العيادة', 'Clinic'),
 'cp.visit': ('مرتبطة بزيارة 14 أغسطس (اختياري)', 'Linked to the Aug 14 visit (optional)'), 'cp.ph': ('اكتب التفاصيل', 'Write the details'), 'cp.send': ('ابعت', 'Send'),
 'cx.h': ('وصلت للعيادة', 'The clinic received it'), 'cx.p': ('رقم المتابعة', 'Reference number'), 'cx.s1': ('مفتوحة', 'Open'), 'cx.s2': ('قيد المراجعة', 'In review'), 'cx.s3': ('اتقفلت', 'Closed'), 'cx.note': ('هنبلّغك لما حالتها تتغيّر.', 'We will tell you when its status changes.'), 'cx.home': ('تمام', 'Done'),
 # points FR-09
 'pt.h': ('نقاطي', 'My points'), 'pt.clinic': ('عيادة النور', 'Al Nour Clinic'), 'pt.bal': ('رصيدك', 'Your balance'), 'pt.next': ('باقي 15 نقطة على خصم 10% على الكشف', '15 points to 10% off a visit'),
 'pt.earn': ('ازاي تكسب نقاط', 'How to earn points'), 'pt.e1': ('زيارة', 'A visit'), 'pt.e2': ('متابعة في ميعادها', 'On-time follow-up'), 'pt.e3': ('تقييم', 'A review'), 'pt.e4': ('ترشيح صديق', 'Referring a friend'),
 'pt.led': ('آخر الحركات', 'Recent activity'), 'pt.l1': ('زيارة 14 أغسطس', 'Visit Aug 14'), 'pt.l2': ('تقييم الزيارة', 'Visit review'), 'pt.l3': ('متابعة في ميعادها', 'On-time follow-up'),
 'pt.go': ('استبدل نقاطي', 'Redeem my points'), 'pt.perClinic': ('النقاط خاصة بكل عيادة ومش بتتحوّل.', 'Points belong to each clinic and cannot be transferred.'),
 'rdm.h': ('استبدل نقاطك', 'Redeem your points'), 'rd.1': ('خصم 10% على الكشف', '10% off a visit'), 'rd.2': ('متابعة مجانية', 'A free follow-up'), 'rd.pts': ('نقطة', 'pts'),
 'rd.code': ('كود الاستبدال', 'Redemption code'), 'rd.show': ('وري الكود للاستقبال وهم هيطبّقوا الخصم.', 'Show the code to reception and they apply the discount.'), 'rd.use': ('استخدم المكافأة', 'Use this reward'),
 # appearance
 'lk.h': ('الثيم والمظهر', 'Theme and appearance'), 'ap.sub': ('اختار لون التطبيق من القايمة أو بالضغط على اللون.', 'Pick the app colour from the list or by tapping a colour.'),
 'ap.pal': ('لون الثيم', 'Colour theme'), 'ap.style': ('الستايل', 'Style'), 'ap.glass': ('زجاجي', 'Glass'), 'ap.flat': ('ألوان مسطّحة', 'Flat colours'),
 'ap.styleS': ('الزجاجي شفاف بـblur. المسطّح ألوان صريحة من غير شفافية.', 'Glass is translucent with blur. Flat is solid colours with no transparency.'),
 'ap.mode': ('الوضع', 'Mode'), 'ap.auto': ('تلقائي', 'Auto'), 'ap.light': ('فاتح', 'Light'), 'ap.dark': ('داكن', 'Dark'), 'ap.prev': ('معاينة', 'Preview'), 'ap.prevBtn': ('زرار أساسي', 'Primary button'),
 'ap.prevS': ('بيغيّر الأزرار والتبويب النشط والكارت الرئيسي والخلفية.', 'It changes the buttons, the active tab, the hero card and the background.'), 'ap.note': ('الاختيار بيتحفظ على الجهاز ده.', 'The choice is saved on this device.'),
 'st.look': ('الثيم والمظهر', 'Theme and appearance'), 'st.lookS': ('ألوان وزجاجي أو مسطّح', 'Colours, glass or flat'),
 'hm.sym': ('ابحث بالأعراض', 'Search by symptoms'), 'hm.chat': ('رسايلي', 'My messages'), 'hm.pts': ('نقاطي', 'My points'),
 'od.rx': ('روشتة جديدة', 'New prescription'), 'od.rxS': ('د. سارة علي · مع تذكير الأدوية', 'Dr. Sara Ali · with medicine reminders'),
})

