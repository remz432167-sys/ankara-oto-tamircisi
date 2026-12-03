# -*- coding: utf-8 -*-
"""Hizmet metinleri. Fiyat, süre, garanti, 'yetkili servis', 'orijinal parça' iddiası yok."""

UC = "Fiat Ducato, Peugeot Boxer ve Citroën Jumper"

HIZMET_METIN = {
    "periyodik-bakim": {
        "title": "Ducato, Boxer, Jumper Periyodik Bakım Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper periyodik bakım: yağ, filtreler, triger, fren ve kilometreye göre bakım kalemleri.",
        "h1": "Ducato, Boxer ve Jumper Periyodik Bakım",
        "giris": "Ticari aracınız çalıştıkça kazandırır. Düzenli bakım, yolda kalma riskini ve büyük arıza masraflarını azaltmanın en etkili yolu.",
        "bolumler": [
            ("Bakımda neler yapılıyor?", "Periyodik bakımda motor yağı ve yağ filtresi, hava filtresi, yakıt (mazot) filtresi ve polen filtresi kilometreye ve kullanım koşuluna göre değiştirilir. Bunun yanında fren balata ve diskleri, antifriz seviyesi ve donma derecesi, kayışlar, hortumlar, akü ve şarj sistemi, ön takım ve lastikler kontrol edilir. Aracın bakım geçmişine göre triger seti, V kayışı, buji ısıtıcı ve fren hidroliği gibi kalemlerin zamanı gelip gelmediği değerlendirilir."),
            ("Ağır kullanıma göre bakım", f"{UC}, çoğu zaman yük ya da yolcu taşıyarak, şehir içinde dur-kalk trafikte ya da uzun yolda yoğun tempoda çalışır. Bu tür kullanım, üretici bakım tablosunda 'ağır kullanım' olarak geçen koşullara girer ve bazı bakım kalemlerinin daha sık yapılmasını gerektirebilir. Aracınızın nasıl kullanıldığını konuşarak bakım aralığını buna göre planlıyoruz."),
            ("Yağ ve filtre seçimi", "Bu araçlardaki dizel motorlar, özellikle partikül filtresi (DPF) bulunan sürümlerde, motor üreticisinin belirttiği normlara uygun yağ ister. Yanlış norm yağ kullanımı DPF'nin daha çabuk dolmasına ve motor aşınmasına yol açabilir. Bakımda aracınızın motor koduna ve donanımına uygun yağ ve filtreyi kullanıyoruz."),
            ("Bakım kaydı tutun", "Her bakımda yapılan işlemleri, değişen parçaları ve kilometreyi kayıt altına almak hem bir sonraki bakımı planlamayı kolaylaştırır hem de aracın ikinci el değerini korur. Bakım sonrası yapılan işlemleri size ayrıntılı olarak anlatıyoruz."),
        ],
        "sss": [
            ("Ducato, Boxer ve Jumper ne sıklıkla bakıma girmeli?", "Bakım aralığı motor tipine, model yılına ve kullanım koşuluna göre değişir. Aracınızın kilometresini ve kullanımını konuşarak doğru aralığı birlikte belirleyelim."),
            ("Bakım ne kadar sürer?", "Yapılacak işlemlere ve parça durumuna göre değişir. Randevu sırasında yaklaşık süreyi konuşuyoruz."),
            ("Parçayı ben getirebilir miyim?", "Bu konuyu randevu sırasında konuşalım; parçanın uygunluğunu birlikte değerlendirelim."),
        ],
    },
    "motor-tamiri": {
        "title": "Ducato, Boxer, Jumper Motor Tamiri Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper motor tamiri ve arıza tespiti: çekiş kaybı, duman, motor sesi, yağ eksiltme, enjektör ve turbo sorunları.",
        "h1": "Ducato, Boxer ve Jumper Motor Tamiri",
        "giris": "Çekiş kaybı, siyah ya da beyaz duman, motor sesi, yağ eksiltme ya da yanan arıza lambası; sorunu doğru tespit edip motorunuzu yeniden güvenle çalışır hale getirmeyi hedefliyoruz.",
        "bolumler": [
            ("Önce doğru teşhis", "Motor arızalarında aynı belirti farklı nedenlerden kaynaklanabilir. Örneğin çekiş kaybı; turbo, enjektör, yakıt besleme, hava kaçağı, EGR ya da DPF sorunlarından herhangi birinden olabilir. Bu yüzden önce arıza tespit cihazıyla hata kodlarını ve canlı verileri okuyor, ardından mekanik kontrollerle sorunun kaynağını netleştiriyoruz. Parça değiştirmeden önce teşhisi kesinleştirmek gereksiz masrafın önüne geçer."),
            ("Sık karşılaşılan motor şikâyetleri", "Bu araçlarda en sık duyduğumuz şikâyetler; yokuşta ve yüklüyken çekiş düşmesi, motorun 'emniyet moduna' geçmesi, ilk çalıştırmada zorlanma, egzozdan duman, rölantide titreme, motor sesinde değişiklik ve yağ ya da antifriz eksiltmedir. Bu belirtilerden birini fark ettiğinizde aracı zorlamadan kontrol ettirmek, sorunun büyümesini önler."),
            ("Enjektör, turbo ve yakıt sistemi", "Common rail dizel motorlarda enjektörler, yüksek basınç pompası ve turbo, motor performansının ana belirleyicileridir. Yakıt kalitesi, filtre bakımı ve kullanım şekli bu parçaların ömrünü doğrudan etkiler. Enjektör geri dönüş testleri, turbo basınç kontrolleri ve yakıt sistemi kontrolleriyle sorunun hangi parçada olduğunu belirliyoruz."),
            ("Soğutma ve yağlama sistemi", "Hararet yapan, antifriz eksilten ya da yağ basıncı uyarısı veren bir motor sürülmemelidir. Radyatör, termostat, su pompası, conta ve hortum kontrolleriyle soğutma sistemini; yağ pompası, yağ seviyesi ve kaçak kontrolleriyle yağlama sistemini değerlendiriyoruz. Bu tür arızalarda aracı atölyeye çekiciyle getirmek gerekebilir."),
        ],
        "sss": [
            ("Arıza lambası yanıyor, aracı kullanabilir miyim?", "Lamba sarı ve araç normal çalışıyorsa kısa mesafe kontrollü kullanılabilir; kırmızı uyarı, hararet ya da yağ basıncı uyarısı varsa aracı durdurun ve bizi arayın."),
            ("Motor neden emniyet moduna geçiyor?", "Turbo basıncı, yakıt basıncı, EGR, DPF ya da sensör kaynaklı birçok neden olabilir. Hata kodlarını okuyarak gerçek nedeni buluyoruz."),
            ("Motor rektifiye yapıyor musunuz?", "Motorun durumuna göre yapılacak işlemi birlikte değerlendiriyoruz; ayrıntıları muayeneden sonra konuşuyoruz."),
        ],
    },
    "debriyaj-sanziman": {
        "title": "Ducato, Boxer, Jumper Debriyaj ve Şanzıman Tamiri Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper debriyaj seti, volan ve şanzıman tamiri: kaçıran debriyaj, titreşim, vites geçiş sorunları.",
        "h1": "Debriyaj, Volan ve Şanzıman Tamiri",
        "giris": "Yük taşıyan, sık kalkış yapan ticari araçlarda debriyaj ve volan en çok yıpranan parçalar arasında. Belirtileri erken fark etmek, yolda kalmanın önüne geçer.",
        "bolumler": [
            ("Debriyaj ne zaman değişir?", "Debriyajın kaçırması (gaza basınca devrin yükselip aracın hızlanmaması), pedalın yükselmesi ya da sertleşmesi, kalkışta titreme ve yanık kokusu, debriyaj setinin ömrünü tamamladığına işaret edebilir. Yüklü kalkış, yokuşta bekleme ve debriyajı yarım basılı tutma alışkanlığı aşınmayı hızlandırır."),
            ("Çift kütleli volan", "Bu araçların birçok motor sürümünde çift kütleli volan bulunur. Volan yıprandığında rölantide ya da motoru kapatırken tıkırtı, kalkışta sarsıntı ve vites değiştirirken vuruntu hissedilebilir. Debriyaj değişiminde volanın durumunu da mutlaka kontrol ediyoruz; yıpranmış volanla takılan yeni debriyaj seti kısa sürede sorun çıkarabilir."),
            ("Şanzıman sorunları", "Vites geçirirken zorlanma, vitesten çıkma, şanzımandan gelen uğultu ya da yağ kaçağı şanzıman kaynaklı olabilir. Önce vites kolu bağlantıları, debriyaj hidroliği ve şanzıman yağı kontrol edilir; sorun şanzıman içindeyse rulman, senkromeç ya da dişli durumuna göre onarım planlanır."),
            ("Hidrolik ve merkezler", "Debriyaj pedalı boşa düşüyor ya da yere kadar basıp geri gelmiyorsa sorun debriyaj üst veya alt merkezinde, hidrolik hattında ya da hidrolik yağında olabilir. Bu durumda araç kullanılmamalı; yol yardım için arayabilirsiniz."),
        ],
        "sss": [
            ("Debriyaj değişiminde volan da değişmeli mi?", "Her zaman değil. Volanın durumunu ölçüp kontrol ettikten sonra değişim gerekip gerekmediğini söylüyoruz."),
            ("Debriyaj kaçırıyor, aracı kullanabilir miyim?", "Kaçırma ilerledikçe araç yokuşta ve yüklüyken yürüyemez hale gelebilir. Mümkün olan en kısa sürede kontrol ettirin."),
            ("Vites geçmiyor, ne yapmalıyım?", "Aracı zorlamayın; bizi arayın. Gerekirse aracı atölyeye çekiciyle getirmeyi planlayalım."),
        ],
    },
    "dpf-egr-adblue": {
        "title": "Ducato, Boxer, Jumper DPF, EGR ve AdBlue Arızaları Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper DPF (partikül filtresi), EGR ve AdBlue arızaları: emisyon uyarısı, çekiş kaybı, rejenerasyon sorunları.",
        "h1": "DPF, EGR ve AdBlue Sistemleri",
        "giris": "Yeni nesil dizel ticari araçlarda emisyon sistemleri performansı doğrudan etkiler. Uyarı lambalarını ve çekiş kaybını göz ardı etmeyin.",
        "bolumler": [
            ("DPF (partikül filtresi) neden dolar?", "DPF, egzozdaki is partiküllerini tutar ve belirli koşullarda bunları yakarak kendini temizler (rejenerasyon). Kısa mesafe şehir içi kullanım, rejenerasyonun yarıda kalması, yanlış yağ kullanımı, enjektör ya da turbo sorunları DPF'nin normalden çabuk dolmasına neden olabilir. DPF dolduğunda araç çekişten düşer, uyarı lambası yanar ve motor emniyet moduna geçebilir."),
            ("EGR valfi", "EGR, egzoz gazının bir kısmını yeniden emişe göndererek emisyonu düşürür. Zamanla kurum bağlayan EGR valfi takılı kalabilir; bu da çekiş kaybı, siyah duman, rölantide düzensizlik ve arıza lambasıyla kendini gösterir. EGR'nin temizlenmesi ya da değiştirilmesi gerekip gerekmediğini kontrol sonrası belirliyoruz."),
            ("AdBlue sistemi", "AdBlue kullanan sürümlerde depo, pompa, enjektör, ısıtıcı ve NOx sensörleri bir bütün olarak çalışır. AdBlue sisteminde arıza olduğunda gösterge panelinde 'kalan çalıştırma sayısı' ya da kilometre uyarısı çıkabilir ve uyarı dikkate alınmazsa araç bir süre sonra yeniden çalıştırılamayabilir. Bu uyarıyı gördüğünüzde vakit kaybetmeden kontrol ettirin."),
            ("Yasal ve kalıcı çözüm", "Emisyon sistemlerinde amacımız sistemi kapatmak değil, arızanın gerçek nedenini bulup sistemi düzgün çalışır hale getirmek. Bu hem aracınızın muayeneden sorunsuz geçmesi hem de motorun sağlıklı çalışması için doğru yaklaşımdır."),
        ],
        "sss": [
            ("DPF temizlenebilir mi?", "DPF'nin doluluk durumuna ve hasar olup olmadığına göre temizlik ya da değişim seçenekleri değerlendirilir. Kontrol sonrası size seçenekleri anlatıyoruz."),
            ("AdBlue uyarısı yanıyor, ne yapmalıyım?", "Önce AdBlue seviyesini kontrol edin. Seviye doluysa ve uyarı devam ediyorsa sistemde arıza olabilir; vakit kaybetmeden arayın."),
            ("DPF iptali yapıyor musunuz?", "Hayır. Emisyon sistemini kapatmak yerine arızanın nedenini bulup sistemi çalışır hale getiriyoruz."),
        ],
    },
    "fren-yuruyen-aksam": {
        "title": "Ducato, Boxer, Jumper Fren ve Yürüyen Aksam Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper fren balata, disk, amortisör, rotil, salıncak ve ön takım onarımı.",
        "h1": "Fren ve Yürüyen Aksam",
        "giris": "Yük taşıyan büyük ticari araçlarda fren ve yürüyen aksam güvenliğin temelidir. Ses, titreme ya da çekme fark ettiğinizde kontrol ettirin.",
        "bolumler": [
            ("Fren sistemi", "Yüklü ve ağır araçlarda balata ve diskler binek araçlara göre daha hızlı aşınır. Frende gıcırtı, pedalda titreme, aracın bir tarafa çekmesi, pedalın derine gitmesi ya da fren uyarı lambası, fren sisteminin kontrol edilmesi gerektiğini gösterir. Balata, disk, kaliper, fren hortumları, fren hidroliği ve el freni sistemini birlikte değerlendiriyoruz."),
            ("Ön takım ve süspansiyon", "Rotil, rot başı, salıncak burçları, viraj demiri lastikleri ve amortisörler; yol tutuşu ve lastik ömrü üzerinde doğrudan etkilidir. Çukurdan geçerken gelen tıkırtı, direksiyonda boşluk, aracın yolda 'yüzmesi' ya da lastiklerde düzensiz aşınma bu parçalarda sorun olduğuna işaret edebilir."),
            ("Arka aks ve makaslar", "Kamyonet ve panelvan versiyonlarda arka makaslar ve arka süspansiyon, taşınan yükü doğrudan karşılar. Aracın arkasının çökmesi, yük altında sürtünme sesi ya da yük dağılımında dengesizlik fark ederseniz makas ve arka süspansiyonun kontrol edilmesi gerekir."),
            ("Lastik ve rot balans", "Yürüyen aksam onarımından sonra rot ayarı ve balans kontrolü, lastiklerin düzgün aşınması ve aracın yolda doğru gitmesi için önemlidir. Lastiklerin yük endeksi ve basıncının taşınan yüke uygun olması da güvenli sürüşün bir parçasıdır."),
        ],
        "sss": [
            ("Fren balatası ne sıklıkla değişir?", "Kullanım şekline ve yüke göre çok değişir. Bakımlarda balata kalınlığını ölçerek size bilgi veriyoruz."),
            ("Direksiyonda titreme neden olur?", "Fren diski, balans, rot ya da ön takım parçalarından kaynaklanabilir; kontrol sonrası nedenini söylüyoruz."),
            ("Arka makas değişimi yapıyor musunuz?", "Makasın durumunu kontrol edip onarım ya da değişim gerekip gerekmediğini birlikte değerlendiriyoruz."),
        ],
    },
    "elektrik-ariza": {
        "title": "Ducato, Boxer, Jumper Elektrik Arızaları Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper elektrik ve elektronik arızaları: marş, şarj, akü, sensörler, arıza lambaları, cihazla arıza tespiti.",
        "h1": "Elektrik ve Elektronik Arızalar",
        "giris": "Çalışmayan marş, şarj etmeyen alternatör, yanan arıza lambaları ya da devre dışı kalan donanımlar; elektrik arızalarını cihazla tespit edip onarıyoruz.",
        "bolumler": [
            ("Arıza tespit cihazıyla kontrol", "Modern ticari araçlarda motor, fren, şanzıman, klima ve gövde elektroniği birbirine bağlı kontrol üniteleriyle çalışır. Arıza tespit cihazıyla bu ünitelerdeki hata kodlarını ve canlı verileri okuyarak sorunun hangi devrede olduğunu buluyoruz. Ancak hata kodu tek başına parça değişimi için yeterli değildir; kodu ölçüm ve kontrollerle doğruluyoruz."),
            ("Marş ve şarj sistemi", "Sabah zor çalışma, marşın tık sesi verip dönmemesi, akünün sık bitmesi ya da göstergede akü lambası yanması; akü, marş motoru, alternatör veya kablo bağlantılarından kaynaklanabilir. Akü testi ve şarj voltajı ölçümleriyle sorunu netleştiriyoruz."),
            ("Sensör ve kızdırma sistemi", "Dizel motorlarda kızdırma bujileri ve kontrol rölesi, özellikle soğuk havalarda ilk çalıştırma için kritiktir. Krank, kam, basınç, sıcaklık ve debimetre sensörlerindeki arızalar da çekiş kaybı ve çalışmama gibi sorunlara yol açabilir."),
            ("Aydınlatma ve ek donanımlar", "Far, stop, sinyal, cam kaldırma, kapı kilitleri ve kasa aydınlatması gibi donanımlardaki arızalar; sigorta, röle, kablo ve soket kontrolleriyle bulunur. Karavan ya da ek donanımlı araçlarda sonradan yapılan elektrik tesisatı ayrıca kontrol edilir."),
        ],
        "sss": [
            ("Arıza lambası için cihaz bağlıyor musunuz?", "Evet. Hata kodlarını okuyup ölçümlerle doğrulayarak arızayı tespit ediyoruz."),
            ("Akü sürekli bitiyor, neden?", "Akünün ömrü, şarj sistemi ya da araç kapalıyken akım çeken bir devre neden olabilir; ölçümle tespit ediyoruz."),
            ("Araç hiç çalışmıyor, gelebilir misiniz?", "Bizi arayın; yol yardım sayfamızdaki gibi durumu değerlendirip en uygun çözümü planlayalım."),
        ],
    },
    "yol-yardim": {
        "title": "Ducato, Boxer, Jumper Yol Yardım Ankara | Ankara Oto Tamircisi",
        "desc": "Ankara'da Fiat Ducato, Peugeot Boxer ve Citroën Jumper yol yardım: yolda kaldıysanız arayın, durumu değerlendirip yerinde ya da atölyede çözüm üretelim.",
        "h1": "Ducato, Boxer ve Jumper için Yol Yardım",
        "giris": "Ducato, Boxer ya da Jumper'ınız yolda kaldıysa arayın. Belirtileri dinleyelim, aracın yerinde çalıştırılıp çalıştırılamayacağını ya da atölyeye getirilmesi gerekip gerekmediğini birlikte belirleyelim.",
        "bolumler": [
            ("Yolda kaldığınızda ilk yapmanız gerekenler", "Önce güvenliğinizi sağlayın: aracı mümkünse yol kenarına çekin, dörtlüleri yakın ve reflektörü trafiğin geldiği yöne doğru yeterli mesafeye koyun. Ana yollarda aracın içinde beklemek yerine bariyerin arkasında ya da güvenli bir noktada bekleyin. Ardından bizi arayıp aracın modelini, belirtileri ve bulunduğunuz yeri anlatın."),
            ("Telefonda neleri soruyoruz?", "Aracın Ducato, Boxer ya da Jumper olduğunu, yaklaşık model yılını, motorun çalışıp çalışmadığını, gösterge panelinde yanan uyarıları ve sorunun nasıl başladığını soruyoruz. Bu bilgilerle sorunun yerinde çözülüp çözülemeyeceğini ya da aracın atölyeye getirilmesi gerekip gerekmediğini değerlendiriyoruz."),
            ("Yerinde mi, atölyede mi?", "Bazı arızalar yerinde müdahaleyle giderilebilir; bazıları ise kaldırıcı, özel ekipman ve parça gerektirdiği için atölyede yapılmalıdır. Aracın atölyeye getirilmesi gerekiyorsa çekici ile taşınmasını planlıyoruz. Amacımız aracınızı en kısa sürede güvenli şekilde yeniden yola çıkarmak."),
            ("Neden yalnızca bu üç model?", f"{UC} aynı platformu ve büyük ölçüde ortak mekanik aksamı paylaşır. Yalnızca bu araçlara odaklanmak, sık karşılaşılan arızaları daha hızlı tanımamızı ve doğru çözümü daha çabuk üretmemizi sağlıyor."),
        ],
        "sss": [
            ("Yol yardım hangi araçlar için?", f"Yalnızca {UC} için yol yardım veriyoruz."),
            ("Aracı atölyeye nasıl getiririz?", "Araç yürümüyorsa çekici ile atölyeye getirilmesini planlıyoruz; çağrı sırasında konuşuyoruz."),
            ("Yol yardım ücreti ne kadar?", "Konuma, arızaya ve yapılacak işleme göre değişir; telefonda bilgileri aldıktan sonra konuşuyoruz."),
        ],
    },
}

