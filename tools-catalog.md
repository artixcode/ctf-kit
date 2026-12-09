# Каталог инструментов CTF

Собранная база: проверенные ссылки из [Kseen715/ctf](https://github.com/Kseen715/ctf) + добавленные категории **Web**, **Reverse**, **Pwn**, **Crypto (Math)**, **Forensics** и **Обучающие площадки**.

---

## Обучающие площадки (подготовка перед олимпиадой)

- [CyLab Security Academy (picoCTF)](https://learn.cylabacademy.org/) — бесплатная платформа CMU с 500+ классическими CTF-задачами (Web, Crypto, Rev, Pwn, Forensics) и браузерным Web Shell.
- [TryHackMe](https://tryhackme.com/) — пошаговые интерактивные комнаты с подсказками для быстрого освоения Linux, сетей и базовых утилит.
- [Hack The Box Academy](https://academy.hackthebox.com/) — углублённые технические модули по веб-аудиту, энумерации и системной безопасности.
- [pwn.college](https://pwn.college/) — бесплатный университетский курс от базового Linux до бинарного анализа и реверса.
- [Root-Me](https://www.root-me.org/) — сотни коротких задач по всем классическим категориям CTF.
- [CTFtime](https://ctftime.org/) — календарь соревнований и архив райтапов (полезно искать решения похожих задач прошлых лет).

---

## Web

- [Browser DevTools](https://developer.chrome.com/docs/devtools/) — инспекция DOM, заголовков `Network`, `Cookies`, `LocalStorage` и исходников JS.
- [Burp Suite Community](https://portswigger.net/burp/communitydownload) — локальный HTTP-прокси, история запросов и `Repeater` для ручной проверки API.
- [curl](https://curl.se/) — быстрая проверка HTTP-ответов, заголовков и маршрутов из терминала.
- [ffuf](https://github.com/ffuf/ffuf) — быстрый перебор скрытых директорий, файлов и параметров по словарю.
- [jwt.io](https://jwt.io/) — быстрый декодер структуры JSON Web Token (`header.payload.signature`).
- [Webhook.site](https://webhook.site/) / [RequestBin](https://requestbin.com/) — приёмник входящих HTTP/DNS-коллбэков для отладки асинхронных запросов.
- [CyberChef](https://cyberchef.org/) — быстрая проверка URL/Base64/Hex/HTML-кодировок прямо в браузере.

---

## Crypto

### Декодеры текста и деобфускаторы (из Kseen715/ctf)
- [CyberChef](https://cyberchef.org/) — универсальный комбайн для криптографии и кодировок.
- [dCode.fr](https://www.dcode.fr/en) — определение и декодирование почти всех классических шифров и кодировок.
- [DenCode](https://dencode.com/) — моментальное декодирование строки сразу во многих форматах.
- [BloggerByte Javascript Decode (de4js)](https://de4js.bloggerbyte.net/) — деобфускатор JavaScript.

### Математика, RSA, AES и солверы
- [Factordb](http://factordb.com/) — база известных факторизаций больших чисел `n` для RSA.
- [SageCell](https://sagecell.sagemath.org/) — онлайн-выполнение скриптов SageMath (LLL-решётки, ECC, Coppersmith, конечные поля).
- [RsaCtfTool](https://github.com/RsaCtfTool/RsaCtfTool) — набор готовых математических проверок для слабых параметров RSA.
- [pycryptodome](https://www.pycryptodome.org/) — основная Python-библиотека для AES/RSA/хэшей.
- [z3-solver](https://github.com/Z3Prover/z3) — SMT-солвер для систем уравнений и битовых ограничений.
- [quipqiup](https://www.quipqiup.com/) — быстрый автоматический решатель шифров простой замены.

---

## Reverse Engineering

- [Ghidra](https://ghidra-sre.org/) — бесплатный дизассемблер и декомпилятор (получение C-псевдокода).
- [IDA Free](https://hex-rays.com/ida-free/) — быстрый интерактивный дизассемблер.
- [Binary Ninja Cloud](https://cloud.binary.ninja/) — веб-декомпилятор без локальной установки.
- [Detect It Easy (DIE)](https://github.com/horsicq/Detect-It-Easy) — точное определение компилятора, упаковщика (UPX) и структуры бинаря.
- [jadx-gui](https://github.com/skylot/jadx) — декомпилятор Android `.apk` в читаемый Java-код.
- [AvaloniaILSpy](https://github.com/icsharpcode/AvaloniaILSpy) — декомпилятор C# / `.NET` сборок на Windows/Linux/macOS.
- [pyinstxtractor](https://github.com/extremecoders-re/pyinstxtractor) + [pycdc](https://github.com/zrax/pycdc) — распаковка и декомпиляция `.exe`/`.pyc` на Python.
- [Godbolt Compiler Explorer](https://godbolt.org/) — быстрая проверка, как конкретный C-код компилируется в ассемблер.

---

## Pwn (Binary Exploitation — анализ и отладка)

- [pwntools](https://github.com/Gallopsled/pwntools) — библиотека для работы с ELF, `checksec`, локальными процессами и TCP-сокетами.
- [pwndbg](https://github.com/pwndbg/pwndbg) / [GEF](https://github.com/hugsy/gef) — расширения для GDB, отображающие стек, регистры и карту памяти.
- [ROPgadget](https://github.com/JonathanSalwan/ROPgadget) — поиск инструкций и последовательностей в секции кода бинаря.
- [one_gadget](https://github.com/david942j/one_gadget) — поиск целевых смещений в `libc`.
- [libc.rip](https://libc.rip/) — онлайн-база версий `libc` по известным адресам/смещениям символов.

---

## Forensics

### Базы данных и файлы (из Kseen715/ctf + дополнение)
- [sqlitebrowser](https://github.com/sqlitebrowser/sqlitebrowser) — визуальный браузер баз данных SQLite (не забывай про `*.db-wal`).
- [ExifTool](https://exiftool.org/) — чтение и проверка скрытых метаданных в любых файлах.
- [Binwalk](https://github.com/ReFirmLabs/binwalk) — поиск и извлечение встроенных файловых сигнатур.
- [GitTools / git-dumper](https://github.com/arthaud/git-dumper) — восстановление открытых `.git` каталогов и истории коммитов.

### Сеть и память
- [Wireshark](https://www.wireshark.org/) и `tshark` — анализ сетевых дампов `.pcap` / `.pcapng`.
- [Volatility 3](https://github.com/volatilityfoundation/volatility3) — анализ дампов оперативной памяти (`.dmp`, `.vmem`, `.raw`).
- [Autopsy](https://www.autopsy.com/) — разбор образов дисков, удалённых файлов и артефактов ОС.
- [CyberChef](https://cyberchef.org/) — парсинг извлечённых дампов, декодирование потоков.

---

## Steganography (из Kseen715/ctf + дополнение)

### Аудио
- [FutureBoy Steganographic Decoder](https://futureboy.us/stegano/decinput.html) — простой инструмент для извлечения скрытых данных из изображений и аудио.
- [Audacity](https://www.audacityteam.org/) / [Sonic Visualiser](https://www.sonicvisualiser.org/) — просмотр спектрограммы аудиодорожек.

### Изображения
- [Aperi'Solve](https://aperisolve.com/) — мощный онлайн-комбайн для анализа изображений (`zsteg`, `binwalk`, `exiftool`, битовые плоскости).
- [StegOnline](https://georgeom.net/StegOnline/upload) — побитовый анализ каналов и палитры изображений.
- [FutureBoy Steganographic Decoder](https://futureboy.us/stegano/decinput.html) — декодер скрытых данных из картинок и аудио.
- [IICSF](https://iicsf.com/steganography-online/) — простая онлайн-проверка стеганографии в картинках.
- [iSteg](https://github.com/rafiibrahim8/iSteg) — извлечение скрытых данных из изображений методом LSB.

### Общие
- [Online Binwalk Utility](https://www.unroll.ing/) — онлайн-проверка вложений `binwalk`.
- [zsteg](https://github.com/zed-0xff/zsteg) — быстрый поиск LSB и скрытых данных в PNG и BMP.
- `steghide` / `stegseek` — проверка вложений в JPG/WAV (и перебор пароля при необходимости).

---

## OSINT / GEOINT (полная база из Kseen715/ctf)

### Карты и георазведка
- [Baidu Maps](https://map.baidu.com) — китайские карты.
- [birdhunt](https://birdhunt.huntintel.io/) — поиск твитов рядом по координатам и заданному радиусу.
- [domophoto](https://domophoto.ru/map.php) — фото зданий, их серия и номер (много снимков в РФ и СНГ).
- [f4map](https://demo.f4map.com) — 3D-модели зданий любого города по данным OpenStreetMap.
- [Flickr/map](https://www.flickr.com/map) — карта фотографий с Flickr.
- [Google Earth](https://earth.google.com/web/) — спутник, рельеф и исторические слои снимков.
- [Google Maps](https://www.google.com/maps/) — карты Google и Street View.
- [HINP](https://4pda.to/forum/index.php?showtopic=668768) — просмотр фотографий и сообщений ВКонтакте на карте.
- [instahunt](https://instahunt.huntintel.io/) — отображение фото из Instagram по локации.
- [mattw.io/youtube-geofind](https://mattw.io/youtube-geofind/location) — поиск видео на YouTube по геометке.
- [mindat](https://www.mindat.org/) — карта минералов и месторождений.
- [Open Infrastructure Map](https://openinframap.org/) — карты инфраструктуры (электросети, ЛЭП, солнечная энергия, телеком, нефть и газ).
- [opencellid](https://opencellid.org/) — поиск координат сотовых вышек по MCC, MNC, LAC, CID.
- [pastvu](https://pastvu.com/) — карта архивных фотографий прошлого.
- [SegmentExplorer](https://www.doogal.co.uk/SegmentExplorer) — альтернативная карта активности спортсменов Strava.
- [STRAVA/global-heatmap](https://www.strava.com/maps/global-heatmap) — тепловая карта маршрутов Strava.
- [suncalc](https://www.suncalc.org/) — расчёт траектории солнца и направления теней на карте.
- [udeuschle/panoramas](https://www.udeuschle.de/panoramas/makepanoramas_en.htm) — построение панорамы гор по геометке.
- [WIGLE](https://wigle.net/) — поиск SSID и BSSID Wi-Fi точек по карте.
- [windy](https://www.windy.com/) — карта ветров и погоды.
- [Yandex Maps](https://yandex.ru/maps) — российские карты и панорамы улиц.

### Разведка, реестры и языки
- [whopostedwhat](https://whopostedwhat.com/) — поиск фото в Instagram с фильтром по дате.
- [ꓘamerka GUI](https://github.com/woj-ciech/Kamerka-GUI) — разведка IoT и ICS устройств на карте (на базе Shodan).
- [SOCIETE SAS](https://www.societe.com/) — поиск по юридическим лицам Франции.
- [Draw Chinese](https://www.drawchinese.com/) — рукописный ввод китайских иероглифов мышкой.
- [i2OCR](https://www.i2ocr.com/free-online-chinese-simplified-ocr) — распознавание текста (OCR) для китайского языка.
- [Wayback Machine](https://web.archive.org/) — архив прошлых версий веб-страниц.
- [crt.sh](https://crt.sh/) — поиск поддоменов по публичным сертификатам CT-логов.
