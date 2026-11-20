# OkiOki — 产品介绍页

参考 KINU 页面的编辑式结构，为 OkiOki 做的双产品单页：**Kohakutou 水晶软糖** 与 **Can Cake 罐装蛋糕**。页面语言沿用 KINU 的 **Australian English (`en-AU`)**。

## 先看效果

- **直接打开：** `dist/okioki-standalone.html`。CSS 和 JS 内嵌，约 **0.07 MB**；字体从 Google Fonts、照片从 `ja2square.com.au/webimage` 加载，所以需要联网。
- **nopCommerce topic：** `dist/okioki-nopcommerce-topic.html`，约 66 KB，直接贴进 topic 的 HTML 源码模式；步骤见下面「做成 nopCommerce topic」。
- **源文件预览：**

  ```bash
  cd okioki-page
  python3 -m http.server 8099
  # http://127.0.0.1:8099/
  ```

- `preview-desktop.jpg` / `preview-mobile.jpg` 是首屏预览图。

## 页面结构

| 区块 | 内容 |
| --- | --- |
| Hero | “Kohakutou, caught in light.” + 圆形糖果主图 + 旋转字环 + 产品标签 |
| Ticker | 深色跑马灯：KOHAKUTOU · CRYSTAL CANDY · CAN CAKE · AGAR-SET · KIRAKIRA |
| 00 / The brand | 糖果大图 + 巧克力慕斯罐装蛋糕副图、品牌故事，以及“One you break. One you open.” |
| 01 / Kohakutou | 大图、产品规格、风味提示、Pour / Set / Break 三步、5 张细节图 |
| 02 / Can cake | 深色区块、产品规格、Chill / Open / Spoon、分层标注、全宽“Straight from the fridge.”图片带 |
| 03 / How to eat | 两个温度：糖果回温，蛋糕冷藏 |
| Closing | 品牌落款、导航、图片与过敏原提示 |

## 图片路径

页面里 13 个 `<img>` 全部直接指向 webimage 原图，没有本地图片副本，也没有 base64 图片：

| 页面位置 | URL |
| --- | --- |
| 页眉 / 页脚 logo | `https://ja2square.com.au/webimage/okioki.png` |
| Hero 圆形主图 | `https://ja2square.com.au/webimage/okioki_crystal_candy_vintage_color5.jpg` |
| Kohakutou 竖图 | `.../okioki_crystal_candy_vintage_color.jpg` |
| 品牌区大图 / 图库 03 | `.../okioki_crystal_candy_vintage_color4.jpg` |
| 品牌区副图（巧克力慕斯） | `.../okioki_can_chocolate_mousse.JPG` |
| 图库 01 | `.../okioki_crystal_candy_vintage_color3.jpg` |
| 图库 02 | `.../okioki_crystal_candy_vintage_color2.jpg` |
| 图库 04 | `.../okioki_crystal_candy_vintage_color6.jpg` |
| 图库 05 | `.../okioki_crystal_candy_vintage_color7.jpg` |
| Can cake 竖图 + 全宽图带 | `.../okioki_can_cake_vintage_color.jpg` |

共 10 个唯一文件；logo 在页眉/页脚各用一次（页脚用 CSS 反白），`color4.jpg` 和 `can_cake_vintage_color.jpg` 各用两次，浏览器会缓存。

### EXIF 方向

糖果原图 1、2、3、4、6、7 以及 `okioki_can_chocolate_mousse.JPG` 都带 EXIF 旋转标记，浏览器会显示成**竖图**（例如 `color7.jpg` 实际显示为 3803×5704）。因此页面用 `object-fit: cover` + `object-position` 做 CSS 裁切，而不是预裁本地文件。换图时如果构图不对，先检查 EXIF 方向，再调对应图片的 `object-position`。

### 体积提醒

这 9 张产品原图单张 **1.7–5.5 MB**，整页产品图约 **27.7 MB**；logo 只有约 20 KB。页面已给非首屏图片加 `loading="lazy"`，但 Hero 仍是约 3.1 MB。

如果在意加载速度，建议把同一批图压成 **1600–2000px WebP**，上传到 `/webimage/`，再把 HTML 里的 `.jpg` 换成 `.webp`。这样整页图片可以降到 1 MB 左右，页面会明显更快。需要的话我可以直接做这一步。

