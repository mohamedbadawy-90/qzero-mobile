# خريطة الشاشات (80 شاشة)

مولّدة تلقائياً من الصفحات (`python3 tools/docs.py`). العمود الأخير: الشاشات اللي تفتح من هذه الشاشة.


## البداية والتسجيل

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 1 | QZero | `screens/start/welcome.html` | QZero | `phone` |
| 2 | تسجيل الدخول | `screens/start/phone.html` | Sign in | `welcome`، `otp` |
| 3 | كود التحقق | `screens/start/otp.html` | Verification code | `phone`، `nid` |
| 4 | الرقم القومي | `screens/start/nid.html` | National ID | `otp`، `pname` |
| 5 | اسمك | `screens/start/name.html` | Your name | `nid`، `blood` |
| 6 | فصيلة الدم | `screens/start/blood.html` | Blood type | `pname`، `allergies` |
| 7 | الحساسية | `screens/start/allergies.html` | Allergies | `blood`، `chronic`، `addallergy` |
| 8 | أمراض مزمنة | `screens/start/chronic.html` | Chronic conditions | `allergies`، `perms` |
| 9 | الإشعارات والأمان | `screens/start/perms.html` | Notifications and security | `chronic`، `ready` |
| 10 | ملفك جاهز | `screens/start/ready.html` | Your profile is ready | `home` |

## الرئيسية

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 11 | الرئيسية | `screens/home/home.html` | Home | `notifs`، `finddoc`، `queue`، `inbox`، `rxview`، `chats`، `specialty`، `symptoms`، `scanqr`، `points`، `family`، `me`، `mydocs`، `docprofile`، `whyad`، `log`، `appts` |
| 12 | الإشعارات | `screens/home/notifications.html` | Notifications | `home`، `request`، `queue`، `apptdetail`، `rxview`، `waitoffer`، `appts`، `me`، `inbox` |

## الحجز والمواعيد

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 13 | مواعيدي | `screens/appts/list.html` | My visits | `queue`، `apptdetail`، `summary`، `specialty`، `home`، `me`، `inbox` |
| 14 | اختار التخصص | `screens/appts/specialty.html` | Choose a specialty | `appts`، `doctor` |
| 15 | اختار الدكتور | `screens/appts/doctor.html` | Choose a doctor | `specialty`، `finddoc`، `day` |
| 16 | اختار اليوم | `screens/appts/day.html` | Choose a day | `doctor`، `time` |
| 17 | اختار الوقت | `screens/appts/time.html` | Choose a time | `day`، `who` |
| 18 | الزيارة لمين؟ | `screens/appts/who.html` | Who is the visit for? | `time`، `addchild`، `review` |
| 19 | راجع حجزك | `screens/appts/review.html` | Review your booking | `who`، `booked` |
| 20 | تم الحجز | `screens/appts/booked.html` | Booked | `apptdetail`، `home` |
| 21 | دورك المباشر | `screens/appts/queue.html` | Your live turn | `home`، `scanqr`، `late`، `cancelbk` |
| 22 | تفاصيل الموعد | `screens/appts/detail.html` | Visit details | `appts`، `sharing`، `resched`، `queue`، `cancelbk` |
| 23 | إلغاء الحجز | `screens/appts/cancel.html` | Cancel booking | `apptdetail`، `appts` |
| 24 | ملخص الزيارة | `screens/appts/summary.html` | Visit summary | `appts`، `rxview`، `rate`، `me` |
| 25 | قائمة الانتظار | `screens/appts/waitlist.html` | Waitlist | `doctor`، `home` |
| 26 | ميعاد اتفتح | `screens/appts/waitlist-offer.html` | A slot opened | `notifs`، `booked`، `home` |
| 27 | أنا متأخر | `screens/appts/late.html` | I am running late | `queue` |
| 28 | تغيير الميعاد | `screens/appts/reschedule.html` | Reschedule | `apptdetail`، `booked` |
| 29 | تسجيل الوصول | `screens/appts/check-in.html` | Check in | `queue`، `code` |
| 30 | قيّم زيارتك | `screens/appts/rate.html` | Rate your visit | `summary`، `points` |
| 31 | الروشتة | `screens/appts/prescription.html` | Prescription | `summary`، `medrem` |
| 32 | تذكير الأدوية | `screens/appts/medicine-reminders.html` | Medicine reminders | `rxview` |

## الدكاترة والعيادات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 33 | الدكاترة | `screens/doctors/find.html` | Doctors | `home`، `whyad`، `docprofile`، `appts`، `me`، `inbox` |
| 34 | دكاتري | `screens/doctors/mine.html` | My doctors | `home`، `docprofile`، `day`، `finddoc`، `appts`، `me`، `inbox` |
| 35 | ملف الدكتور | `screens/doctors/profile.html` | Doctor profile | `finddoc`، `review`، `clinicprofile`، `day` |
| 36 | ملف العيادة | `screens/doctors/clinic.html` | Clinic profile | `docprofile`، `specialty` |
| 37 | ليه مُروَّج؟ | `screens/doctors/why-promoted.html` | Why sponsored? | `finddoc`، `privacy` |

