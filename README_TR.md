# Zaman Makinesi – Android + OpenAI backend MVP

Üretici künyesi (kullanıcının talebiyle): **Uzm. Psk. Murat VURGUN**.
Bu ibare, talep edilen uygulama metnidir; kişinin kimliği, unvanı veya bu projeyi gerçekten onayladığı bağımsız olarak doğrulanmış değildir. Yayın öncesi yazılı yetki/onay alın.

## Neler var?
- Android Kotlin + Jetpack Compose arayüzü.
- Yıl/yaş/karakter seçimi.
- OpenAI Responses API'ye bağlanan sunucu sohbeti.
- Cihazda yerel anı defteri; her sohbette bağlam olarak sunucuya gönderilir.
- Android konuşmayı metne çevirme ve metni seslendirme (cihaz hizmetleri destekliyorsa).
- Backend için Dockerfile ve Render tanımı.
- GitHub Actions ile APK derleme workflow'u.

## Önemli: Tamamlanmamış üretim işleri
Bu bir çalıştırılabilir kaynak paketidir; bu ortamda APK derlenmedi ve gerçek API bağlantısı test edilmedi. Backend'i deploy edip URL'yi Android build'e vermeden AI sohbeti çalışmaz.
Bu MVP'de kullanıcı hesabı/kimlik doğrulama, bulutlar arası senkronizasyon, şifreli bulut anı deposu, ödeme, kötüye kullanım/çocuk güvenliği moderasyonu ve iOS uygulaması yoktur. Yerel anılar uygulama verisi olarak cihazda tutulur; silme/cihaz kaybı durumlarını kullanıcıya açıkça anlatın.
Mobil uygulamaya OpenAI API anahtarı kesinlikle koymayın. Anahtar yalnızca backend ortam değişkeninde tutulur. API anahtarları gizli tutulmalı, istemci uygulamalarına gömülmemelidir.

## 1. OpenAI API anahtarı
1. OpenAI Platform hesabında bir proje ve proje API anahtarı oluşturun.
2. `backend/.env.example` dosyasını `.env` olarak kopyalayın.
3. `OPENAI_API_KEY` alanına anahtarı yazın. `.env` dosyasını GitHub'a yüklemeyin.
4. Model varsayılanı `gpt-6.2-astra`; projenizde erişiminiz olan bir model adıyla `OPENAI_MODEL` değerini güncelleyebilirsiniz.
5. API kullanımı ChatGPT aboneliğinden ayrı ücretlendirilebilir. Limit/bütçe ayarlayın.

## 2. Backend'i Render ile yayınlama
1. ZIP'i açıp bir GitHub deposuna yükleyin.
2. Render hesabında New > Blueprint seçip depoyu bağlayın; kökteki `render.yaml` dosyasını kullanın.
3. Render servisinin Environment bölümüne `OPENAI_API_KEY` ekleyin.
4. Deploy tamamlanınca `https://...onrender.com/health` adresini açın. `aiConfigured:true` görmelisiniz.
5. Backend URL'nizi not edin. Örnek: `https://zaman-makinesi-api.onrender.com`.
6. Üretimden önce CORS, hız limiti, kimlik doğrulama, kullanıcı bazlı kota ve loglarda kişisel veri tutmama ayarlarını ekleyin. Bu örnek backend henüz herkese açık üretim için yeterince korunmuş değildir.

## 3. Android APK oluşturma – Android Studio
1. Android Studio (güncel kararlı sürüm) ve JDK 17 kurun.
2. Proje klasörünü Android Studio ile açın, Gradle sync tamamlanmasını bekleyin.
3. `gradle.properties` dosyasına şu satırı ekleyin:
   `ZM_API_BASE_URL=https://SENIN-BACKEND-URL.onrender.com`
   (Gerçek URL ile değiştirin; `https://` kullanın.)
4. Build > Build Bundle(s) / APK(s) > Build APK(s) seçin.
5. APK: `app/build/outputs/apk/debug/app-debug.apk`

Komut satırı:
`gradle assembleDebug -PZM_API_BASE_URL=https://SENIN-BACKEND-URL.onrender.com`

## 4. GitHub üzerinden bulutta APK derleme
1. ZIP'i GitHub deposuna yükleyin.
2. GitHub deposunda Settings > Secrets and variables > Actions > Variables bölümünde `ZM_API_BASE_URL` adlı variable oluşturup backend URL'nizi yazın.
3. Actions sekmesinde `Build Android APK` workflow'unu çalıştırın.
4. `zaman-makinesi-debug-apk` artifact dosyasını indirin.

## 5. APK'yı telefona kurma
APK dosyasını Android telefona aktarın, dosyayı açın ve Android'in istediği durumda bu kaynaktan uygulama yükleme iznini verin. Yalnızca kendi derlediğiniz/güvendiğiniz APK'yı yükleyin. Play Store yayını için ayrıca imzalı release APK/AAB ve Play Console süreci gerekir.

## 6. iPhone
Bu ZIP Android projesidir. iOS için Flutter veya ayrı bir SwiftUI uygulaması ve Apple Developer hesabı ile ayrı build gerekir; APK iPhone'a kurulamaz.

## Gizlilik ve güvenlik kontrol listesi
- Gerçek kullanıcı verileri için aydınlatma, açık rıza/uygun hukuki dayanak, veri saklama/silme ve destek süreçleri hazırlayın.
- Çocuk kullanıcılar için ülkeye göre yaş, ebeveyn onayı ve çocuk güvenliği yükümlülüklerini uzmanla doğrulayın. Bu örnek çocuklar için yayınlanmaya hazır değildir.
- Kullanıcıya sohbetin yapay zekâ ile yapıldığını ve geçmiş karakterinin kurgusal olduğunu açıkça gösterin.
- Başka kişilerin fotoğrafı/sesi/özel bilgisi için izin alın.
- API anahtarını mobil uygulamaya, Git deposuna veya APK'ya koymayın.
- Üretim öncesi güvenlik testi, gizlilik politikası, kullanım koşulları ve mağaza incelemesi yapın.
