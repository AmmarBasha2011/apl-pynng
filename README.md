Last updated: 2026-12-05

# مكتبة pynng للغة APL

مكتبة pynng للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pynng`.

## التثبيت

```
عمار مكتبة تحميل pynng
```

أو من داخل مشروعك:

```apl
استورد pynng
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pynng`، فلازم تكون متسطبة:

```
pip install pynng
```

## الكلمات اللي بتضيفها

**115 عنصراً عربياً** (الدوال: 110، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينج_تلس_TLS_إعداد` | `pynng.tls.TLSConfig` | دالة |
| `بينج_تلس_TLS_إعداد_أضف_كا_ملف` | `pynng.tls.TLSConfig.add_ca_file` | دالة |
| `بينج_تلس_TLS_إعداد_ضبط_اوث_نمط` | `pynng.tls.TLSConfig.set_auth_mode` | دالة |
| `بينج_تلس_TLS_إعداد_ضبط_سيرت_مفتاح_ملف` | `pynng.tls.TLSConfig.set_cert_key_file` | دالة |
| `بينج_تلس_TLS_إعداد_ضبط_سيرفير_اسم` | `pynng.tls.TLSConfig.set_server_name` | دالة |
| `بينج_تلس_TLS_إعداد_ضبط_كا_سلسلة` | `pynng.tls.TLSConfig.set_ca_chain` | دالة |
| `بينج_تلس_TLS_إعداد_ضبط_ون_سيرت` | `pynng.tls.TLSConfig.set_own_cert` | دالة |
| `بينج_سوكادر_IPC_ادر` | `pynng.sockaddr.IPCAddr` | دالة |
| `بينج_سوكادر_ZT_ادر` | `pynng.sockaddr.ZTAddr` | دالة |
| `بينج_سوكادر_سوك_ادر` | `pynng.sockaddr.SockAddr` | دالة |
| `بينج_سوكادر_مجرد_ادر` | `pynng.sockaddr.AbstractAddr` | دالة |
| `بينج_سوكادر_ين_6_ادر` | `pynng.sockaddr.In6Addr` | دالة |
| `بينج_سوكادر_ين_ادر` | `pynng.sockaddr.InAddr` | دالة |
| `بينج_سوكادر_ينبروك_ادر` | `pynng.sockaddr.InprocAddr` | دالة |
| `بينج_نج_إلى_حرف` | `pynng.nng.to_char` | دالة |
| `بينج_نج_بوب_0` | `pynng.nng.Pub0` | دالة |
| `بينج_نج_بوس_0` | `pynng.nng.Bus0` | دالة |
| `بينج_نج_بوش_0` | `pynng.nng.Push0` | دالة |
| `بينج_نج_بول_0` | `pynng.nng.Pull0` | دالة |
| `بينج_نج_بولين_خيار` | `pynng.nng.BooleanOption` | دالة |
| `بينج_نج_بوينتير_خيار` | `pynng.nng.PointerOption` | دالة |
| `بينج_نج_بيب` | `pynng.nng.Pipe` | دالة |
| `بينج_نج_بيب_أغلق` | `pynng.nng.Pipe.close` | دالة |
| `بينج_نج_بيب_اسيند` | `pynng.nng.Pipe.asend` | دالة |
| `بينج_نج_بيب_اسيند_مسج` | `pynng.nng.Pipe.asend_msg` | دالة |
| `بينج_نج_بيب_سيند` | `pynng.nng.Pipe.send` | دالة |
| `بينج_نج_بيب_سيند_مسج` | `pynng.nng.Pipe.send_msg` | دالة |
| `بينج_نج_حجم_خيار` | `pynng.nng.SizeOption` | دالة |
| `بينج_نج_ديالير` | `pynng.nng.Dialer` | دالة |
| `بينج_نج_ديالير_أغلق` | `pynng.nng.Dialer.close` | دالة |
| `بينج_نج_ريب_0` | `pynng.nng.Rep0` | دالة |
| `بينج_نج_ريسبوندينت_0` | `pynng.nng.Respondent0` | دالة |
| `بينج_نج_ريق_0` | `pynng.nng.Req0` | دالة |
| `بينج_نج_زوج_0` | `pynng.nng.Pair0` | دالة |
| `بينج_نج_زوج_1` | `pynng.nng.Pair1` | دالة |
| `بينج_نج_سوب_0` | `pynng.nng.Sub0` | دالة |
| `بينج_نج_سوب_0_سوبسكريب` | `pynng.nng.Sub0.subscribe` | دالة |
| `بينج_نج_سوب_0_ونسوبسكريب` | `pynng.nng.Sub0.unsubscribe` | دالة |
| `بينج_نج_سورفيور_0` | `pynng.nng.Surveyor0` | دالة |
| `بينج_نج_سوك_ادر_خيار` | `pynng.nng.SockAddrOption` | دالة |
| `بينج_نج_سوكيت` | `pynng.nng.Socket` | دالة |
| `بينج_نج_سوكيت_أضف_بر_بيب_كونيكت_كب` | `pynng.nng.Socket.add_pre_pipe_connect_cb` | دالة |
| `بينج_نج_سوكيت_أضف_بوست_بيب_احذف_كب` | `pynng.nng.Socket.add_post_pipe_remove_cb` | دالة |
| `بينج_نج_سوكيت_أضف_بوست_بيب_كونيكت_كب` | `pynng.nng.Socket.add_post_pipe_connect_cb` | دالة |
| `بينج_نج_سوكيت_أغلق` | `pynng.nng.Socket.close` | دالة |
| `بينج_نج_سوكيت_احذف_بر_بيب_كونيكت_كب` | `pynng.nng.Socket.remove_pre_pipe_connect_cb` | دالة |
| `بينج_نج_سوكيت_احذف_بوست_بيب_احذف_كب` | `pynng.nng.Socket.remove_post_pipe_remove_cb` | دالة |
| `بينج_نج_سوكيت_احذف_بوست_بيب_كونيكت_كب` | `pynng.nng.Socket.remove_post_pipe_connect_cb` | دالة |
| `بينج_نج_سوكيت_اريكف` | `pynng.nng.Socket.arecv` | دالة |
| `بينج_نج_سوكيت_اريكف_مسج` | `pynng.nng.Socket.arecv_msg` | دالة |
| `بينج_نج_سوكيت_اسيند` | `pynng.nng.Socket.asend` | دالة |
| `بينج_نج_سوكيت_اسيند_مسج` | `pynng.nng.Socket.asend_msg` | دالة |
| `بينج_نج_سوكيت_جديد_كونتيكست` | `pynng.nng.Socket.new_context` | دالة |
| `بينج_نج_سوكيت_ديال` | `pynng.nng.Socket.dial` | دالة |
| `بينج_نج_سوكيت_ريكف` | `pynng.nng.Socket.recv` | دالة |
| `بينج_نج_سوكيت_ريكف_مسج` | `pynng.nng.Socket.recv_msg` | دالة |
| `بينج_نج_سوكيت_سيند` | `pynng.nng.Socket.send` | دالة |
| `بينج_نج_سوكيت_سيند_مسج` | `pynng.nng.Socket.send_msg` | دالة |
| `بينج_نج_سوكيت_ليستين` | `pynng.nng.Socket.listen` | دالة |
| `بينج_نج_صحيح_خيار` | `pynng.nng.IntOption` | دالة |
| `بينج_نج_كونتيكست` | `pynng.nng.Context` | دالة |
| `بينج_نج_كونتيكست_أغلق` | `pynng.nng.Context.close` | دالة |
| `بينج_نج_كونتيكست_اريكف` | `pynng.nng.Context.arecv` | دالة |
| `بينج_نج_كونتيكست_اريكف_مسج` | `pynng.nng.Context.arecv_msg` | دالة |
| `بينج_نج_كونتيكست_اسيند` | `pynng.nng.Context.asend` | دالة |
| `بينج_نج_كونتيكست_اسيند_مسج` | `pynng.nng.Context.asend_msg` | دالة |
| `بينج_نج_كونتيكست_ريكف` | `pynng.nng.Context.recv` | دالة |
| `بينج_نج_كونتيكست_ريكف_مسج` | `pynng.nng.Context.recv_msg` | دالة |
| `بينج_نج_كونتيكست_سيند` | `pynng.nng.Context.send` | دالة |
| `بينج_نج_كونتيكست_سيند_مسج` | `pynng.nng.Context.send_msg` | دالة |
| `بينج_نج_ليستينير` | `pynng.nng.Listener` | دالة |
| `بينج_نج_ليستينير_أغلق` | `pynng.nng.Listener.close` | دالة |
| `بينج_نج_مس_خيار` | `pynng.nng.MsOption` | دالة |
| `بينج_نج_ميساج` | `pynng.nng.Message` | دالة |
| `بينج_نج_نص_خيار` | `pynng.nng.StringOption` | دالة |
| `بينج_نج_نوت_يمبليمينتيد_خيار` | `pynng.nng.NotImplementedOption` | دالة |
| `بينج_يكسيبتيونس_NNG_استثناء` | `pynng.exceptions.NNGException` | دالة |
| `بينج_يكسيبتيونس_ادريس_ين_وس` | `pynng.exceptions.AddressInUse` | دالة |
| `بينج_يكسيبتيونس_ادريس_ينفاليد` | `pynng.exceptions.AddressInvalid` | دالة |
| `بينج_يكسيبتيونس_اقرأ_فقط` | `pynng.exceptions.ReadOnly` | دالة |
| `بينج_يكسيبتيونس_اكتب_فقط` | `pynng.exceptions.WriteOnly` | دالة |
| `بينج_يكسيبتيونس_الريدي_يكسيستس` | `pynng.exceptions.AlreadyExists` | دالة |
| `بينج_يكسيبتيونس_امبيجواوس` | `pynng.exceptions.Ambiguous` | دالة |
| `بينج_يكسيبتيونس_اوت_من_سباك` | `pynng.exceptions.OutOfSpace` | دالة |
| `بينج_يكسيبتيونس_اوت_من_فيليس` | `pynng.exceptions.OutOfFiles` | دالة |
| `بينج_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `pynng.exceptions.AuthenticationError` | دالة |
| `بينج_يكسيبتيونس_باد_حالة` | `pynng.exceptions.BadState` | دالة |
| `بينج_يكسيبتيونس_باد_نوع` | `pynng.exceptions.BadType` | دالة |
| `بينج_يكسيبتيونس_بروتوكول_خطأ` | `pynng.exceptions.ProtocolError` | دالة |
| `بينج_يكسيبتيونس_بوسي` | `pynng.exceptions.Busy` | دالة |
| `بينج_يكسيبتيونس_بيرميسيون_دينيد` | `pynng.exceptions.PermissionDenied` | دالة |
| `بينج_يكسيبتيونس_تري_اجين` | `pynng.exceptions.TryAgain` | دالة |
| `بينج_يكسيبتيونس_تشيك_ير` | `pynng.exceptions.check_err` | دالة |
| `بينج_يكسيبتيونس_ديستيناتيون_ونريتشابل` | `pynng.exceptions.DestinationUnreachable` | دالة |
| `بينج_يكسيبتيونس_كانسيليد` | `pynng.exceptions.Canceled` | دالة |
| `بينج_يكسيبتيونس_كريبتو_خطأ` | `pynng.exceptions.CryptoError` | دالة |
| `بينج_يكسيبتيونس_كلوسيد` | `pynng.exceptions.Closed` | دالة |
| `بينج_يكسيبتيونس_كونيكتيون_ابورتيد` | `pynng.exceptions.ConnectionAborted` | دالة |
| `بينج_يكسيبتيونس_كونيكتيون_ريسيت` | `pynng.exceptions.ConnectionReset` | دالة |
| `بينج_يكسيبتيونس_كونيكتيون_ريفوسيد` | `pynng.exceptions.ConnectionRefused` | دالة |
| `بينج_يكسيبتيونس_مهلة` | `pynng.exceptions.Timeout` | دالة |
| `بينج_يكسيبتيونس_ميساج_تو_لارج` | `pynng.exceptions.MessageTooLarge` | دالة |
| `بينج_يكسيبتيونس_ميساج_حالة_خطأ` | `pynng.exceptions.MessageStateError` | دالة |
| `بينج_يكسيبتيونس_نو_ارجومينت` | `pynng.exceptions.NoArgument` | دالة |
| `بينج_يكسيبتيونس_نو_ميموري` | `pynng.exceptions.NoMemory` | دالة |
| `بينج_يكسيبتيونس_نو_ينتري` | `pynng.exceptions.NoEntry` | دالة |
| `بينج_يكسيبتيونس_نوت_سوبورتيد` | `pynng.exceptions.NotSupported` | دالة |
| `بينج_يكسيبتيونس_ينتيرنال` | `pynng.exceptions.Internal` | دالة |
| `بينج_يكسيبتيونس_ينتيروبتيد` | `pynng.exceptions.Interrupted` | دالة |
| `بينج_يكسيبتيونس_ينفاليد_وبيراتيون` | `pynng.exceptions.InvalidOperation` | دالة |
| `بينج_تلس_TLS_إعداد_AUTH_MODE_NONE` | `pynng.tls.TLSConfig.AUTH_MODE_NONE` | ثابت |
| `بينج_تلس_TLS_إعداد_AUTH_MODE_ريكويريد` | `pynng.tls.TLSConfig.AUTH_MODE_REQUIRED` | ثابت |
| `بينج_تلس_TLS_إعداد_AUTH_MODE_وبتيونال` | `pynng.tls.TLSConfig.AUTH_MODE_OPTIONAL` | ثابت |
| `بينج_تلس_TLS_إعداد_MODE_سيرفير` | `pynng.tls.TLSConfig.MODE_SERVER` | ثابت |
| `بينج_تلس_TLS_إعداد_MODE_كلينت` | `pynng.tls.TLSConfig.MODE_CLIENT` | ثابت |
