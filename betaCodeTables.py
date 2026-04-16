# The file includes three conversion tables.
# - betacodeTranslit: one-to-one unconventional
# - translitLOC:      Library of Congress Romanization of Arabic
# - translitSearch:   simplified transliteration for search and alphabetization purposes
#### To add
# - translitArabic:   conversion to Arabic script (also requires a different function with Arabic orthography rules)
# - possibly other transliteration flavors: Brill, French, German and Spanish tranliteration system differ from LOC

# One-to-one transliteration for computational research
# - main principle: one Arabic character = one Latin character
# - understandable for Arabists, but has some unconventional symbols
betacodeTranslit = {
# Alphabet letters
    '_a' : 'ā', # alif
    'b'  : 'b', # bā’
    'p'  : 'p', # pe / Persian
    't'  : 't', # tā’
    '_t' : 'ṯ', # thā’
    #'^g' : 'ǧ', # jīm
    'j'  : 'ǧ', # jīm
    '^c' : 'č', # chīm / Persian
    '*h' : 'ḥ', # ḥā’
    #'.h' : 'ḥ', # ḥā’
    '_h' : 'ḫ', # khā’
    'd'  : 'd', # dāl
    '_d' : 'ḏ', # dhāl
    'r'  : 'r', # rā’
    'z'  : 'z', # zayn
    '^z' : 'ž', # že / Persian
    's'  : 's', # sīn
    '^s' : 'š', # shīn
    '*s' : 'ṣ', # ṣād
    #'.s' : 'ṣ', # ṣād
    '*d' : 'ḍ', # ḍād
    #'.d' : 'ḍ', # ḍād
    '*t' : 'ṭ', # ṭā’
    #'.t' : 'ṭ', # ṭā’
    '*z' : 'ẓ', # ẓā’
    #'.z' : 'ẓ', # ẓā’
    '`'  : 'ʿ', # ‘ayn
    '*g' : 'ġ', # ghayn
    #'.g' : 'ġ', # ghayn
    'f'  : 'f', # fā’
    '*k' : 'ḳ', # qāf
    #'.k' : 'ḳ', # qāf
    'q'  : 'ḳ', # qāf
    'k'  : 'k', # kāf (Arabic and Persian)
    'g'  : 'g', # gāf / Persian
    'l'  : 'l', # lām
    'm'  : 'm', # mīm
    'n'  : 'n', # nūn
    'h'  : 'h', # hā’
    'v'  : 'v', # wāw
    'w'  : 'w', # wāw
    '_u' : 'ū', # wāw
    'y'  : 'y', # yā’ (Arabic and Persian)
    '_i' : 'ī', # yā’ (Arabic and Persian)
# Non-alphabetic letters
    '\'' : 'ʾ', # hamzaŧ
    '/a' : 'á', # alif maqṣūraŧ
    #':t' : 'ŧ', # tā’ marbūṭaŧ, add +, if in idafa (`_amma:t+ ba*gd_ad)
    '=t' : 'ŧ', # tā’ marbūṭaŧ, this is preferable for Alpheios
# Vowels
    '~a' : 'ã', # dagger alif
    'u'  : 'u', # ḍammaŧ    
    'i'  : 'i', # kasraŧ
    'a'  : 'a', # fatḥaŧ
    '?u'  : 'ủ', # ḍammaŧ    
    '?i'  : 'ỉ', # kasraŧ
    '?a'  : 'ả', # fatḥaŧ    
    #'.n' : 'ȵ',  # n of tanwīn
    #'^n' : 'ȵ',  # n of tanwīn
    #'_n' : 'ȵ',  # n of tanwīn
    '*n' : 'ȵ',   # n of tanwīn
    '*w' : 'ů',  # silent w, like in `Amru.n.w
    '*a' : 'å',  # silent alif, like in fa`al_u.a
# Paleo: explicit sukūn
    '!o' : '°',  # explicit sukūn
# Paleo: Dotless letters
    "?b" :  "ɓ",   # dotless b/t/th and non-final nūn/yāʾ
    "?q" :  "ɋ",   # dotless qāf
    "?n" :  "ɲ",   # dotless final nūn
    "?f" :  "ƒ",   # dotless fāʾ
# Turkish:
    "_c" :  "ç",   # Arabic letter Tcheh (Turkish transcription)
    "_s" :  "ş",   # Arabic letter Sheen (Turkish transcription)
    '^g' :  'ğ',   # Turkish rendering of ghayn
    "~n" :  "ñ",   # ARABIC LETTER NG
    "^a" :  "â",   # Turkish renderin of long a
    "^u" :  "û",   # Turkish renderin of long u
    "^i" :  "î",   # Turkish renderin of long i
    "_o" :  "ō",   # Turkish renderin of long o
    "~o" :  "õ",   # for Turkish ö represented in Arabic script as waw
    "~u" :  "ũ",   # for Turkish ü represented in Arabic script as waw
    "~i" :  "ĩ",   # for Turkish ı represented in Arabic script as ya
    "*o" :  "ö",   # for Turkish ö represented in Arabic script as damma
    "*u" :  "ü",   # for Turkish ü represented in Arabic script as damma
    "*i" :  "ı",   # Turkish letter ı
    }

