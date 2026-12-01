import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from addpost import *

F1=[
 ('Tekstil fabrikalarında LOTO neden önemlidir?','Dokuma, örme, boyahane ve konfeksiyon makinelerinde silindirler, merdaneler, iğne yatakları ve kayış-kasnak sistemleri yüksek hızda döner. İplik kopması, sıkışma veya temizlik sırasında makinenin beklenmedik çalışması kapılma ve ezilme kazalarına yol açabilir. Bu nedenle bakım ve müdahale işlerinde enerji kaynakları izole edilip kilitlenmelidir.'),
 ('İplik kopmasında makineyi durdurmak yeterli mi?','Operatörün makinenin normal kullanımı kapsamında, koruyucular yerindeyken yaptığı kısa ve rutin işlerde üreticinin öngördüğü durdurma yöntemleri kullanılabilir. Ancak koruyucuların açılması, makinenin içine el sokulması, sıkışmanın giderilmesi veya bakım gibi işlerde LOTO uygulanmalıdır.'),
 ('Boyahanede hangi enerji kaynakları kilitlenir?','Boya makinelerinde elektrik beslemesinin yanı sıra buhar, sıcak su, kimyasal dozaj ve basınçlı hava hatları bulunur. Kazan ve makineye müdahale öncesinde bu hatların vanaları kapatılıp kilitlenmeli, basınç tahliye edilmeli ve sıcaklığın düşmesi beklenmelidir.'),
 ('Tekstilde en sık kullanılan LOTO ürünleri nelerdir?','Makine ana şalterleri için şalter kilitleme ekipmanları, buhar ve su hatları için vana kilitleri, basınçlı hava için pnömatik bağlantı kilitleri, kişisel emniyet asma kilitleri, çoklayıcılar ve uyarı etiketleri en sık kullanılan ürünlerdir.'),
 ('Çok sayıda makine olan salonlarda LOTO nasıl düzenlenir?','Her makine için izolasyon noktaları etiketlenmeli ve makineye özel prosedür hazırlanmalıdır. Kilitlerin ve etiketlerin bulunduğu bir EKED istasyonu salon girişine konulursa ekipmana erişim kolaylaşır ve kilitleme alışkanlığı artar.'),
]
B1=f'''
<p>Türkiye’nin en büyük sanayi kollarından biri olan <b>tekstil sektöründe</b> iplik, dokuma, örme, boyahane, apre ve konfeksiyon bölümlerinde yüzlerce makine aynı anda çalışır. Bu makinelerde silindirler, merdaneler ve kayış-kasnak sistemleri yüksek hızda döner. Sıkışan kumaşı çıkarmak, iplik bağlamak, temizlik veya bakım yapmak için makineye müdahale edilirken makinenin beklenmedik şekilde çalışması ciddi kapılma kazalarına yol açabilir. Bu yazıda <b>tekstil fabrikalarında LOTO (EKED)</b> uygulamasını özetliyoruz.</p>

<h2>Tekstil Makinelerinde Enerji Kaynakları</h2>
{table(['Bölüm','Enerji kaynakları','Başlıca risk','Kontrol'],[
 ['İplik ve bobin','Elektrik, basınçlı hava','Dönen iş milleri, kapılma','<a href="/salter-kilitleme-ekipmanlari">Şalter kilidi</a> + hava hattı kilidi'],
 ['Dokuma ve örme','Elektrik, basınçlı hava (hava jetli tezgâh)','İğne yatağı, tarak, merdane','Ana şalter ve <a href="/pnomatik-baglanti-kilitleme-ekipmanlari">pnömatik kilit</a>'],
 ['Boyahane','Elektrik, buhar, sıcak su, kimyasal','Haşlanma, kimyasal temas, basınç','<a href="/vana-kilitleme-ekipmanlari">Vana kilidi</a> + tahliye + soğuma'],
 ['Apre ve ramöz','Elektrik, buhar, termik yağ, gaz brülörü','Sıcak yüzey, zincir ve merdaneler','Şalter + yakıt ve buhar vanası kilidi'],
 ['Konfeksiyon','Elektrik (dikiş ve kesim makineleri)','İğne, kesici bıçak','Fiş kilidi veya şalter kilidi'],
])}

<h2>Adım Adım Tekstil Makinesi LOTO</h2>
<ol>
<li><b>Hazırlık:</b> Makineye özel prosedürde tüm enerji kaynakları ve izolasyon noktaları belirlenir. Bkz. <a href="/post/loto-proseduru-ornegi">LOTO prosedürü örneği</a>.</li>
<li><b>Bilgilendirme ve durdurma:</b> Operatör ve vardiya sorumlusu bilgilendirilir; makine normal şekilde durdurulur ve dönen parçaların tamamen durması beklenir.</li>
<li><b>Elektrik izolasyonu:</b> Makine ana şalteri kapatılıp kişisel kilitle kilitlenir. Fişli makinelerde fiş çekilip <a href="/post/fis-kilidi-elektrik-ve-pnomatik-fis-kilitleme">fiş kilidiyle</a> kilitlenir.</li>
<li><b>Basınçlı hava:</b> Hava jetli tezgâhlarda ve pnömatik sistemlerde hava beslemesi kapatılıp kilitlenir, hattaki basınç tahliye edilir. Bkz. <a href="/post/pnomatik-ve-hidrolik-sistemlerde-loto">pnömatik sistemlerde LOTO</a>.</li>
<li><b>Buhar, su ve kimyasal hatlar:</b> Boyahane ve apre makinelerinde ilgili vanalar kapatılıp kilitlenir, basınç tahliye edilir ve makinenin soğuması beklenir. Bkz. <a href="/post/buhar-kazani-ve-buhar-hatlarinda-loto">buhar hatlarında LOTO</a>.</li>
<li><b>Kilit ve etiket:</b> Her çalışan kendi kilidini takar; birden fazla kişi varsa <a href="/coklandiricilar">çoklayıcı</a> kullanılır. Kilitlere <a href="/eked-uyari-etiketleri">uyarı etiketi</a> asılır.</li>
<li><b>Doğrulama:</b> Makine çalıştırılmayı denenir; hiçbir parça hareket etmemelidir. Bkz. <a href="/post/dene-eked-test-adimi">Dene: test adımı</a>.</li>
<li><b>Devreye alma:</b> İş bitince koruyucular takılır, alan temizlenir, herkes kendi kilidini çıkarır ve makine kontrollü şekilde çalıştırılır.</li>
</ol>

<h2>Sık Yapılan Hatalar</h2>
<ul>
<li>Sıkışan kumaşı makine çalışırken veya sadece duraklatılmışken çıkarmak</li>
<li>Koruyucu kapakları açıp emniyet şalterini köprülemek</li>
<li>Boya makinesinin kapağını basınç ve sıcaklık düşmeden açmak</li>
<li>Hava jetli tezgâhta sadece elektriği kesip havayı unutmak</li>
<li>Kilitleri makineden uzakta, kilitli bir dolapta tutmak</li>
</ul>

<h2>Önerilen Setler</h2>
{table(['Kod','Set','İçerik'],set_rows(['LS-X07UN','LS-PS02S','LS-X02C']))}
<p>Kilitleri makinelere yakın tutmak için <a href="/eked-istasyon-modelleri">EKED istasyonlarına</a> göz atabilirsiniz. Benzer uygulamalar için <a href="/post/paketleme-ve-ambalaj-makinelerinde-loto">paketleme makinelerinde LOTO</a> ve <a href="/post/konveyor-bakiminda-loto-nasil-uygulanir">konveyör bakımında LOTO</a> yazılarımıza bakabilirsiniz. Ürünleri <a href="/teklif-sepeti">teklif sepetine</a> ekleyerek fiyat isteyebilirsiniz. Tüm ürünler {PIL} sayfamızda.</p>
'''

