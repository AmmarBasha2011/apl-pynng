"""مولّد تلقائياً — مكتبة pynng لـ APL.

مكتبة pynng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pynng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNNG_FUNCS = {
    "بينج_تلس_TLS_إعداد": "pynng.tls.TLSConfig",
    "بينج_تلس_TLS_إعداد_أضف_كا_ملف": "pynng.tls.TLSConfig.add_ca_file",
    "بينج_تلس_TLS_إعداد_ضبط_اوث_نمط": "pynng.tls.TLSConfig.set_auth_mode",
    "بينج_تلس_TLS_إعداد_ضبط_سيرت_مفتاح_ملف": "pynng.tls.TLSConfig.set_cert_key_file",
    "بينج_تلس_TLS_إعداد_ضبط_سيرفير_اسم": "pynng.tls.TLSConfig.set_server_name",
    "بينج_تلس_TLS_إعداد_ضبط_كا_سلسلة": "pynng.tls.TLSConfig.set_ca_chain",
    "بينج_تلس_TLS_إعداد_ضبط_ون_سيرت": "pynng.tls.TLSConfig.set_own_cert",
    "بينج_سوكادر_IPC_ادر": "pynng.sockaddr.IPCAddr",
    "بينج_سوكادر_ZT_ادر": "pynng.sockaddr.ZTAddr",
    "بينج_سوكادر_سوك_ادر": "pynng.sockaddr.SockAddr",
    "بينج_سوكادر_مجرد_ادر": "pynng.sockaddr.AbstractAddr",
    "بينج_سوكادر_ين_6_ادر": "pynng.sockaddr.In6Addr",
    "بينج_سوكادر_ين_ادر": "pynng.sockaddr.InAddr",
    "بينج_سوكادر_ينبروك_ادر": "pynng.sockaddr.InprocAddr",
    "بينج_نج_إلى_حرف": "pynng.nng.to_char",
    "بينج_نج_بوب_0": "pynng.nng.Pub0",
    "بينج_نج_بوس_0": "pynng.nng.Bus0",
    "بينج_نج_بوش_0": "pynng.nng.Push0",
    "بينج_نج_بول_0": "pynng.nng.Pull0",
    "بينج_نج_بولين_خيار": "pynng.nng.BooleanOption",
    "بينج_نج_بوينتير_خيار": "pynng.nng.PointerOption",
    "بينج_نج_بيب": "pynng.nng.Pipe",
    "بينج_نج_بيب_أغلق": "pynng.nng.Pipe.close",
    "بينج_نج_بيب_اسيند": "pynng.nng.Pipe.asend",
    "بينج_نج_بيب_اسيند_مسج": "pynng.nng.Pipe.asend_msg",
    "بينج_نج_بيب_سيند": "pynng.nng.Pipe.send",
    "بينج_نج_بيب_سيند_مسج": "pynng.nng.Pipe.send_msg",
    "بينج_نج_حجم_خيار": "pynng.nng.SizeOption",
    "بينج_نج_ديالير": "pynng.nng.Dialer",
    "بينج_نج_ديالير_أغلق": "pynng.nng.Dialer.close",
    "بينج_نج_ريب_0": "pynng.nng.Rep0",
    "بينج_نج_ريسبوندينت_0": "pynng.nng.Respondent0",
    "بينج_نج_ريق_0": "pynng.nng.Req0",
    "بينج_نج_زوج_0": "pynng.nng.Pair0",
    "بينج_نج_زوج_1": "pynng.nng.Pair1",
    "بينج_نج_سوب_0": "pynng.nng.Sub0",
    "بينج_نج_سوب_0_سوبسكريب": "pynng.nng.Sub0.subscribe",
    "بينج_نج_سوب_0_ونسوبسكريب": "pynng.nng.Sub0.unsubscribe",
    "بينج_نج_سورفيور_0": "pynng.nng.Surveyor0",
    "بينج_نج_سوك_ادر_خيار": "pynng.nng.SockAddrOption",
    "بينج_نج_سوكيت": "pynng.nng.Socket",
    "بينج_نج_سوكيت_أضف_بر_بيب_كونيكت_كب": "pynng.nng.Socket.add_pre_pipe_connect_cb",
    "بينج_نج_سوكيت_أضف_بوست_بيب_احذف_كب": "pynng.nng.Socket.add_post_pipe_remove_cb",
    "بينج_نج_سوكيت_أضف_بوست_بيب_كونيكت_كب": "pynng.nng.Socket.add_post_pipe_connect_cb",
    "بينج_نج_سوكيت_أغلق": "pynng.nng.Socket.close",
    "بينج_نج_سوكيت_احذف_بر_بيب_كونيكت_كب": "pynng.nng.Socket.remove_pre_pipe_connect_cb",
    "بينج_نج_سوكيت_احذف_بوست_بيب_احذف_كب": "pynng.nng.Socket.remove_post_pipe_remove_cb",
    "بينج_نج_سوكيت_احذف_بوست_بيب_كونيكت_كب": "pynng.nng.Socket.remove_post_pipe_connect_cb",
    "بينج_نج_سوكيت_اريكف": "pynng.nng.Socket.arecv",
    "بينج_نج_سوكيت_اريكف_مسج": "pynng.nng.Socket.arecv_msg",
    "بينج_نج_سوكيت_اسيند": "pynng.nng.Socket.asend",
    "بينج_نج_سوكيت_اسيند_مسج": "pynng.nng.Socket.asend_msg",
    "بينج_نج_سوكيت_جديد_كونتيكست": "pynng.nng.Socket.new_context",
    "بينج_نج_سوكيت_ديال": "pynng.nng.Socket.dial",
    "بينج_نج_سوكيت_ريكف": "pynng.nng.Socket.recv",
    "بينج_نج_سوكيت_ريكف_مسج": "pynng.nng.Socket.recv_msg",
    "بينج_نج_سوكيت_سيند": "pynng.nng.Socket.send",
    "بينج_نج_سوكيت_سيند_مسج": "pynng.nng.Socket.send_msg",
    "بينج_نج_سوكيت_ليستين": "pynng.nng.Socket.listen",
    "بينج_نج_صحيح_خيار": "pynng.nng.IntOption",
    "بينج_نج_كونتيكست": "pynng.nng.Context",
    "بينج_نج_كونتيكست_أغلق": "pynng.nng.Context.close",
    "بينج_نج_كونتيكست_اريكف": "pynng.nng.Context.arecv",
    "بينج_نج_كونتيكست_اريكف_مسج": "pynng.nng.Context.arecv_msg",
    "بينج_نج_كونتيكست_اسيند": "pynng.nng.Context.asend",
    "بينج_نج_كونتيكست_اسيند_مسج": "pynng.nng.Context.asend_msg",
    "بينج_نج_كونتيكست_ريكف": "pynng.nng.Context.recv",
    "بينج_نج_كونتيكست_ريكف_مسج": "pynng.nng.Context.recv_msg",
    "بينج_نج_كونتيكست_سيند": "pynng.nng.Context.send",
    "بينج_نج_كونتيكست_سيند_مسج": "pynng.nng.Context.send_msg",
    "بينج_نج_ليستينير": "pynng.nng.Listener",
    "بينج_نج_ليستينير_أغلق": "pynng.nng.Listener.close",
    "بينج_نج_مس_خيار": "pynng.nng.MsOption",
    "بينج_نج_ميساج": "pynng.nng.Message",
    "بينج_نج_نص_خيار": "pynng.nng.StringOption",
    "بينج_نج_نوت_يمبليمينتيد_خيار": "pynng.nng.NotImplementedOption",
    "بينج_يكسيبتيونس_NNG_استثناء": "pynng.exceptions.NNGException",
    "بينج_يكسيبتيونس_ادريس_ين_وس": "pynng.exceptions.AddressInUse",
    "بينج_يكسيبتيونس_ادريس_ينفاليد": "pynng.exceptions.AddressInvalid",
    "بينج_يكسيبتيونس_اقرأ_فقط": "pynng.exceptions.ReadOnly",
    "بينج_يكسيبتيونس_اكتب_فقط": "pynng.exceptions.WriteOnly",
    "بينج_يكسيبتيونس_الريدي_يكسيستس": "pynng.exceptions.AlreadyExists",
    "بينج_يكسيبتيونس_امبيجواوس": "pynng.exceptions.Ambiguous",
    "بينج_يكسيبتيونس_اوت_من_سباك": "pynng.exceptions.OutOfSpace",
    "بينج_يكسيبتيونس_اوت_من_فيليس": "pynng.exceptions.OutOfFiles",
    "بينج_يكسيبتيونس_اوثينتيكاتيون_خطأ": "pynng.exceptions.AuthenticationError",
    "بينج_يكسيبتيونس_باد_حالة": "pynng.exceptions.BadState",
    "بينج_يكسيبتيونس_باد_نوع": "pynng.exceptions.BadType",
    "بينج_يكسيبتيونس_بروتوكول_خطأ": "pynng.exceptions.ProtocolError",
    "بينج_يكسيبتيونس_بوسي": "pynng.exceptions.Busy",
    "بينج_يكسيبتيونس_بيرميسيون_دينيد": "pynng.exceptions.PermissionDenied",
    "بينج_يكسيبتيونس_تري_اجين": "pynng.exceptions.TryAgain",
    "بينج_يكسيبتيونس_تشيك_ير": "pynng.exceptions.check_err",
    "بينج_يكسيبتيونس_ديستيناتيون_ونريتشابل": "pynng.exceptions.DestinationUnreachable",
    "بينج_يكسيبتيونس_كانسيليد": "pynng.exceptions.Canceled",
    "بينج_يكسيبتيونس_كريبتو_خطأ": "pynng.exceptions.CryptoError",
    "بينج_يكسيبتيونس_كلوسيد": "pynng.exceptions.Closed",
    "بينج_يكسيبتيونس_كونيكتيون_ابورتيد": "pynng.exceptions.ConnectionAborted",
    "بينج_يكسيبتيونس_كونيكتيون_ريسيت": "pynng.exceptions.ConnectionReset",
    "بينج_يكسيبتيونس_كونيكتيون_ريفوسيد": "pynng.exceptions.ConnectionRefused",
    "بينج_يكسيبتيونس_مهلة": "pynng.exceptions.Timeout",
    "بينج_يكسيبتيونس_ميساج_تو_لارج": "pynng.exceptions.MessageTooLarge",
    "بينج_يكسيبتيونس_ميساج_حالة_خطأ": "pynng.exceptions.MessageStateError",
    "بينج_يكسيبتيونس_نو_ارجومينت": "pynng.exceptions.NoArgument",
    "بينج_يكسيبتيونس_نو_ميموري": "pynng.exceptions.NoMemory",
    "بينج_يكسيبتيونس_نو_ينتري": "pynng.exceptions.NoEntry",
    "بينج_يكسيبتيونس_نوت_سوبورتيد": "pynng.exceptions.NotSupported",
    "بينج_يكسيبتيونس_ينتيرنال": "pynng.exceptions.Internal",
    "بينج_يكسيبتيونس_ينتيروبتيد": "pynng.exceptions.Interrupted",
    "بينج_يكسيبتيونس_ينفاليد_وبيراتيون": "pynng.exceptions.InvalidOperation",
}

PYNNG_CONSTS = {
    "بينج_تلس_TLS_إعداد_AUTH_MODE_NONE": "pynng.tls.TLSConfig.AUTH_MODE_NONE",
    "بينج_تلس_TLS_إعداد_AUTH_MODE_ريكويريد": "pynng.tls.TLSConfig.AUTH_MODE_REQUIRED",
    "بينج_تلس_TLS_إعداد_AUTH_MODE_وبتيونال": "pynng.tls.TLSConfig.AUTH_MODE_OPTIONAL",
    "بينج_تلس_TLS_إعداد_MODE_سيرفير": "pynng.tls.TLSConfig.MODE_SERVER",
    "بينج_تلس_TLS_إعداد_MODE_كلينت": "pynng.tls.TLSConfig.MODE_CLIENT",
}

IMPORT_MODULES = ['pynng', 'pynng.exceptions', 'pynng.nng', 'pynng.sockaddr', 'pynng.tls']
IMPORT_CHECK = r"(?<![\w.])(?:pynng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNNG_HELP = [
    "# pynng - مكتبة pynng للغة APL",
]

_PYNNG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pynng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNNG_CONSTS:
        return PYNNG_CONSTS[word]
    if word in PYNNG_FUNCS:
        return PYNNG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNNG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNNG_TOKEN.sub(_pynng_replace, text)