# conventional US/LOC transliteration
translitLOC = {
# Alphabet letters
    'ā' : 'ā',  # alif
    'b' : 'b',  # bā’
    'p' : 'p',  # pe / Persian
    't' : 't',  # tā’
    'ṯ' : 'th', # thā’
    'ǧ' : 'j',  # jīm
    'č' : 'ch', # chīm / Persian
    'ḥ' : 'ḥ',  # ḥā’
    'ḫ' : 'kh', # khā’
    'd' : 'd',  # dāl
    'ḏ' : 'dh', # dhāl
    'r' : 'r',  # rā’
    'z' : 'z',  # zayn
    'ž' : 'zh', # zhe / Persian
    's' : 's',  # sīn
    'š' : 'sh', # shīn
    'ṣ' : 'ṣ',  # ṣād
    'ḍ' : 'ḍ',  # ḍād
    'ṭ' : 'ṭ',  # ṭā’
    'ẓ' : 'ẓ',  # ẓā’
    'ʿ' : 'ʿ',   # ‘ayn
    'ġ' : 'gh', # ghayn
    'f' : 'f',  # fā’
    'ḳ' : 'q',  # qāf
    'k' : 'k',  # kāf
    'g' : 'g',  # gāf / Persian
    'l' : 'l',  # lām
    'm' : 'm',  # mīm
    'n' : 'n',  # nūn
    'h' : 'h',  # hā’
    'w' : 'w',  # wāw
    'ū' : 'ū',  # wāw
    'y' : 'y',  # yā’
    'ī' : 'ī',  # yā’
# Non-alphabetic letters
    'ʾ' : 'ʾ',  # hamzaŧ
    'á' : 'ā',  # alif maqṣūraŧ
    'ŧ' : 'h',  # tā’ marbūṭaŧ
# Vowels
    'ã' : 'ā',  # dagger alif
    'a' : 'a',  # fatḥaŧ
    'u' : 'u',  # ḍammaŧ
    'i' : 'i',  # kasraŧ
    'ảȵ' : 'an',  # tanwīn fatḥ
    'ủȵ' : '',  # tanwīn ḍamm
    'ỉȵ' : '',  # tanwīn kasr
    'ů' : '',  # silent w, like in `Amru.n.w
    'å' : '',  # silent alif, like in fa`al_u.a
    'ả' : '',  # final fatḥaŧ
    'ỉ' : '',  # final ḍammaŧ
    'ủ' : '',  # final kasraŧ
    '°' : '',  # explicit sukūn
    
    }

