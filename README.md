# 拉林科納達 La Rinconada — 3D 漫步場景

秘魯普諾省的金礦小鎮拉林科納達，海拔約 5,100 公尺，是世界上最高的永久聚落之一。這是一個可以在瀏覽器裡行走的 3D 場景，用真實的地形和建築資料做成，作為遊戲的原型。

![從南邊高處俯瞰小鎮與冰川](screenshots/aerial.jpg)

## 畫面

| 晴天 | 陰天 | 飄雪 |
|---|---|---|
| ![晴天街景](screenshots/street-sunny.jpg) | ![陰天街景](screenshots/street-overcast.jpg) | ![飄雪街景](screenshots/street-snow.jpg) |

### 積雪

下雪一陣子後，地面、道路和屋頂會慢慢被雪覆蓋。

| 積雪的小鎮（空拍） | 積雪的街道 |
|---|---|
| ![積雪的小鎮](screenshots/aerial-snow.jpg) | ![積雪的街道](screenshots/street-snow-cover.jpg) |

### 畫面改進前後

左邊是最初的版本，右邊是現在的版本。各階段的對比圖在 [`screenshots/compare/`](screenshots/compare/)：[光影](screenshots/compare/1-lighting.jpg)、[雪山地面](screenshots/compare/2-mountains-ground.jpg)、[房屋](screenshots/compare/3-buildings.jpg)、[街區密度](screenshots/compare/4-town-blocks.jpg)、[市區街道](screenshots/compare/5-streets.jpg)、[路面整平](screenshots/compare/6-level-streets.jpg)、[街景](screenshots/compare/11-street-life.jpg)。另有[實景照片和場景的同角度對照](screenshots/compare/7-photo-match.jpg)，以及照照片調整[房屋](screenshots/compare/8-houses-like-photos.jpg)、[雪山](screenshots/compare/9-glacier-like-photos.jpg)和[市區](screenshots/compare/10-town-like-video.jpg)的前後對比（照片：Hildegard Willer，CC BY-SA 4.0，以及一張 CC0 照片；這四張對照圖同樣以 CC BY-SA 4.0 授權）。

![改進前後對比](screenshots/compare/0-before-after.jpg)

## 線上試玩

https://pondahai.github.io/la-rinconada-3d/

## 怎麼開（離線）

雙擊 `index.html` 就會用瀏覽器開啟。3D 引擎已內嵌在檔案裡，**不需要網路**，整個資料夾複製到別台電腦也能直接玩。

## 操作

| 按鍵 | 功能 |
|---|---|
| W A S D | 移動 |
| 滑鼠 | 轉頭 |
| Shift | 跑步 |
| 空白鍵 | 跳（可以跳上一層樓的屋頂） |
| F | 切換步行／飛行（飛行時按住空白鍵上升、C 下降） |
| T | 切換天氣：晴天 → 陰天 → 飄雪 |
| G | 切換畫質：高 → 中 → 低（沒有手動選過時，畫面太慢會自動降低） |
| M | 開關小地圖（有等高線） |
| Esc | 暫停 |

## 場景內容