ORTAK = [
    ("Neden yalnızca Ducato, Boxer ve Jumper?", f"{UC} aynı platformu ve büyük ölçüde ortak mekanik aksamı paylaşan kardeş araçlardır. Yalnızca bu üç modele odaklanmak; sık karşılaşılan arızaları daha hızlı tanımamızı, doğru parçayı daha çabuk bulmamızı ve aracınızı daha kısa sürede yeniden işe döndürmemizi sağlıyor."),
    ("Randevu ve bilgi", "Aracınızın modelini, yaklaşık model yılını, kilometresini ve yaşadığınız sorunu telefonda ya da WhatsApp'tan iletin. Mümkünse gösterge panelindeki uyarıların fotoğrafını gönderin. Buna göre randevu planlıyor, aracın durumuna göre yapılacak işlemleri ve maliyeti baştan konuşuyoruz. Yetkili servis değiliz; Ducato, Boxer ve Jumper'a odaklanan bağımsız bir oto tamir atölyesiyiz."),
]

ORTAK.append(("Ticari aracınız işinizin bir parçası", "Ducato, Boxer ve Jumper çoğu zaman bir işletmenin, bir servisin ya da bir esnafın ekmek kapısıdır. Araç durduğunda teslimatlar gecikir, servis güzergâhları aksar. Bu yüzden arızayı doğru tespit etmeye, yapılacak işlemleri net konuşmaya ve aracınızı mümkün olan en kısa sürede güvenle yeniden işe döndürmeye odaklanıyoruz. Küçük belirtileri erken kontrol ettirmek de bu sürenin kısa kalmasının en etkili yolu."))

ANA_SSS = [
    ("Hangi araçlara bakıyorsunuz?", f"Yalnızca {UC} için tamir, bakım ve yol yardım hizmeti veriyoruz."),
    ("Yetkili servis misiniz?", "Hayır. Bu üç modele odaklanan bağımsız bir oto tamir atölyesiyiz."),
    ("Panelvan, minibüs ve kamyonet versiyonlarına bakıyor musunuz?", "Evet. Bu üç modelin panelvan, minibüs, kamyonet ve karavan altyapılı versiyonlarına bakıyoruz."),
    ("Yolda kaldım, ne yapmalıyım?", "Güvenliğinizi sağladıktan sonra bizi arayın; belirtileri dinleyip yerinde ya da atölyede çözüm planlayalım."),
    ("Fiyat bilgisi alabilir miyim?", "Aracın durumu ve yapılacak işlem netleştikten sonra maliyeti baştan konuşuyoruz."),
]