# necessary for rendering searcheable lines
translitSearch = {
# Alphabet letters
    'ā' : 'a',  # alif
    'b' : 'b',  # bā’
    'p' : 'p',  # pe / Persian
    't' : 't',  # tā’
    'ṯ' : 'th', # thā’
    'ǧ' : 'j',  # jīm
    'č' : 'ch', # chīm / Persian
    'ḥ' : 'h',  # ḥā’
    'ḫ' : 'kh', # khā’
    'd' : 'd',  # dāl
    'ḏ' : 'dh', # dhāl
    'r' : 'r',  # rā’
    'z' : 'z',  # zayn
    'ž' : 'zh', # zhe / Persian
    's' : 's',  # sīn
    'š' : 'sh', # shīn
    'ṣ' : 's',  # ṣād
    'ḍ' : 'd',  # ḍād
    'ṭ' : 't',  # ṭā’
    'ẓ' : 'z',  # ẓā’
    'ʿ' : '',   # ‘ayn
    'ġ' : 'gh', # ghayn
    'f' : 'f',  # fā’
    'ḳ' : 'q',  # qāf
    'k' : 'k',  # kāf
    'g' : 'g',  # gāf / Persian
    'l' : 'l',  # lām
    'm' : 'm',  # mīm
    'n' : 'n',  # nūn
    'h' : 'h',  # hā’
    'w' : 'w',  # wāw
    'ū' : 'u',  # wāw
    'y' : 'y',  # yā’
    'ī' : 'i',  # yā’
# Non-alphabetic letters
    'ʾ' : '',   # hamzaŧ
    'á' : 'a',  # alif maqṣūraŧ
    'ŧ' : 'h',  # tā’ marbūṭaŧ
# Vowels
    'ã' : 'a',  # dagger alif
    'a' : 'a',  # fatḥaŧ
    'u' : 'u',  # ḍammaŧ
    'i' : 'i',  # kasraŧ
    'ảȵ' : 'an',  # tanwīn fatḥ
    'ủȵ' : '',  # tanwīn ḍamm
    'ỉȵ' : '',  # tanwīn kasr
    'ů' : '',   # silent w, like in `Amru.n.w
    'å' : '',   # silent alif, like in fa`al_u.a
    'ả' : '',   # final fatḥaŧ
    'ỉ' : '',   # final kasraŧ
    'ủ' : '',   # final ḍammaŧ
    '°' : '',   # explicit sukūn
    }

##translitArabic = {
### Alphabet letters
##    'ā' : ' ا ',  # alif
##    'b' : ' ب ',  # bāʾ
##    'p' : ' پ ',  # pe / Persian, Turkish
##    't' : ' ت ',  # tāʾ
##    'ṯ' : ' ث ',  # thāʾ
##    'ǧ' : ' ج ',  # jīm
##    'j' : ' ج ',  # jīm
##    'č' : ' چ ',  # chīm / Persian, Turkish
##    'ḥ' : ' ح ',  # ḥāʾ
##    'ḫ' : ' خ ',  # khāʾ
##    'd' : ' د ',  # dāl
##    'ḏ' : ' ذ ',  # dhāl
##    'r' : ' ر ',  # rāʾ
##    'z' : ' ز ',  # zayn
##    'ž' : ' ژ ',  # zhe / Persian, Turkish
##    's' : ' س ',  # sīn
##    'š' : ' ش ',  # shīn
##    'ṣ' : ' ص ',  # ṣād
##    'ḍ' : ' ض ',  # ḍād
##    'ṭ' : ' ط ',  # ṭāʾ
##    'ẓ' : ' ظ ',  # ẓāʾ
##    'ʿ' : ' ع ',  # ʿayn
##    'ġ' : ' غ ',  # ghayn
##    'f' : ' ف ',  # fā’
##    'ḳ' : ' ق ',  # qāf
##    'q' : ' ق ',  # qāf
##    'k' : ' ك ',  # kāf
##    'g' : ' گ ',  # gāf / Persian, Turkish
##    'l' : ' ل ',  # lām
##    'm' : ' م ',  # mīm
##    'n' : ' ن ',  # nūn
##    'h' : ' ه ',  # hāʾ
##    'w' : ' و ',  # wāw
##    'ū' : ' و ',  # wāw
##    'y' : ' ي ',  # yāʾ
##    'ī' : ' ي ',  # yāʾ
### Non-alphabetic letters
##    'ʾ' : ' ء ',  # hamza
##    'á' : ' ٰى ',  # alif maqṣūraŧ
##    'ŧ' : ' ة ',  # tāʾ marbūṭaŧ
### Vowels
##    'ã'  : ' ٰ ',  # dagger alif
##    'a'  : ' َ ',  # fatḥaŧ
##    'u'  : ' ُ ',  # ḍammaŧ
##    'i'  : ' ِ ',  # kasraŧ
##    'ảȵ' : ' ً ',  # tanwīn fatḥ
##    'ủȵ' : ' ٌ ',  # tanwīn ḍamm
##    'ỉȵ' : ' ٍ ',  # tanwīn kasr
##    'ů' : ' و ',  # silent w, like in `Amru.n.w
##    'å' : ' ا ',  # silent alif, like in fa`al_u.a
##    'ả' : ' َ ',  # final fatḥaŧ
##    'ỉ' : ' ِ ',  # final kasraŧ
##    'ủ' : ' ُ ',  # final ḍammaŧ
### Paleo: explicit sukūn
##    '°' : ' ْ ',  # explicit sukūn
### Paleo: Dotless letters
##    "ɓ" : " ٮ",   # dotless b/t/th and non-final nūn/yāʾ
##    "ɋ" : " ٯ",   # dotless qāf
##    "ɲ" : " ں",   # dotless final nūn
##    "ƒ" : " ڡ",   # dotless fā
##    }