独立页现在约 **67 KB**，topic 片段约 **66 KB**；主要只剩 HTML、CSS、JS 和 favicon，图片与字体都不再占 HTML 体积。

## 设计思路

KINU 是奶油纸色 + 鼠尾草绿 + 铜色、丝绸般克制的方向。OkiOki 保留同一套编辑式骨架（细线、编号、大标题、留白、跑马灯），但换成更适合糖果的语汇：

- **颜色：** 暖纸色 `#f7f2e6`、墨色 `#1b1c17`、杏橙 `#df6b2b`、柚子黄 `#e9b93a`、玉绿 `#2f7d4f`。深色区块用墨绿 `#16241b`。
- **字体：** 标题用 **Fraunces**（可变字体），正文与标签用 **DM Sans**；两者都从 Google Fonts 加载，不把字体二进制写进 HTML。
- **Logo：** 使用官方 `okioki.png` 竖版组合标；页眉黑色，页脚用 CSS `invert` 反白，favicon 用同一笑脸重绘成小 SVG。
- **主视觉：** 圆形“糖果宝石”框住微距图，外圈是缓慢旋转的字环；KINU 的雪糕是悬浮的，OkiOki 的是被光照穿的。
- **动效：** 字环旋转、跑马灯、滚动渐入、Can cake 分层标注依次出现、导航当前区块高亮。全部在 `prefers-reduced-motion` 下关闭。

## 文件说明

| 文件 | 用途 |
| --- | --- |
| `index.html` | 页面结构；图片直接引用 webimage URL |
| `styles.css` | 全部样式，选择器收在 `#okioki` 下 |
| `script.js` | 滚动渐入、导航高亮、分层标注、页脚年份 |
| `build.py` | 生成独立页和 topic 片段；CSS / JS / favicon 内嵌；不内嵌字体或照片 |
| `dist/okioki-standalone.html` | 独立完整页面，约 67 KB，字体和图片远程加载 |
| `dist/okioki-nopcommerce-topic.html` | **nopCommerce topic 片段**，约 66 KB，直接贴进 topic HTML 源码 |
| `preview-desktop.jpg` / `preview-mobile.jpg` / `preview-story.jpg` / `preview-footer.jpg` / `preview-topic.jpg` | 首屏、品牌区、页脚，以及 tobomomo 线上主题应用修复后的 topic 预览 |

> `dist/` 是生成文件，不要直接编辑；改源文件后运行 `python3 build.py`。

## 文案待确认

页面可以用，但下面几项是**展示文案**，上线前请按实际产品校准：

- **风味提示** Green apple / Yuzu / Mint 是根据照片里的绿色、橙色和薄荷叶推断的，不是确认过的 SKU。
- **Agar-set** 是 kohakutou 的常见做法；如果实际配方使用其他凝固剂，请改 `SET / Agar` 和正文。
- **Can cake 的层次** 页面写了“cocoa-dusted cream over dark cake, twice”。照片看起来是可可粉、奶油、深色蛋糕交替；请按实际配方确认。
- **“Can” 与照片里的玻璃罐** 文案按“罐装蛋糕”写，照片是透明罐/杯；如果最终包装是易拉罐，图片需要替换或补拍。
- **过敏原** 页脚只写了 “Please check the label for allergens.”，没有列具体成分。
- **版权年份** 页脚默认 2026，脚本会取当前年份。
- 没有放购买按钮、价格、联系方式、门店信息；需要的话可以在 Closing 前加 CTA。

页面底部已保留 “Product images are indicative only.”。

## 构建

```bash
cd okioki-page
python3 build.py
```

会生成两个文件：

| 文件 | 用途 |
| --- | --- |
| `dist/okioki-standalone.html` | 完整 HTML 文档，适合直接打开、上传静态目录或 iframe |
| `dist/okioki-nopcommerce-topic.html` | topic 片段，只有 `<style>` + `<div id="okioki">` + `<script>` |

两个版本都是 CSS、JS 内嵌，字体走 Google Fonts，13 个图片走 webimage URL。`build.py` 会检查页面里没有残留的本地 `assets/` 路径。

## 做成 nopCommerce topic

### 粘贴步骤

1. 后台进入 **Content management → Topics**，编辑 OkiOki 对应的 topic。
2. 把编辑器切到 **Source code / HTML 源码** 模式（`<>` 按钮）。
3. 打开 `dist/okioki-nopcommerce-topic.html`，全选复制，粘贴。
4. 保存，前台刷新 topic 页面。
5. 用手机宽度检查一次。