F2=[
 ('Hastanelerde LOTO neden önemlidir?','Hastanelerde elektrik, medikal gaz, buhar, su ve HVAC sistemleri 7/24 çalışır ve çoğu yedekli veya otomatik devreye giren yapıdadır. Teknik servis bakım yaparken bir sistemin otomatik devreye girmesi hem çalışan hem hasta güvenliğini tehlikeye atabilir. LOTO, bakım sırasında enerji ve akışkanların kontrol altında tutulmasını sağlar.'),
 ('Hastanede jeneratör ve UPS bakımında nelere dikkat edilmeli?','Şebeke kesintisinde jeneratörün otomatik devreye girmesi engellenmeli, çıkış şalterleri kilitlenmeli ve UPS’in akü ile bypass beslemeleri ayrı ayrı izole edilmelidir. Kritik yüklerin bakım süresince nasıl besleneceği önceden planlanmalıdır.'),
 ('Medikal gaz hatlarında LOTO nasıl uygulanır?','Bakım yapılacak bölümün zon vanaları kapatılıp kilitlenir ve etiketlenir. Ancak medikal gaz kesintisi doğrudan hasta güvenliğini etkilediği için işlem; hastane teknik müdürlüğü, ilgili klinik birimler ve medikal gaz sorumlusu ile birlikte, yazılı izin ve alternatif besleme planıyla yapılmalıdır.'),
 ('Sterilizasyon (otoklav) cihazlarında LOTO gerekir mi?','Evet. Otoklavlar elektrik, buhar ve basınç içerir. Bakım öncesinde elektrik beslemesi kilitlenmeli, buhar ve su vanaları kapatılıp kilitlenmeli, basınç tahliye edilmeli ve cihazın soğuması beklenmelidir.'),
 ('Hastane teknik servisleri için hangi LOTO ürünleri gerekir?','Pano ve şalterler için şalter kilitleri, buhar ve su hatları için vana kilitleri, cihaz fişleri için fiş kilidi, kişisel emniyet asma kilitleri, grup kilitleme kutusu ve uyarı etiketleri temel ekipmanlardır.'),
]
B2=f'''
<p><b>Hastaneler</b>, kesintisiz çalışması gereken binaların başında gelir. Elektrik dağıtımı, jeneratörler, UPS’ler, medikal gaz sistemleri, buhar kazanları, sterilizasyon üniteleri, HVAC ve asansörler aynı anda ve çoğu zaman yedekli olarak çalışır. Hastane teknik servisinin yaptığı bakım işlerinde iki güvenlik birlikte düşünülmelidir: <b>bakım yapan teknisyenin güvenliği</b> ve <b>hastaların kesintisiz hizmet alması</b>. Bu yazıda hastane teknik servislerinde LOTO uygulamasını ele alıyoruz.</p>

<h2>Hastanede Enerji Kaynakları ve Riskler</h2>
{table(['Sistem','Enerji','Risk','Kontrol'],[
 ['Elektrik dağıtımı','Şebeke, jeneratör, UPS','Geri besleme, otomatik devreye girme','<a href="/salter-kilitleme-ekipmanlari">Şalter kilidi</a>, tüm beslemelerin izolasyonu'],
 ['Medikal gaz','Oksijen, tıbbi hava, vakum','Hasta beslemesinin kesilmesi, basınç','Zon vanası kilidi, yazılı izin, alternatif besleme'],
 ['Buhar ve sıcak su','Kazan, sterilizasyon, mutfak, çamaşırhane','Haşlanma, basınç','<a href="/vana-kilitleme-ekipmanlari">Vana kilidi</a> + tahliye'],
 ['HVAC','Klima santrali, chiller, fanlar','Otomatik çalışma, kapılma','Şalter kilidi, BMS’ten bakım moduna alma'],
 ['Tıbbi ve teknik cihazlar','Elektrik, buhar, basınç','Ani çalışma, yanık','Fiş kilidi veya şalter kilidi'],
])}

<h2>Adım Adım Hastane Teknik Servisi LOTO</h2>
<ol>
<li><b>Planlama ve izin:</b> İş için yazılı çalışma izni düzenlenir; etkilenecek birimler (klinikler, ameliyathane, yoğun bakım) önceden belirlenip bilgilendirilir. Bkz. <a href="/calisma-izni-ve-kilitleme-proseduru">çalışma izni ve kilitleme prosedürü</a>.</li>
<li><b>Alternatif besleme:</b> Kritik yükler için yedek besleme veya geçici çözüm hazırlanır.</li>
<li><b>Tüm kaynakları belirleme:</b> Şebeke, jeneratör ve UPS beslemeleri ayrı ayrı listelenir. Bkz. <a href="/post/jenerator-ve-ups-bakiminda-loto">jeneratör ve UPS bakımında LOTO</a>.</li>
<li><b>İzolasyon ve kilitleme:</b> Şalterler kapatılıp kilitlenir, vanalar kapatılıp kilitlenir. Çok noktalı işlerde anahtarlar <a href="/post/loto-kilit-kutusu-nasil-kullanilir">grup kilitleme kutusunda</a> toplanır.</li>
<li><b>Etiketleme:</b> Hastane personelinin anlayacağı açıklıkta <a href="/eked-uyari-etiketleri">uyarı etiketleri</a> asılır; teknisyenin adı ve iletişim bilgisi yazılır.</li>
<li><b>Doğrulama:</b> Enerjisizlik ve basınçsızlık uygun ölçümle doğrulanır.</li>
<li><b>Bakım ve devreye alma:</b> İş bitince alan kontrol edilir, kilitler sahipleri tarafından çıkarılır, sistem kontrollü şekilde devreye alınır ve ilgili birimlere bilgi verilir.</li>
</ol>

<h2>Hastanelere Özgü Dikkat Edilecekler</h2>
<ul>
<li>Medikal gaz ve kritik elektrik devrelerinde kesinti, klinik sorumlularla birlikte planlanmalıdır.</li>
<li>Dış servis firmaları (asansör, medikal cihaz, HVAC) hastanenin LOTO kurallarına uymalıdır. Bkz. <a href="/post/taseron-yuklenici-firmalarda-loto-uygulamasi">taşeron firmalarda LOTO</a>.</li>
<li>Vardiyalı çalışan teknik servislerde kilit devri yazılı yapılmalıdır. Bkz. <a href="/post/vardiya-degisiminde-loto-devri">vardiya değişiminde LOTO devri</a>.</li>
</ul>

<h2>Önerilen Setler</h2>
{table(['Kod','Set','İçerik'],set_rows(['LS-8812S','LS-EK-S1100VV','LS-VN-02']))}
<p>Benzer uygulamalar için <a href="/post/hvac-chiller-ve-klima-santrali-bakiminda-loto">HVAC bakımında LOTO</a>, <a href="/post/asansor-bakiminda-loto">asansör bakımında LOTO</a> ve <a href="/post/elektrik-panosu-bakiminda-loto">elektrik panosu bakımında LOTO</a> yazılarımıza göz atabilirsiniz. Ekibinize özel eğitim için <a href="/egitim-ve-danismanlik">eğitim ve danışmanlık</a> sayfamızı ziyaret edin. Ürünleri <a href="/teklif-sepeti">teklif sepetine</a> ekleyerek fiyat isteyebilirsiniz. Tüm ürünler {PIL} sayfamızda.</p>
'''