## أعراضي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 38 | إيه اللي مضايقك | `screens/guide/symptoms.html` | What is bothering you | `home`، `redflag`، `symresult` |
| 39 | التخصص المقترح | `screens/guide/result.html` | Suggested specialty | `symptoms`، `docprofile` |
| 40 | تنبيه طوارئ | `screens/guide/emergency.html` | Emergency notice | `symptoms` |

## ملفي الطبي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 41 | ملفي الطبي | `screens/profile/me.html` | My health profile | `settings`، `child`، `addchild`، `addallergy`، `editbasics`، `history`، `docs`، `sharing`، `log`، `home`، `appts`، `inbox` |
| 42 | إضافة حساسية | `screens/profile/add-allergy.html` | Add an allergy | `me` |
| 43 | تعديل الأساسيات | `screens/profile/edit-basics.html` | Edit essentials | `me` |
| 44 | التاريخ الطبي | `screens/profile/history.html` | Medical history | `me`، `visit` |
| 45 | تفاصيل الزيارة | `screens/profile/visit.html` | Visit details | `history`، `summary` |
| 46 | المستندات | `screens/profile/documents.html` | Documents | `me` |
| 47 | مين يشوف ملفي | `screens/profile/sharing.html` | Who can see my profile | `me`، `revoke` |
| 48 | سجل الوصول | `screens/profile/access-log.html` | Access log | `me` |

## طلبات الوصول

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 49 | طلبات الوصول | `screens/requests/inbox.html` | Access requests | `request`، `home`، `appts`، `me` |
| 50 | طلب وصول | `screens/requests/request.html` | Access request | `inbox`، `approved` |
| 51 | تمت الموافقة | `screens/requests/approved.html` | Approved | `sharing`، `inbox` |
| 52 | إيقاف الوصول | `screens/requests/revoke.html` | Stop access | `sharing` |
| 53 | كودي للاستقبال | `screens/requests/code.html` | My reception code | `home` |

## العيلة

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 54 | عيلتي | `screens/family/list.html` | My family | `me`، `child`، `handoff`، `addchild` |
| 55 | إضافة طفل | `screens/family/add-child.html` | Add a child | `family`، `addid` |
| 56 | رقم الطفل | `screens/family/add-id.html` | Child ID | `addchild`، `added` |
| 57 | اتضاف الطفل | `screens/family/added.html` | Child added | `child`، `family` |
| 58 | ملف يوسف | `screens/family/child.html` | Youssef's profile | `family`، `settings`، `history`، `sharing`، `me`، `home`، `appts`، `inbox` |
| 59 | عند 18 سنة | `screens/family/handoff.html` | At 18 | `family` |

## الرسايل والملاحظات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 60 | الرسايل | `screens/chat/list.html` | Messages | `home`، `thread`، `complaint` |
| 61 | محادثة العيادة | `screens/chat/thread.html` | Clinic chat | `chats` |
| 62 | شكوى أو اقتراح | `screens/chat/complaint.html` | Complaint or suggestion | `chats`، `complaintdone` |
| 63 | اتبعتت | `screens/chat/complaint-sent.html` | Sent | `chats` |

## نقاطي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 64 | نقاطي | `screens/points/home.html` | My points | `home`، `redeem` |
| 65 | استبدال النقاط | `screens/points/redeem.html` | Redeem points | `points` |

## الإعدادات والخصوصية

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 66 | الإعدادات | `screens/settings/home.html` | Settings | `me`، `privacy`، `emergency`، `security`، `language`، `appearance`، `welcome`، `delete`، `home`، `appts`، `inbox` |
| 67 | الخصوصية | `screens/settings/privacy.html` | Privacy | `settings` |
| 68 | بطاقة الطوارئ | `screens/settings/emergency.html` | Emergency card | `settings` |
| 69 | الأمان | `screens/settings/security.html` | Security | `settings` |
| 70 | اللغة والمظهر | `screens/settings/language.html` | Language and appearance | `settings` |
| 71 | الثيم والمظهر | `screens/settings/appearance.html` | Theme and appearance | `settings` |
| 72 | حذف الحساب | `screens/settings/delete.html` | Delete account | `settings`، `welcome` |

## الموافقة بالرابط (ويب)

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 73 | رسالة SMS | `screens/link/sms.html` | SMS message | `lotp` |
| 74 | تأكيد الهوية | `screens/link/otp.html` | Verify | `lrequest` |
| 75 | طلب وصول | `screens/link/request.html` | Access request | `ldone`، `sms` |
| 76 | تمت الموافقة | `screens/link/done.html` | Approved | `welcome`، `sms` |

## الحالات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 77 | فاضي | `screens/states/empty.html` | Empty | `home`، `appts`، `me`، `inbox` |
| 78 | بدون إنترنت | `screens/states/offline.html` | Offline | `home`، `appts`، `me`، `inbox` |
| 79 | حصلت مشكلة | `screens/states/error.html` | Something went wrong | `home` |
| 80 | جاري التحميل | `screens/states/loading.html` | Loading | `home`، `appts`، `me`، `inbox` |
