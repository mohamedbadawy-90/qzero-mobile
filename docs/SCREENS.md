# خريطة الشاشات (68 شاشة)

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
| 11 | الرئيسية | `screens/home/home.html` | Home | `notifs`، `finddoc`، `queue`، `inbox`، `rxnew`، `refnew`، `specialty`، `code`، `family`، `me`، `mydocs`، `docprofile`، `whyad`، `log`، `appts` |
| 12 | الإشعارات | `screens/home/notifications.html` | Notifications | `home`، `request`، `queue`، `apptdetail`، `rxnew`، `refnew`، `appts`، `me`، `inbox` |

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
| 21 | دورك المباشر | `screens/appts/queue.html` | Your live turn | `home`، `cancelbk` |
| 22 | تفاصيل الموعد | `screens/appts/detail.html` | Visit details | `appts`، `sharing`، `queue`، `cancelbk` |
| 23 | إلغاء الحجز | `screens/appts/cancel.html` | Cancel booking | `apptdetail`، `appts` |
| 24 | ملخص الزيارة | `screens/appts/summary.html` | Visit summary | `appts`، `me` |

## الدكاترة والعيادات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 25 | الدكاترة | `screens/doctors/find.html` | Doctors | `home`، `whyad`، `docprofile`، `appts`، `me`، `inbox` |
| 26 | دكاتري | `screens/doctors/mine.html` | My doctors | `home`، `docprofile`، `day`، `finddoc`، `appts`، `me`، `inbox` |
| 27 | ملف الدكتور | `screens/doctors/profile.html` | Doctor profile | `finddoc`، `review`، `clinicprofile`، `day` |
| 28 | ملف العيادة | `screens/doctors/clinic.html` | Clinic profile | `docprofile`، `specialty` |
| 29 | ليه مُروَّج؟ | `screens/doctors/why-promoted.html` | Why sponsored? | `finddoc`، `privacy` |

## روشتاتي وتحاليلي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 30 | روشتة جديدة | `screens/orders/prescription.html` | New prescription | `home`، `pharmchoose`، `rxstatus` |
| 31 | اختار الصيدلية | `screens/orders/pharmacies.html` | Choose a pharmacy | `rxnew` |
| 32 | حالة طلب الدواء | `screens/orders/prescription-status.html` | Medicine order status | `home` |
| 33 | إحالة تحاليل | `screens/orders/referral.html` | Lab referral | `home`، `refchoose` |
| 34 | اختار المعمل | `screens/orders/referral-places.html` | Choose a lab | `refnew`، `refstatus` |
| 35 | حالة إحالة التحاليل | `screens/orders/referral-status.html` | Lab referral status | `home`، `docs` |

## ملفي الطبي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 36 | ملفي الطبي | `screens/profile/me.html` | My health profile | `settings`، `child`، `addchild`، `addallergy`، `editbasics`، `history`، `docs`، `sharing`، `log`، `home`، `appts`، `inbox` |
| 37 | إضافة حساسية | `screens/profile/add-allergy.html` | Add an allergy | `me` |
| 38 | تعديل الأساسيات | `screens/profile/edit-basics.html` | Edit essentials | `me` |
| 39 | التاريخ الطبي | `screens/profile/history.html` | Medical history | `me`، `visit` |
| 40 | تفاصيل الزيارة | `screens/profile/visit.html` | Visit details | `history`، `summary` |
| 41 | المستندات | `screens/profile/documents.html` | Documents | `me` |
| 42 | مين يشوف ملفي | `screens/profile/sharing.html` | Who can see my profile | `me`، `revoke` |
| 43 | سجل الوصول | `screens/profile/access-log.html` | Access log | `me` |

## طلبات الوصول

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 44 | طلبات الوصول | `screens/requests/inbox.html` | Access requests | `request`، `home`، `appts`، `me` |
| 45 | طلب وصول | `screens/requests/request.html` | Access request | `inbox`، `approved` |
| 46 | تمت الموافقة | `screens/requests/approved.html` | Approved | `sharing`، `inbox` |
| 47 | إيقاف الوصول | `screens/requests/revoke.html` | Stop access | `sharing` |
| 48 | كودي للاستقبال | `screens/requests/code.html` | My reception code | `home` |

## العيلة

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 49 | عيلتي | `screens/family/list.html` | My family | `me`، `child`، `handoff`، `addchild` |
| 50 | إضافة طفل | `screens/family/add-child.html` | Add a child | `family`، `addid` |
| 51 | رقم الطفل | `screens/family/add-id.html` | Child ID | `addchild`، `added` |
| 52 | اتضاف الطفل | `screens/family/added.html` | Child added | `child`، `family` |
| 53 | ملف يوسف | `screens/family/child.html` | Youssef's profile | `family`، `settings`، `history`، `sharing`، `me`، `home`، `appts`، `inbox` |
| 54 | عند 18 سنة | `screens/family/handoff.html` | At 18 | `family` |

## الإعدادات والخصوصية

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 55 | الإعدادات | `screens/settings/home.html` | Settings | `me`، `privacy`، `emergency`، `security`، `language`، `welcome`، `delete`، `home`، `appts`، `inbox` |
| 56 | الخصوصية | `screens/settings/privacy.html` | Privacy | `settings` |
| 57 | بطاقة الطوارئ | `screens/settings/emergency.html` | Emergency card | `settings` |
| 58 | الأمان | `screens/settings/security.html` | Security | `settings` |
| 59 | اللغة والمظهر | `screens/settings/language.html` | Language and appearance | `settings` |
| 60 | حذف الحساب | `screens/settings/delete.html` | Delete account | `settings`، `welcome` |

## الموافقة بالرابط (ويب)

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 61 | رسالة SMS | `screens/link/sms.html` | SMS message | `lotp` |
| 62 | تأكيد الهوية | `screens/link/otp.html` | Verify | `lrequest` |
| 63 | طلب وصول | `screens/link/request.html` | Access request | `ldone`، `sms` |
| 64 | تمت الموافقة | `screens/link/done.html` | Approved | `welcome`، `sms` |

## الحالات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 65 | فاضي | `screens/states/empty.html` | Empty | `home`، `appts`، `me`، `inbox` |
| 66 | بدون إنترنت | `screens/states/offline.html` | Offline | `home`، `appts`، `me`، `inbox` |
| 67 | حصلت مشكلة | `screens/states/error.html` | Something went wrong | `home` |
| 68 | جاري التحميل | `screens/states/loading.html` | Loading | `home`، `appts`، `me`، `inbox` |