translitArabic = {
# Consonants:
    'b' : ' ب ',  # bāʾ
    'p' : ' پ ',  # pe / Persian, Turkish
    't' : ' ت ',  # tāʾ
    'ṯ' : ' ث ',  # thāʾ
    'j' : ' ج ',  # jīm
    'c' : ' ج ',  # jīm
    'č' : ' چ ',  # chīm / Persian, Turkish
    'ç' : ' چ ',  # chīm / Persian, Turkish
    'ḥ' : ' ح ',  # ḥāʾ
    'ḫ' : ' خ ',  # khāʾ
    'd' : ' د ',  # dāl
    'ḏ' : ' ذ ',  # dhāl
    'r' : ' ر ',  # rāʾ
    'z' : ' ز ',  # zayn
    'ž' : ' ژ ',  # zhe / Persian, Turkish
    's' : ' س ',  # sīn
    'š' : ' ش ',  # shīn
    'ş' : ' ش ',  # shīn
    'ṣ' : ' ص ',  # ṣād
    'ḍ' : ' ض ',  # ḍād
    'ṭ' : ' ط ',  # ṭāʾ
    'ẓ' : ' ظ ',  # ẓāʾ
    'ʿ' : ' ع ',  # ʿayn
    'ġ' : ' غ ',  # ghayn
    'ğ' : ' غ ',  # ghayn
    'f' : ' ف ',  # fā’
    'ḳ' : ' ق ',  # qāf
    'q' : ' ق ',  # qāf
    'k' : ' ك ',  # kāf
    'g' : ' گ ',  # gāf / Persian, Turkish
    'ñ' : ' ڭ ',  # ng  / Turkish
    'l' : ' ل ',  # lām
    'm' : ' م ',  # mīm
    'n' : ' ن ',  # nūn
    'h' : ' ه ',  # hāʾ
    'w' : ' و ',  # wāw
    'v' : ' و ',  # wāw
    'y' : ' ي ',  # yāʾ
# Non-alphabetic letters
    'ʾ' : ' ء ',  # hamza
    'á' : ' ٰى ',  # alif maqṣūraŧ
    'ŧ' : ' ة ',  # tāʾ marbūṭaŧ
# Vowels
    'a' : ' َ ',   # fatḥaŧ
    'e' : ' َ ',   # fatḥaŧ
    'i' : ' ِ ',   # kasraŧ
    'ı' : ' ِ ',   # kasraŧ (Turkish)
    'u' : ' ُ ',   # ḍammaŧ
    'o' : ' ُ ',   # ḍammaŧ
    'ü' : ' ُ ',   # ḍammaŧ (Turkish)
    'ö' : ' ُ ',   # ḍammaŧ (Turkish)
    'ā' : ' ا ',  # alif (rendered in Turkish as a)
    'â' : ' ا ',  # alif (rendered in Turkish as â)
    'ī' : ' ي ',  # yāʾ (rendered in Turkish as i)
    'î' : ' ي ',  # yāʾ (rendered in Turkish as î)
    'ĩ' : ' ي ',  # yāʾ (rendered in Turkish as ı)
    'ū' : ' و ',  # wāw (rendered in Turkish as u)
    'û' : ' و ',  # wāw (rendered in Turkish as û)
    'ō' : ' و ',  # wāw (rendered in Turkish as o)
    'ã' : ' ٰ ',   # dagger alif
    'ũ' : ' و ',  # wāw (rendered in Turkish as ü)
    'õ' : ' و ',  # wāw (rendered in Turkish as ö)
    'ảȵ': ' ً ',   # tanwīn fatḥ
    'ủȵ': ' ٌ ',   # tanwīn ḍamm
    'ỉȵ': ' ٍ ',   # tanwīn kasr
    'ů' : ' و ',  # silent w, like in `Amru.n.w
    'å' : ' ا ',  # silent alif, like in fa`al_u.a
    'ả' : ' َ ',   # final fatḥaŧ
    'ỉ' : ' ِ ',   # final kasraŧ
    'ủ' : ' ُ ',   # final ḍammaŧ
# Paleo: explicit sukūn
    '°' : ' ْ ',  # explicit sukūn
# Paleo: Dotless letters
    "ɓ" : " ٮ",   # dotless b/t/th and non-final nūn/yāʾ
    "ɋ" : " ٯ",   # dotless qāf
    "ɲ" : " ں",   # dotless final nūn
    "ƒ" : " ڡ",   # dotless fā
    }