- **光影**：天空有雲和太陽光暈，環境光和反光都取自天空。陰影分三層，近處精細、遠處涵蓋全鎮，牆腳和屋簷下有自然的暗角。
- **地形**：小鎮周圍 6 × 6 公里的細緻地形，外圍再加上 30 公里的遠山。鎮北邊是一整片冰川，往下延伸到海拔約 5,080 公尺，只有陡壁露出岩石；緊鄰小鎮的山（La Bella Durmiente）則是沒有雪的深褐色碎石坡。
- **地面**：碎石、乾草、車轍、水窪和散落的石頭，土路自然融入地面。
- **建築**：開放地圖上的 4,530 棟真實房屋，再由程式補上約 8,900 間。市中心的房子沿著街道一間貼一間排成連續街區；山坡上多是單層的銀色小鐵皮屋，彼此留有縫隙和彎曲的巷弄；外圍只有零星幾間。磚樓集中在鎮中央，屋頂以灰藍色鐵皮為主，分布參考空拍影片。
- **外觀**：銀色鐵皮屋、紅磚樓、木板樓、水泥磚樓、藍色鐵皮。屋頂有平頂、單斜和人字頂。有門窗、屋簷、鏽痕、牆腳泥漬、水泥樑柱，部分磚樓還沒完工，露出鋼筋。市中心的屋頂以藍灰色鐵皮為主，夾雜紅、黃、白、綠色。
- **雜物**：屋頂的水塔、壓鐵皮的石頭、煙囪和曬衣繩，門口的藍色水桶。
- **市區街道**：市中心的車道是有裂縫的水泥路，中央有排水溝，兩旁有墊高的人行道，店面多為藍色鐵捲門；外圍和山坡仍是土路。
- **街景**：面向道路的店家有遮雨棚和西班牙文招牌，另外有電線桿、電線和綠色人工草皮足球場。
- **攤位和電線**：店門前有塑膠布棚、擺貨的木桌、瓦斯桶、木箱、布袋和吊掛的衣服，牆上和電線桿上貼著海報，頭上是雜亂的電線。物品種類參考實景影片，位置由程式安排；攤位會擋住人，不能直接穿過。
- **天氣**：晴天、陰天、飄雪三種，切換時會慢慢轉換。下雪時地面、道路、屋頂和遮雨棚會慢慢積雪（約 45 秒積滿），停雪後會慢慢融化，晴天融得比較快。

## 哪些是真實資料、哪些是推估

| 內容 | 來源 |
|---|---|
| 地形高度 | 真實（AWS Terrain Tiles）；山坡另外加上程式產生的岩石起伏，小鎮範圍不加；市中心的車道左右整平，保留沿路的上下坡 |
| 雪線、岩層、冰川裂隙、碎石、水窪 | 依實景照片和影片推估，由程式產生 |
| 建築位置與輪廓、道路、水域、球場 | 真實（OpenStreetMap） |
| 屋頂顏色 | 參考空拍外觀自行訂定的調色盤，隨機分配（非逐棟真實顏色） |
| 樓層數、外牆材質、屋頂斜度 | 依照片推估的規則 |
| 哪些街道鋪水泥、排水溝和人行道的位置 | 程式推測，樣式參考當地影片 |
| 補上的房屋（市中心街區和外圍鐵皮屋） | 程式推測位置，不是真實資料；街區樣式參考當地的空拍影片 |
| 門窗、水泥樑柱、屋頂雜物 | 程式隨機產生，不是逐棟真實外觀 |
| 招牌、遮雨棚、直式布條、海報 | 自行設計，店名為一般店家類型，非真實商家 |
| 攤位、貨物、垃圾、電線的走法 | 種類參考當地影片，位置由程式隨機安排 |

## 授權與發行前待辦

- **地圖資料** © OpenStreetMap 貢獻者，以 ODbL 授權。使用時須標示出處，畫面左上角已標示。
- **參考照片**來自 Wikimedia Commons，只用來參考外觀和放在開始畫面：
  - `photos/town_street.jpg`：[La Rinconada Peru.jpg](https://commons.wikimedia.org/wiki/File:La_Rinconada_Peru.jpg)，作者 Hildegard Willer，[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
  - `photos/town_glacier.jpg`：[Rinconadapuno.JPG](https://commons.wikimedia.org/wiki/File:Rinconadapuno.JPG)，CC0
  - `photos/banner.jpg`：[Rinconada Peru banner.jpg](https://commons.wikimedia.org/wiki/File:Rinconada_Peru_banner.jpg)，CC0
- **地形資料**：[AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)（Mapzen 等多個開放資料來源整合）。
- 3D 引擎 three.js（MIT 授權）已內嵌在 `index.html` 裡，發行時保留其授權聲明即可。

## 檔案說明

| 檔案／資料夾 | 用途 |
|---|---|
| `index.html` | 遊戲本體，雙擊就能開 |
| `template.html` | 遊戲程式（不含資料和引擎），修改後執行 `build.py` 重新產生 `index.html` |
| `build.py` | 把程式、場景資料和 3D 引擎合併成單一檔案 `index.html` |
| `vendor/` | 3D 引擎 three.js 0.160 |
| `data/scene.json` | 整理好的地形、建築、道路資料 |
| `photos/` | 參考照片 |
| `screenshots/` | README 用的截圖，`compare/` 是改進前後的對比圖 |
| `build_data.py`、`build_far.py` | 下載和整理地形、建築資料的工具程式 |