片段没有 `<html>` / `<head>` / `<body>`，就是一段 `<style>`、一个 `#okioki` 容器和一段原生 JS，适合作为 topic body。

### 构建时自动处理的 topic 细节

- **全宽：** 加入 KINU 同款规则，隐藏重复的 `.page-title`，把 `.page-body` 拉成全宽。
- **移除全局污染：** 删掉源文件里的 `html`、`body` 规则；所有组件样式本来就在 `#okioki` 作用域内。
- **品牌条：** 独立页面里是 sticky；topic 里改成 static，避免和店铺 header 叠在一起。
- **字体：** 在 `<style>` 最前面用 Google Fonts `@import`，不依赖 head 里的 `<link>`。
- **语义标签：** `<header>` / `<main>` / `<footer>` 改成 `div`，并移除 skip link，避免 topic 里出现第二个 main/footer landmark。
- **锚点：** topic 里 `scroll-margin-top` 改成 24px（品牌条不再 sticky）。
- **JS：** 脚本在 `#okioki` 后面，先给 `<html>` 加 `ok-js`，再执行滚动渐入、导航高亮和分层标注。

### tobomomo 主题的外层容器

线上主题会把 topic 包在 `#ph-topic.tobomomo-topic-panel` 里，并加上：

- `max-width: 1200px`
- `margin: 40px auto`
- `padding: 0`（手机是 `40px 20px`）
- `display: flex; justify-content: center`
- `background: #fff; box-shadow: ...`
- `text-align: center`

这会把整页缩成一张 1200px 的卡片，并把标题、正文全部居中；手机上还会因为左右 padding 把导航挤到裁切。构建时已经加了这段覆盖：

```css
#ph-topic.tobomomo-topic-panel {
  width: 100%;
  max-width: none;
  min-height: 0;
  margin: 0;
  padding: 0;
  display: block;
  background: transparent;
  box-shadow: none;
  text-align: left;
}

#okioki {
  text-align: left;
}
```

如果只想修现有线上 topic、不重新贴全文，把这两段 CSS 加到现有 topic 的 `<style>` 末尾即可，不需要动图片 URL。

### 注意事项

- **`<script>` 被过滤：** 内容仍然完整显示；滚动渐入、导航高亮和分层标注的依次出现不会运行，但跑马灯、字环和所有 CSS 动画不受影响。因为隐藏规则都挂在 `.ok-js` 下。
- **`<style>` 被过滤：** 页面会完全失去样式；这种情况改用方式 B，把 `okioki-standalone.html` 上传到 `wwwroot`，topic 里放链接。
- **Google Fonts 被拦截：** 页面回退到 Georgia / Helvetica；字体仍可读，但字形会变。需要完全自托管就把字体上传到主题并改成 `@font-face`。
- **主题结构不同：** 全宽规则假设标准 nopCommerce 的 `.page.topic-page > .page-body`。如果主题用了别的容器，改这两条选择器即可：

  ```css
  .page.topic-page > .page-title { display: none; }
  .page.topic-page > .page-body { width: 100%; max-width: none; margin: 0; padding: 0; }
  ```

- **图片体积：** topic 和独立页共用同一批 webimage 原图，整页产品图约 27.7 MB，已加 lazy loading；建议后续换 WebP。

### 已做的模拟测试

用一个模拟 nopCommerce 主题的页面测试了 topic 片段：主题故意用红色 `h2` / `p` / `a`、`img { max-width: 50%; border: 3px red }` 覆盖，topic 内的样式没有被污染；`.page-title` 被隐藏，`.page-body` 变成全宽，13 张图片正常加载，390 / 1440 无横向溢出。

## 兼容与检查

- 已在 390 / 768 / 1024 / 1440 / 1920px 下检查：无横向溢出，13 张图片全部加载，锚点链接有效，无 JS 报错。
- 无 JS 和 `prefers-reduced-motion` 下内容也完整显示。
- 语义化 `section` / `h1`–`h3` / `figure` / `dl`；图片有 alt；键盘 focus 可见。
- 无 JS 框架、无 jQuery；只有一小段原生 JS，字体是 Google Fonts 外部请求。
- 字体通过 Google Fonts 加载；如果网络环境访问不到 Google Fonts，页面会回退到 Georgia / Helvetica，排版仍可用，但字形会变。