translitTurkish = {
# Alphabet letters
    'b' : ' b ',  # bāʾ  
    'p' : ' p ',  # pe / Persian, Turkish
    't' : ' t ',  # tāʾ
    'ṯ' : ' s ',  # thāʾ
    'j' : ' c ',  # jīm
    'c' : ' c ',  # jīm
    'č' : ' ç ',  # chīm / Persian, Turkish
    'ḥ' : ' h ',  # ḥāʾ
    'ḫ' : ' h ',  # khāʾ
    'd' : ' d ',  # dāl
    'ḏ' : ' z ',  # dhāl
    'r' : ' r ',  # rāʾ
    'z' : ' z ',  # zayn
    'ž' : ' j ',  # zhe / Persian, Turkish
    'ž' : ' ژ ',  # zhe / Persian, Turkish
    's' : ' s ',  # sīn
    'š' : ' ş ',  # shīn
    'ş' : ' ş ',  # shīn
    'ṣ' : ' s ',  # ṣād
    'ḍ' : ' z ',  # ḍād
    'ṭ' : ' t ',  # ṭāʾ
    'ẓ' : ' z ',  # ẓāʾ
    'ʿ' : " ' ",  # ʿayn
    'ġ' : ' g ',  # ghayn
    'ğ' : ' ğ ',  # ghayn
    'f' : ' f ',  # fā’
    'ḳ' : ' k ',  # qāf
    'q' : ' k ',  # qāf
    'k' : ' k ',  # kāf
    'g' : ' g ',  # gāf / Persian, Turkish
    'ñ' : ' n ',  # ng  / Turkish
    'l' : ' l ',  # lām
    'm' : ' m ',  # mīm
    'n' : ' n ',  # nūn
    'h' : ' h ',  # hāʾ
    'w' : ' v ',  # wāw
    'y' : ' y ',  # yāʾ
# Non-alphabetic letters
    'ʾ' : " ' ",  # hamza (CHECK!)
    'á' : ' a ',  # alif maqṣūraŧ
    'ŧ' : ' t ',  # tāʾ marbūṭaŧ
# Vowels
    'a' : ' a ',  # fatḥaŧ
    'e' : ' e ',  # fatḥaŧ
    'i' : ' i ',  # kasraŧ
    'ı' : ' ı ',  # kasraŧ
    'u' : ' u ',  # ḍammaŧ
    'ü' : ' ü ',  # ḍammaŧ
    'ö' : ' ö ',  # ḍammaŧ
    'ā' : ' a ',  # alif (rendered in Turkish as a)
    'â' : ' â ',  # alif (rendered in Turkish as â)
    'ī' : ' i ',  # yāʾ (rendered in Turkish as i)
    'î' : ' î ',  # yāʾ (rendered in Turkish as î)
    'ū' : ' u ',  # wāw (rendered in Turkish as u)
    'û' : ' û ',  # wāw (rendered in Turkish as û)
    'ō' : ' o ',   # wāw
    'ã' : ' a ',  # dagger alif
    'ũ' : ' ü ',  # wāw (rendered in Turkish as ü)
    'õ' : ' ö ',  # wāw (rendered in Turkish as ö)
    'ĩ' : ' ı ',  # yāʾ (rendered in Turkish as ı)
    'ảȵ': '',     # tanwīn fatḥ
    'ủȵ': '',     # tanwīn ḍamm
    'ỉȵ': '',     # tanwīn kasr
    'ů' : '',     # silent w, like in `Amru.n.w
    'å' : '',     # silent alif, like in fa`al_u.a
    'ả' : '',     # final fatḥaŧ
    'ỉ' : '',     # final kasraŧ
    'ủ' : '',     # final ḍammaŧ
# Paleo: explicit sukūn
    '°' : '',  # explicit sukūn
### Paleo: Dotless letters
##    "ɓ" : " ٮ",   # dotless b/t/th and non-final nūn/yāʾ
##    "ɋ" : " ٯ",   # dotless qāf
##    "ɲ" : " ں",   # dotless final nūn
##    "ƒ" : " ڡ",   # dotless fā
    }

