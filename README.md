# 樂咖的工作實用 Skills

這裡有 10 個可單獨使用的繁體中文 Skill，從整理散落在電腦裡的照片到把手冊變成立體教材。選一個想完成的工作，點名稱看完整規則，或下載該項 ZIP。

## 第一次使用

1. 複製下表名稱對應的 GitHub 資料夾連結，交給能讀取連結的 AI，請他說明需要的工具、可讀範圍和預計輸出。
2. 使用支援自訂 Skill 的工具時依介面匯入單項 ZIP，或解開後將完整資料夾放進該工具的技能目錄。只支援文字對話時可以貼入 SKILL.md 內文，檔案操作及本機程式仍需要相應環境。
3. 先拿虛構或去識別化素材試跑。工具權限由你決定，安裝不等於授權掃描電腦、寄信或對外發布。

| Skill | 可以這樣試 | 下載 |
| --- | --- | --- |
| [整理檔案與照片](skills/file-photo-organizer) | 幫我整理指定資料夾，先列出整理計畫、日期不確定和重複檔案，保留原檔 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/file-photo-organizer.zip) |
| [操作手冊轉 3D](skills/manual-to-3d) | 把這份說明書的組裝頁做成可旋轉的 3D 教學，逐步顯示對應零件、操作和手冊頁碼 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/manual-to-3d.zip) |
| [互動簡報設計](skills/presentation-studio) | 用這份工作紀錄做五分鐘的簡報，先讓大家猜問題在哪，再一步步揭曉答案 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/presentation-studio.zip) |
| [多元風格網頁](skills/web-style-studio) | 用相同文案各做一版雜誌編輯風、便當盒排版、沉浸式全螢幕的報名首頁，讓我直接比較 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/web-style-studio.zip) |
| [本機影音轉逐字稿](skills/local-transcript) | 先檢查本機工具和模型，再試轉錄音中有人說話的 30 秒，保留時間碼，不上傳音檔 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/local-transcript.zip) |
| [操作手冊帶路](skills/manual-guide) | 依這份操作手冊，我的申請已核准，還能撤回嗎？請給我適用的步驟與頁碼 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/manual-guide.zip) |
| [月報收齊了嗎](skills/report-chaser) | 請對照名冊和這些回覆，分辨未交、錯期、更正和有效的零值，給我提醒草稿 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/report-chaser.zip) |
| [下一班接什麼](skills/shift-brief) | 把以下訊息整理成下一班交接清單，保留未完成事項和期限，已結案的移出待辦 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/shift-brief.zip) |
| [提案找對照片](skills/proposal-photo-match) | 從這份可用素材清單挑三張適合對客使用的照片，列出檔名、建議頁次和缺圖 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/proposal-photo-match.zip) |
| [原版 Logo 入圖](skills/brand-overlay) | 用這張底圖與官方 Logo 規劃圖層和留白，保留標誌比例和可編輯標題，缺檔請列出 | [ZIP](https://github.com/leka-wu/leka-skills/raw/refs/heads/main/downloads/brand-overlay.zip) |

## 隨附的離線範例

下載相對應的 Skill 並解壓縮，用瀏覽器開啟 assets 內的 HTML 即可試操作，無須登入。

- [3D 文件架](skills/manual-to-3d/assets/viewer.html) 可按步驟組合、拖曳旋轉、放大和拆解。教材使用虛構手冊與示意尺寸。
- [四封回信](skills/presentation-studio/assets/deck.html) 可用左右鍵控制段落，N 顯示講者備註，列印會展開每頁的結果。
- [島南散步](skills/web-style-studio/assets/styles.html) 用同一個活動示範十種網頁風格。

## 有本機程式的兩個 Skill

檔案整理與逐字稿各附一支 Python 3.9+ 腳本，可先檢查原始碼與使用方式。檔案整理只做預覽和複製，不刪除原件，選用 Pillow 讀取部分拍攝日期。逐字稿需要自行備妥 FFmpeg、whisper.cpp 和相容模型，模型與外部工具都未隨包提供。若要保密，校稿也請留在本機。

更多學習資源請見 [樂咖的 AI 教室](https://slides.lekawu.com/skills)。
