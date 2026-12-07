# 棱镜破壁 · 多语言术语表

游戏专有名词在 16 种语言里的统一译名。改译名时先改这里，再同步 `lang/src/<code>.tsv`，跑 `python3 lang/src/tsv2json.py`。
译法原则：拉丁字母语言保留英文品牌名 *Prism Breaker*；日韩泰用音译；首领名意译；胶囊单字（`cap.N.glyph`）与强化单字（`perk.N.glyph`）是各语言自选的 1–2 字缩写，用在胶囊和强化图标上。

| 术语 | 键 | zh-Hans | zh-Hant | en | ja | ko | ru | es | pt-BR | de | fr | it | pl | tr | vi | th | id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 游戏名 | `title` | 棱镜破壁 | 稜鏡破壁 | Prism Breaker | プリズムブレイカー | 프리즘 브레이커 | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker | Prism Breaker |
| 首领 守门棱镜 | `boss.1.name` | 守门棱镜 | 守門稜鏡 | Gate Prism | 門番プリズム | 문지기 프리즘 | Призма-страж | Prisma Guardián | Prisma Guardião | Torprisma | Prisme Gardien | Prisma Guardiano | Pryzmat Strażnik | Kapı Prizması | Lăng Kính Gác Cổng | ปริซึมเฝ้าประตู | Prisma Penjaga |
| 首领 镜像蜂后 | `boss.2.name` | 镜像蜂后 | 鏡像蜂後 | Mirror Queen | ミラークイーン | 미러 퀸 | Зеркальная королева | Reina Espejo | Rainha Espelho | Spiegelkönigin | Reine Miroir | Regina Specchio | Lustrzana Królowa | Ayna Kraliçe | Nữ Hoàng Gương | ราชินีกระจก | Ratu Cermin |
| 首领 熔核巨像 | `boss.3.name` | 熔核巨像 | 熔核巨像 | Molten Colossus | 溶核の巨像 | 용핵 거상 | Расплавленный колосс | Coloso Fundido | Colosso Fundido | Glutkoloss | Colosse en fusion | Colosso Fuso | Stopiony Kolos | Erimiş Dev | Người Khổng Lồ Nóng Chảy | ยักษ์หลอมเหลว | Kolosus Lebur |
| 首领 终焉棱心 | `boss.4.name` | 终焉棱心 | 終焉稜心 | Prism Heart | 終焉のプリズム核 | 종언의 프리즘 핵 | Сердце призмы | Corazón Prisma | Coração Prisma | Prismenherz | Cœur du Prisme | Cuore del Prisma | Serce Pryzmatu | Prizma Kalbi | Trái Tim Lăng Kính | หัวใจปริซึม | Jantung Prisma |
| 胶囊 加宽 | `cap.0.name` | 加宽 | 加寬 | Wide | ワイド | 확장 | Шире | Ancha | Larga | Breit | Large | Larga | Szersza | Geniş | Rộng | ขยาย | Lebar |
| 胶囊 分裂 | `cap.1.name` | 分裂 | 分裂 | Split | マルチ | 분열 | Мультишар | Multibola | Multibola | Multiball | Multibille | Multipalla | Multipiłka | Çoklu Top | Nhiều bóng | แยกลูก | Multi Bola |
| 胶囊 缓速 | `cap.2.name` | 缓速 | 緩速 | Slow | スロー | 감속 | Медленно | Lenta | Lenta | Langsam | Lent | Lenta | Wolniej | Yavaş | Chậm | ช้าลง | Pelan |
| 胶囊 激光 | `cap.3.name` | 激光 | 雷射 | Laser | レーザー | 레이저 | Лазер | Láser | Laser | Laser | Laser | Laser | Laser | Lazer | Laser | เลเซอร์ | Laser |
| 胶囊 黏附 | `cap.4.name` | 黏附 | 黏附 | Sticky | キャッチ | 접착 | Липучка | Pegajosa | Grudenta | Kleber | Colle | Colla | Klej | Yapışkan | Dính | ดูดติด | Lengket |
| 胶囊 烈焰 | `cap.5.name` | 烈焰 | 烈焰 | Fireball | ファイア | 화염 | Огненный шар | Fuego | Fogo | Feuerball | Feu | Fuoco | Ogień | Ateş | Lửa | ลูกไฟ | Api |
| 胶囊 生命 | `cap.6.name` | 生命 | 生命 | Extra Life | ライフ | 생명 | Жизнь | Vida | Vida | Leben | Vie | Vita | Życie | Can | Mạng | ชีวิต | Nyawa |
| 胶囊 缩短 | `cap.7.name` | 缩短 | 縮短 | Shrink | ショート | 축소 | Уже | Encoger | Encolher | Schrumpfen | Rétrécir | Riduci | Zwężenie | Küçült | Thu nhỏ | หด | Kecil |
| 强化 宽板 | `perk.0.name` | 宽板 | 寬板 | Wide Paddle | ワイドパドル | 넓은 패들 | Широкая ракетка | Pala ancha | Raquete larga | Breiter Schläger | Raquette large | Racchetta larga | Szeroka paletka | Geniş Raket | Vợt rộng | ไม้ตีกว้าง | Papan Lebar |
| 强化 双发 | `perk.1.name` | 双发 | 雙發 | Double Serve | ダブル発射 | 더블 발사 | Двойная подача | Saque doble | Saque duplo | Doppelaufschlag | Double service | Doppia battuta | Podwójny serw | Çift Servis | Phát đôi | เสิร์ฟคู่ | Servis Ganda |
| 强化 重击 | `perk.2.name` | 重击 | 重擊 | Heavy Hit | ヘビーヒット | 강타 | Тяжёлый удар | Golpe pesado | Golpe pesado | Wuchtschlag | Coup puissant | Colpo pesante | Ciężki cios | Ağır Vuruş | Đòn mạnh | ตีหนัก | Pukulan Berat |
| 强化 磁吸 | `perk.3.name` | 磁吸 | 磁吸 | Magnet | マグネット | 자석 | Магнит | Imán | Ímã | Magnet | Aimant | Magnete | Magnes | Mıknatıs | Nam châm | แม่เหล็ก | Magnet |
| 强化 续命 | `perk.4.name` | 续命 | 續命 | Second Wind | 残機アップ | 기사회생 | Второе дыхание | Segundo aliento | Fôlego extra | Zweite Luft | Second souffle | Secondo fiato | Drugi oddech | İkinci Nefes | Hồi sức | ต่อชีวิต | Napas Kedua |
| 强化 激光启动 | `perk.5.name` | 激光启动 | 雷射啟動 | Laser Start | レーザースタート | 레이저 스타트 | Лазерный старт | Láser inicial | Laser inicial | Laserstart | Départ laser | Laser iniziale | Laserowy start | Lazerli Başlangıç | Khởi đầu laser | เลเซอร์ตั้งต้น | Laser Awal |
| 强化 连击护符 | `perk.6.name` | 连击护符 | 連擊護符 | Combo Charm | コンボのお守り | 콤보 부적 | Талисман комбо | Amuleto de combo | Amuleto de combo | Kombo-Talisman | Talisman combo | Amuleto combo | Talizman kombo | Kombo Tılsımı | Bùa combo | เครื่องรางคอมโบ | Jimat Kombo |
| 强化 幸运星 | `perk.7.name` | 幸运星 | 幸運星 | Lucky Star | ラッキースター | 행운의 별 | Счастливая звезда | Estrella de la suerte | Estrela da sorte | Glücksstern | Bonne étoile | Stella fortunata | Szczęśliwa gwiazda | Şans Yıldızı | Sao may mắn | ดาวนำโชค | Bintang Keberuntungan |
| 强化 底线护盾 | `perk.8.name` | 底线护盾 | 底線護盾 | Safety Net | セーフティネット | 안전망 | Страховка | Red de seguridad | Rede de segurança | Sicherheitsnetz | Filet de sécurité | Rete di sicurezza | Siatka | Güvenlik Ağı | Lưới an toàn | ตาข่ายนิรภัย | Jaring Pengaman |
| 强化 烈焰开场 | `perk.9.name` | 烈焰开场 | 烈焰開場 | Fire Start | ファイアスタート | 화염 스타트 | Огненный старт | Fuego inicial | Fogo inicial | Feuerstart | Départ enflammé | Partenza infuocata | Ognisty start | Ateşli Başlangıç | Khởi đầu rực lửa | เปิดด้วยไฟ | Api Awal |
| 强化 稳速 | `perk.10.name` | 稳速 | 穩速 | Steady | スピード安定 | 안정 속도 | Спокойный темп | Calma | Calma | Ruhige Hand | Calme | Calma | Spokój | Sakin Hız | Ổn định | นิ่งสงบ | Tenang |
| 强化 金手指 | `perk.11.name` | 金手指 | 金手指 | Golden Touch | 黄金の指 | 황금 손 | Золотое касание | Toque dorado | Toque de ouro | Goldhand | Main d'or | Tocco d'oro | Złoty dotyk | Altın Dokunuş | Bàn tay vàng | มือทอง | Sentuhan Emas |
| 主题 霓虹 | `theme.0.name` | 霓虹 | 霓虹 | Neon | ネオン | 네온 | Неон | Neón | Neon | Neon | Néon | Neon | Neon | Neon | Neon | นีออน | Neon |
| 主题 深海 | `theme.1.name` | 深海 | 深海 | Deep Sea | 深海 | 심해 | Глубины | Abisal | Mar profundo | Tiefsee | Abysses | Abissi | Głębiny | Derin Deniz | Biển sâu | ใต้สมุทร | Laut Dalam |
| 主题 熔岩 | `theme.2.name` | 熔岩 | 熔岩 | Lava | 溶岩 | 용암 | Лава | Lava | Lava | Lava | Lave | Lava | Lawa | Lav | Dung nham | ลาวา | Lava |
| 主题 极光 | `theme.3.name` | 极光 | 極光 | Aurora | オーロラ | 오로라 | Сияние | Aurora | Aurora | Polarlicht | Aurore | Aurora | Zorza | Kutup Işığı | Cực quang | แสงเหนือ | Aurora |
| 主题 黑金 | `theme.4.name` | 黑金 | 黑金 | Black Gold | ブラックゴールド | 블랙 골드 | Чёрное золото | Oro negro | Ouro negro | Schwarzgold | Or noir | Oro nero | Czarne złoto | Siyah Altın | Vàng đen | ดำทอง | Emas Hitam |
| 难度 休闲 | `diff.0` | 休闲 | 休閒 | Casual | カジュアル | 캐주얼 | Лёгкий | Relajado | Casual | Locker | Détente | Rilassata | Luźny | Rahat | Thư giãn | สบาย ๆ | Santai |
| 难度 标准 | `diff.1` | 标准 | 標準 | Standard | スタンダード | 표준 | Обычный | Normal | Padrão | Normal | Normal | Normale | Normalny | Standart | Tiêu chuẩn | มาตรฐาน | Standar |
| 难度 硬核 | `diff.2` | 硬核 | 硬核 | Hardcore | ハードコア | 하드코어 | Хардкор | Extremo | Hardcore | Hardcore | Hardcore | Hardcore | Hardkor | Hardcore | Hardcore | ฮาร์ดคอร์ | Hardcore |
| 模式 无尽 | `menu.endless` | 无尽模式 | 無盡模式 | Endless Mode | エンドレス | 무한 모드 | Бесконечность | Modo infinito | Modo infinito | Endlosmodus | Mode infini | Modalità infinita | Tryb bez końca | Sonsuz Mod | Chế độ vô tận | โหมดไม่รู้จบ | Mode Tanpa Akhir |
| 模式 每日挑战 | `menu.daily` | 每日挑战 | 每日挑戰 | Daily Challenge | デイリーチャレンジ | 일일 챌린지 | Испытание дня | Reto diario | Desafio diário | Tagesherausforderung | Défi du jour | Sfida del giorno | Wyzwanie dnia | Günlük Meydan Okuma | Thử thách ngày | ภารกิจรายวัน | Tantangan Harian |
| 机制 精准回击 | `play.pulse` | 精准回击 | 精準回擊 | Perfect! | ジャスト！ | 퍼펙트! | Идеально! | ¡Perfecto! | Perfeito! | Perfekt! | Parfait ! | Perfetto! | Idealnie! | Kusursuz! | Hoàn hảo! | เพอร์เฟกต์! | Sempurna! |
| 强化（统称） | `perk.title` | 选择一项强化 | 選擇一項強化 | Choose a Perk | 強化を1つ選ぼう | 강화를 하나 고르세요 | Выберите усиление | Elige una mejora | Escolha uma melhoria | Wähle einen Bonus | Choisis un bonus | Scegli un potenziamento | Wybierz ulepszenie | Bir Güçlendirme Seç | Chọn một nâng cấp | เลือกอัปเกรด | Pilih Peningkatan |
| 胶囊（统称） | `hud.cap_guide` | 胶囊图鉴 | 膠囊圖鑑 | Capsules | カプセル図鑑 | 캡슐 도감 | Капсулы | Cápsulas | Cápsulas | Kapseln | Capsules | Capsule | Kapsuły | Kapsüller | Viên nang | แคปซูล | Kapsul |
| 成就（统称） | `menu.ach` | 成就 | 成就 | Achievements | 実績 | 업적 | Достижения | Logros | Conquistas | Erfolge | Succès | Obiettivi | Osiągnięcia | Başarımlar | Thành tựu | ความสำเร็จ | Pencapaian |