P=[
 dict(slug='hastanelerde-loto-teknik-servis', date='2026-12-01T09:10:00.000Z',
      title='Hastanelerde LOTO: Teknik Servis Bakımında Enerji İzolasyonu ve Kilitleme',
      seo_title='Hastanelerde LOTO: Teknik Servis ve Bakım Güvenliği | Locksan Safety',
      desc='Hastane teknik servislerinde LOTO (EKED) nasıl uygulanır? Jeneratör ve UPS, medikal gaz, buhar, sterilizasyon ve HVAC bakımında kilitleme; kritik yük planlaması, adımlar ve ürünler.',
      faq=F2, body=B2, cover_lines=['Hastanelerde','LOTO ve Teknik','Servis'], letter='HST', lab='HASTANE', step='Uygulama Rehberi'),
 dict(slug='tekstil-sektorunde-loto', date='2026-12-01T09:00:00.000Z',
      title='Tekstil Sektöründe LOTO: Dokuma, Örme ve Boyahane Makinelerinde Kilitleme',
      seo_title='Tekstil Sektöründe LOTO ve İş Güvenliği | Locksan Safety',
      desc='Tekstil fabrikalarında LOTO (EKED) nasıl uygulanır? Dokuma, örme, boyahane ve apre makinelerinde elektrik, basınçlı hava ve buhar kilitleme; sık yapılan hatalar ve önerilen setler.',
      faq=F1, body=B1, cover_lines=['Tekstil','Sektöründe','LOTO'], letter='TEKS', lab='TEKSTİL', step='Sektör Rehberi'),
]
publish(P)
print('ok')