arabicBetaCode = {
# Alphabet letters
    " ا " :  "_a",   # alif
    " أ " :  "'a",   # alif with hamza on top
    " إ " :  "'i",   # alif alif with hamza beneath
    " آ " :  "'_a",  # alif + madda
    #" ٱ " : "???",   # alif + waṣla
    " ب " :  "b",   # bāʾ
    " پ " :  "p",   # pe / Persian
    " ت " :  "t",   # tāʾ
    " ث " :  "_t",  # thāʾ
    " ج " :  "^g",  # jīm
    " چ " :  "^c",  # chīm / Persian
    " ح " :  "*h",  # ḥāʾ
    " خ " :  "_h",  # khāʾ
    " د " :  "d",   # dāl
    " ذ " :  "_d",  # dhāl
    " ر " :  "r",   # rāʾ
    " ز " :  "z",   # zayn
    " ژ " :  "^z",  # zhe / Persian
    " س " :  "s",   # sīn
    " ش " :  "^s",  # shīn
    " ص " :  "*s",  # ṣād
    " ض " :  "*d",  # ḍād
    " ط " :  "*t",  # ṭāʾ
    " ظ " :  "*z",  # ẓāʾ
    " ع " :  "`",   # ʿayn
    " غ " :  "*g",  # ghayn
    " ف " :  "f",   # fā’
    " ق " :  "q",   # qāf
    " ك " :  "k",   # kāf
    " ک " :  "k",   # kāf / Persian
    " گ " :  "g",   # gāf / Persian
    " ل " :  "l",   # lām
    " م " :  "m",   # mīm
    " ن " :  "n",   # nūn
    " ه " :  "h",   # hāʾ
    " و " :  "w",   # wāw
    " ي " :  "y",   # yāʾ
    " ی " :  "y",   # yāʾ / Persian
# Non-alphabetic letters
    " ء " :  "'",   # hamza
    " ئ " :  "'i",  # hamza
    " ؤ " :  "'u",  # hamza
    " ى " :  "/a",  # alif maqṣūraŧ
    " ة " :  "=t",  # tāʾ marbūṭaŧ
    " ـ " :  "",    # kashīdaŧ
# Vowels
    " ٰ " :  "~a",  # dagger alif
    " َ " :  "a",   # fatḥaŧ
    " ُ " :  "u",   # ḍammaŧ
    " ِ " :  "i",   # kasraŧ
    " ً " :  "?a*n", # tanwīn fatḥ
    " ٌ " :  "?u*n", # tanwīn ḍamm
    " ٍ " :  "?i*n", # tanwīn kasr
# Paleo: Dotless letters
    " ٮ" :  "?b",   # dotless b/t/th and non-final nūn/yāʾ
    " ٯ" :  "?q",   # dotless qāf
    " ں" :  "?n",   # dotless final nūn
    " ڡ" :  "?f",   # dotless fāʾ
# Paleo: explicit sukūn
    " ْ " :  "!o",   # explicit sukūn
    }
