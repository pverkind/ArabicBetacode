from betaCode import betacodeToTurkish, pre_clean, betaCodeToArSimple
import csv

if __name__ == "__main__":
            
    turkish_test = """
ʿAbd-ullãh Ṣalāḥ-al-dīn Ūşşāqî
ʿAbd-ür-raḥmãn Eşref
Âhî
Aḥmed Vâṣıf Efendī
Aḥmed ʿĀsım
Aḥmed Ḥayātī
Aḥmed Süheylī Efendī
Aḫterī Muṣṭafá Efendī
ʿAlī ʿAzīz Efendī
ʿĀṣım Efendī Küçükçelebī-zādeh
ʿĀṣım Efendī Küçükçelebī-zādeh
ʿAyn-i ʿAlī
Bōsnāvî Sūdī
Bōsnāvî Sūdī
Çātāl-cālĩ ʿAlī Efendī
Debbāğ-zādeh Nuʿmān Efendī Istānbūlī
Emīn Nīhād
Erḍurūmlū Ibrâhīm Ḥaqqĩ
Erḍurūmlū Ibrâhīm Ḥaqqĩ
Erḍurūmlū Ibrâhīm Ḥaqqĩ
Erḍurūmlū Ibrâhīm Ḥaqqĩ
Erḍurūmlū Ibrâhīm Ḥaqqĩ
Esrār Dedeh
Eşref-ōğlū Rūmî
Evliyā Çelebī
Feyẓ-ullãh Seyyid
Fuḍūlî
Fuḍūlî
Fuḍūlî
Fuḍūlî
Girīdî Aḥmed Resmî Efendī
Girīdî Aḥmed Resmî Efendī
Ḥācĩ Bektāş Velī
Ḥāfıẓ ʿÖmer bin ʿAbd-ullãh el-Dāğıstānî 
Ḥaqqī
Ḫālideh Edīb Ādĩvār
Ḫālideh Edīb Ādĩvār
Ḫālideh Edīb Ādĩvār
Ḫālideh Edīb Ādĩvār
Ḫālideh Edīb Ādĩvār
Ḫālid Ḍiyā Ūşāklĩ-gīl
Ḫālid Ḍiyā Ūşāklĩ-gīl
Ḫālid Ḍiyā Ūşāklĩ-gīl
Ḫālid Ḍiyā Ūşāklĩ-gīl
Ḫālid Ḍiyā Ūşāklĩ-gīl
Ḥasan Şuʿūrī
Ḥasan Tevfīq
Ḫwācah Saʿd-ed-dīn
Ḥüseyin ibn Ismāʿīl Ayvānsarāyī
Ḥüseyin Murtaḍá Nazmī-zādeh
Ḥüseyin Rıfqī
Ibrāhīm Cevrî
Ibrāhīm Peçevî
Ibrāhīm Şināsī
Ibrāhīm Şināsī
Ibrāhīm Şināsī
Ismāʿīl Anqarah-vī
Ismāʿīl Anqarah-vī
Ismāʿīl Ḥaqqĩ Būrsavî
Qarah-çelebī-zādeh ʿAbd-ül-ʿazīz
Kâtib Çelebī
Kâtib Çelebī
Kâtib Çelebī
Keçeh-cī-zādeh Meḥmed ʿIzzet Mollā
Kemāl-zādeh ʿAlī Ekrem
Kōçī Beg
Lālī-zādeh ʿAbd-ül-bāqī
Lâmiʿî Çelebī
Lebīb
Leylâ Ḫanım
Lüṭfī Pāşā
Maḥmūd Hüdāyî
Meḥmed bin Meḥmed Edirneh-vî
Meḥmed Hemdemî Çelebī Ṣūlāq-zādeh
Meḥmed ʿIṣmetî
Meḥmed Lebīb
Meḥmed Ṯüreyyā Beg
Meşreb-zādeh Meḥmed ʿÂrif
Muʿallim Nācī
Muʿallim Nācī
Muʿallim Nācī
Muʿallim Nācī
Muʿallim Nācī
Muʿallim Nācī
Muḥammed Rāġib 
Muṣṭafá bin Aḥmed ʿÂlī
Muṣṭafá bin Aḥmed bin ʿÂlī
Muṣṭafá Naʿīmah
Müstaqīm-zādeh Süleymān Saʿd-ed-dīn
Nāmıq Kemāl
Nāmıq Kemāl
Nāmıq Kemāl
Nāmıq Kemāl
Nāmıq Kemāl
Nāmıq Kemāl
Nāmıq Kemāl
Necātī
Nişāncī-zâdeh Muḥyī-d-dīn Meḥmed
Nişāncĩ Meḥmed Pāşā
ʿOṯmān-zādeh Tāʾib
Rāşid Efendī
Refīq Ḫālid Qarāy
Refīq Ḫālid Qarāy
Refīq Ḫālid Qarāy
Refīq Ḫālid Qarāy
Sâʿî Muṣṭafá Çelebī
Ṣāliḥ Refʿet
Şamʿdānī-zādeh Fındıklĩlĩ Süleymān
Sâmî
Şānī-zādeh Meḥmed ʿAṭā-ullãh Efendī
Sārī ʿAbd-ullãh
Şems-ed-dīn Sīvāsî
Senâyî
Süleymān Çelebī
Ṭayyâr-zādeh Aḥmad ʻAṭâ
Vehbī
Vehbī
Vehbī
Veysî
Yāğlıkçĩ-zādeh Aḥmed Rifʿat
Yāyāqārī-yelī Aḥmed Reşīd
Ḍiyā Pāşā
Ḍiyā Pāşā
Ḍiyā Pāşā
Ḍiyā Pāşā
Ḍiyā Pāşā
===
Āġō Pāşānīn ḫāṭırātī
Aḫteri-yi kebīr
Âṯār-i eslâfındān Teḏkireŧ+ ül-bünyān
ʿAşq-ı memnūʿ
Āteş-den gōmlek: Sākāryā ordūsūnah
Āteş-pāreh
Beyānāt-ı Fetāvá-yı ʿÖmeriyyeh fi't-Ṭarāʾiki-'l-ʿaliyyeh
Bir õlũnün defterī
Bir yāzın tārīḫī
Celâl-ed-dīn Ḫwārzemşāh
Destânı Leylâ ve Mecnūn
Dīvān
Dīvān
Dīvān
Dīvān-ı belâġat-i ʿunvān-ı Esrār Dedeh Efendī
Dīvān
Dīvān
Dīvān
Dīvān
Dīvān
Dīvān
Dürret üt-tāc
El-Ōqyānūs fî tercemeŧi 'l-Qāmūs
Ellī dört farḍ şerḥī
Endülüs tārīḫī
Ferdī ve şürekâsī
Ferheng
Fetāvá-yı ʿAlī Efendī ve Fetāvá-yı Feyḍīyeh
Fetāvá-yı Cāmiʿ ül-icāreteyn
Fetāvá-yı Feyḍīyeh maʿa-n-nüqul
Feḍlekeh-i Kâtib Çelebī
Gezmī: tārīḫeh müstenid ḥikâyeh
Girīdı̂ Aḥmed Resmī Efendī'nin ʿaṣır-lārīndā taḥaddüṯ etmiş ōlān Rūsyā seferī ve sāyir vaqāyiʿ-i mühimmeh-yi ve Avrūpā devletlerīnīn reviş-i politkalarını mutaḍammın Ḫulâṣat ül-iʿtibār nām tārīḫçeh-sī-dir
Gülistān şerḥī
Gülşen-i ḫulefāʾ
Güzīdeh-i münşeʾat
Ḥadīqaŧ el-vüzerāʾ
Ḥadīqaŧ ül-cevāmiʿ
Ḥadīqaŧ üs-süʿadâʾ
Ḫarāb mabedler
Ḫarābāt
Ḫayālāt-i dil
Ḫurdah-fürūş
Ḥüsn-ü dil
Istānbūlʼūn īç-yũzũ
Qavānīn-i Āl-i ʿOṯmān der ḫülâsah-yi meḍāmīn-i defter-i dīvān
Kenʿān çōbānlārī: ōperā (ũç perdeh)
Kenz-i maḫfī
Kirpīnīn dediklerī
Kitāb ün-necāt
Kitāb-ı Süleymān-nāmeh
Külliyāt-ı Dīvān-ı Fuḍūlī
Künhü'l-Aḫbār nām-ı ʿAli tārīḫī
Lûġat-i Nācī
Lûṭfiyeh-yi Vehbī
Maḥāsin ül-âṯâr ve ḥaqāyiq ül-aḫbār
Māy ve siyāh
Maqālāt-i siyāsīyeh ve edebīyeh
Maʿrifatnāmeh
Medḫal-i coğrāfyā
Menāqıb-i Emīr Sulṭān ʿaleyh ir-raḥmeŧ-i vel-ġufrān
Menāqıb-i çihāryâr
Menāqıb-ı hünerverān
Meṯnevī-i şerīf şerḥī-i Ankarāvı̂
Mevʿūd hüküm
Minhāc ül-fuqarâʾ ; Hücceŧ üs-semâʾ
Mirʼāt-i kāʼināt 
Mīzānü ʾl-ḥaqq fī iḫtiyāri ʾl-aḥaqq
Muʿammā-yi ilãhī
Muḥayyelât
Müncī Bābā: ṭarīqat-i ʿâliyeh-yi Bektāşiyeh
Münşeʾāt-ı ʿÂṣım Efendī
Münteḫabât-ı Evliyā Çelebī
Mürʾi't-tevârīḫ
Müsāmeretnāmeh
Naʻt-i şerīf
Naqdü't-tevārīḫ
Niẓām-ı devleteh müteʿalliq Gōricīlī Kōçī Beg'in Saʿādetlī Mehābetlī Rābiʿ Sulṭān Murād Ḫān Ġāzi'ye verdīğī risaleh-dir.
نظام دولته متعلق گورجیلی کوچى بیگ‌نین سعادتلی مهابتلی رابع سلطان مراد خان غازی‌یه وردیغی رساله‌در
ʿOṯmānlī şāʿirlerī
ʿOṯmānlī tārīḫī
Revnaq-i Bustān
Risāleh-yi Ḥüseyniyeh
Rūḥ-i kemaā
Şāʿir evlenmesī
Sākin aldānmā, īnānmā, kānmā
Şehrengīz-i Būrsā
Ṯemerāt ül-fuʾād fi 'l-mebdeʾ ve 'l-meʿād
Sergüzeşt
Şerḥ ü-erbāʿīn ḥadīṯā
Şerḥ-i Dīvān-i Ḥāfıẓ
Şerḥ-i evrād-i Qādirı̂
Şerḥ-i qaṣīdeh-yi Mevlānā Cāmī
Şerḥ-i Nuḫbeh-yi Vehbī
Siyer-i nebī
Ṣıhhat ve maraḍ nām risāleh-sī
Sūdī şerḥ-i Bostān
Sünbüleh
Tāc-üt-tevārīḫ
Taḥrīb-i ḥarābāt
Taʿlīm ve terbiyeh
Tārīḫ-i Cevrī Çelebī
Tārīḫ-i ʻAṭā
Tārīḫ-i Küçükçelebī-zādeh
Tārīḫ-i Mıṣr ül-cedīd
Tārīḫ-i Naʿīmah: Ravḍaŧ ül-Hüseyn fī ḫulāṣaŧ-i aḫbār el-ḫāfıqayn
Tārīḫ-i Nişāncī Meḥmed Pāşā
Tārīḫ-i Peçevı̂
Tārīḫ-i Şānī-Zādeh
Tārīḫ-i Ṣōlāq-zādeh
Tārīḫ-Rāşid
Ṭarīqat-ı ʿāliye-yi Bayrāmiyeh'den ṭāyife-yi Melâmiyeh'nin ʿan'āneh-yi irādetlerī
Ṭarīqatnāmeh ; Külliyāt-ı dīvān-ı Ḥaḍreti Hüdāyī ʿAzīz Maḥmūd Efendī
Tefsīr-i Necātī
Tercīʿ-i bend ve terkīb-i bend
Tercümeh-yi ḥāl-i Emīr Nevrūz
Tevārīḫ-i Âl-i ʿOṯmān
Teḏkireŧ ül-ḥikem fī ṭabaqāt ül-ümem
Tuḥfeh şerḥī
Tuḥfeh-yi şerḥī-yi Ḥayātī
Tuḥfet ül-kibār fi esfār il-biḥār
Tuḥfet-üṣ-ṣükûk
Velāyetnāmeh
Viyānā sefāretnāmeh-sī
Yenī mevlūd-u nebī
Ẓafarnāmeh şerḥī
Ḍurūb-i emṯāl-i ʿOṯmāniye: 4004 ʿaded-i emṯālī ḥāvī-dir
"""
    
    print("TESTING BETACODE TO MODERN TURKISH:")
    for row in turkish_test.strip().split("\n"):
        print("*", row)
        print(">", betacodeToTurkish(row))
    input("CONTINUE? ")
    print("TESTING BETACODE TO OTTOMAN ARABIC SCRIPT:")
    for row in turkish_test.strip().split("\n"):
        print("*", row)
        print(">", betaCodeToArSimple(row, ottoman=True))
    input("CONTINUE? ")

    tsv_fp = "misc/Turkish conversion sample.tsv"
    import csv
    with open(tsv_fp, mode="r", encoding="utf-8") as file:
        print("COMPARING CONVERSION TO TURKISH WITH MANUAL TRANSCRIPTION:")
        print("(PRINTING ONLY CONFLICTS)")
        print("---")
        for row in csv.DictReader(file, delimiter="\t"):
            author_turkish = row["Author"]
            author_transcr = row["new transcription (done)"]
            author_ottoman = row["ChatGPT conversion into Ottoman script"]
            title_turkish = row["Title"]
            title_transcr = row['new transcription (in progress)']
            title_ottoman = row["Title ChatGPT conversion into Ottoman script"]
            conv = betacodeToTurkish(author_transcr)
            if conv != pre_clean(author_turkish):
                print("transcr:", author_transcr)
                print("turkish:", author_turkish)
                print("convert:", conv)
                print("ottoman:", author_ottoman)
                print("---")
                input()
            conv = betacodeToTurkish(title_transcr)
            if conv != pre_clean(title_turkish):
                print("transcr:", title_transcr)
                print("turkish:", title_turkish)
                print("convert:", conv)
                print("ottoman:", title_ottoman)
                print("---")
                input()
                  
