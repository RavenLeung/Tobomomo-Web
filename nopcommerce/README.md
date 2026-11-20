# KINU 絹 — 英文单文件 / nopCommerce Topic 版

这一版面向澳大利亚客户，页面正文使用 **Australian English (`en-AU`)**；除品牌印章与装饰性「絹」字外，不再保留中文或日文句子。

为了适配 nopCommerce 的 topic 页面，这一版做了三件事：

1. **图片走 Webimage**：所有页面图片从 `https://ja2square.com.au/webimage/` 加载。字体改为 Google Fonts：独立页用 `<link>`，topic 片段在 `<style>` 顶部用 `@import`，不再内嵌 woff2。
2. **没有外部框架**：不依赖 jQuery 或任何 CDN。Hero 左栏正文下方使用一段内联 Canvas 脚本做丝绸流动背景；如果 topic 编辑器过滤 `<script>`，该区域会自动回退到静态 SVG 线条（保留很轻的 CSS 漂移）。
3. **CSS 全部收在 `#kinu-topic` 下**：不会污染 nopCommerce 主题的 header、footer、按钮或全局 `h2`、`img`、`a` 样式。

## 图片路径

所有图片都通过 Webimage URL 加载：

| 用途 | URL |
| --- | --- |
| Matcha | `/webimage/matcha-tofu-gelato-transparent.png` |
| Hojicha（暂时） | `/webimage/red-miso-tofu-gelato-transparent.png` |
| Black Sesame | `/webimage/black-sesame-ice-cream-transparent.png` |
| Yuzu | `/webimage/yuzu-tofu-gelato-transparent.png` |
| Strawberry | `/webimage/strawberry-tofu-gelato-transparent.png` |
| White Miso | `/webimage/white-miso-tofu-gelato-transparent.png` |
| Red Miso | `/webimage/red-miso-tofu-gelato-transparent.png` |
| Dark Chocolate | `/webimage/dark-chocolate-tofu-gelato-transparent.png` |
| Hero（暂时） | `/webimage/matcha-tofu-gelato-transparent.png` |
| Matcha packaging（暂时） | `/webimage/matcha-packaging.webp` |
| Header + footer seal（暂时） | `/webimage/KINU.PNG` |

### 临时映射

以下文件还没上传，因此先用了占位路径：

- Hojicha → 暂时使用 Red Miso 的透明图
- Hero → 暂时使用 Matcha 产品图
- Matcha packaging → `/webimage/matcha-packaging.webp`
- Header / footer seal → `/webimage/KINU.PNG`

这些路径没有做可用性校验，等文件上传后再逐一替换即可。

> 注意：Webimage 里目前是原始 1.3–1.6 MB 的 PNG。产品图已加 `loading="lazy"`，但仍建议后续上传 600–800px 的 WebP 版本，否则页面网络加载会偏重。

## 文件说明

| 文件 | 用途 |
| --- | --- |
| `dist/kinu-nopcommerce-topic.html` | **主文件**。直接粘贴到 topic 的 HTML/源码模式。从 `<style>` 到最后的 `</script>` 全部复制。 |
| `dist/kinu-standalone.html` | 完整 HTML 文档。用于本地预览、直接上传到 `wwwroot`、或 iframe 引用。 |
| `preview-desktop.jpg` / `preview-mobile.jpg` | Hero 丝绸背景预览 |
| `preview-live-fixed.jpg` / `preview-live-fixed-mobile.jpg` | 在 tobomomo 线上主题应用修复后的效果 |
| `preview-next.jpg` | 修复后的 03 / Next Chapter 段落 |
| `topic.html` / `topic.css` / `build.py` | 可编辑源文件；修改后运行 `python3 build.py` 重新生成。 |
| `assets/` | 本地源图片（seal 等）；页面图片使用 Webimage URL，字体使用 Google Fonts。 |

当前主文件大小约 **0.06 MB**（图片和字体都改为远程加载后）。

## 方式 A：直接粘贴进 Topic（推荐先试）

1. 后台进入 **Content management → Topics**，编辑对应 topic。
2. 把编辑器切到 **Source code / HTML 源码** 模式（`<>` 按钮）。
3. 打开 `dist/kinu-nopcommerce-topic.html`，全选、复制、粘贴。
4. 保存，前台刷新 topic 页面。
5. 用手机宽度检查一次。

页面没有 `<html>` / `<head>` / `<body>`，就是一个 `<style>` 加一个 `<div id="kinu-topic">`，适合作为 topic body 片段。

### 为什么之前不是满屏

JA2 的主题里有：

```css
.page-body { max-width: 1170px; width: 98%; margin: auto; }
```

`#kinu-topic` 的 `width: 100%` 只会填满这个 1170px 容器，因此看起来两侧留白。新版在页面上加了两条仅针对 topic 页的规则：

```css
.page.topic-page > .page-title { display: none; }
.page.topic-page > .page-body { width: 100%; max-width: none; margin: 0; padding: 0; }
```

这样背景和 section 会铺满视口，内部 `.kn-inner` 仍限制在 1320px 左右，阅读宽度不会失控。页面顶部的重复 `kinu` 标题条也一起隐藏了；如果以后想保留它，删掉 `.page-title` 那条即可。

### 线上 tobomomo 主题

tobomomo 还会把 topic 包在 `#ph-topic.tobomomo-topic-panel` 里，限制 `max-width:1200px`、白色背景、居中文字和 40px 外边距。只改 `.page-body` 不够，所以 topic 片段也加了：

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

#kinu-topic {
  text-align: left;
}
```

这样 KINU 才能全宽、左对齐，深色 tea 区也真正通栏。

### Prologue 的结构

原来的 Prologue 只有一个 `<div class="kn-inner">`，结尾却有一个孤立的 `</section>`。在独立页里浏览器会忽略它，但在 nopCommerce 主题有父 `<section>` 的情况下，这个多余的结束标签会把 `#kinu-topic` 提前关闭，导致 **Next chapter 和 Closing 掉到容器外面**，页脚印章恢复成 256px 原图并和文字重叠。

现在 Prologue 包在：

```html
<section class="kn-manifesto" id="kinu-name" aria-labelledby="kinu-name-title">
```

里面，`</section>` 有正确的对应标签，`#kinu-name` 锚点也终于有目标了。

如果线上 **Next chapter** 仍然贴着左边、没有 `COMING SLOWLY` 圆环，说明 topic 里还残留旧的闭合标签，`#kinu-topic` 仍然提前关闭。请在 Source code 里**全选删除，再粘贴整个文件**，不要只替换中间内容。保存后可以用 DevTools 检查：

```js
document.querySelector('.kn-next').closest('#kinu-topic')
```

返回的不是 `null`，才说明这一段已经回到 KINU 容器里。

### 注意：编辑器过滤

nopCommerce 4.x 后台的富文本编辑器是 Summernote。它的 code view 默认会过滤 `<script>`，但同一段 HTML 里的 `<style>` 通常可以保留。现在 Hero 左栏包含一段 Canvas 脚本；如果这段脚本被过滤，SVG 回退层仍会显示，但 Canvas 的路径起伏不会运行。不同版本、不同 `RichEditorAllowJavaScript` 配置下仍可能有差异，保存后请检查：

- 完全没样式 → 编辑器把 `<style>` 过滤了
- 样式在、图片空白 → Webimage 图片 URL 不可达，或编辑器改写了 URL
- 样式和图片都在，但字体不对 → Google Fonts 被拦截或 `@import` 被过滤，页面会回退到系统衬线体，布局仍完整

如果出现前两种情况，直接用方式 B，不要和编辑器硬碰。

### Hero / 丝绸流动背景

丝线效果现在放在 Hero 左栏，位于标题与副标题的下方，作为正文和 CTA 后面的轻背景：

- Canvas 只占左栏下半部分，不覆盖右侧雪糕图
- 线条路径每帧重新计算，缓慢起伏
- 一个内联 SVG 回退层，脚本不可用时仍能看到线条
- 遮罩让线条在顶部、底部自然淡出

这带来一个取舍：Canvas 需要一小段内联 JavaScript。如果 nopCommerce 的编辑器过滤 `<script>`，Canvas 不会启动，回退的 SVG 线条仍会显示，并保留很轻的 CSS 平移。

如果你需要在 topic 里保留完整的 Canvas 流动效果，选一个：

1. 在 nopCommerce 后台允许该编辑器执行 JavaScript / 不过滤 `<script>`
2. 使用方式 B，把 `kinu-standalone.html` 上传到 `wwwroot`
3. 把这段 Canvas 脚本放到主题的 JS 文件里，topic 只保留 HTML 和 SVG

如果不希望引入任何 JS，删除 topic 里的 `<script>` 和 `<canvas>` 即可，SVG 回退层会单独工作。

## 方式 B：上传完整文件（最稳）

把 `dist/kinu-standalone.html` 上传到站点 `wwwroot` 下，例如：

```text
/kinu-brand.html
```

然后在 topic 里放一个链接：

```html
<p>
  <a href="/kinu-brand.html" target="_blank" rel="noopener">
    View the KINU brand and product story
  </a>
</p>
```

如果一定要嵌在 topic 里，可以用 iframe。由于 iframe 不会自动跟随内容高度，需要给一个固定高度：

```html
<iframe
  src="/kinu-brand.html"
  title="KINU — brand and product story"
  loading="lazy"
  style="display:block;width:100%;height:6600px;border:0;"
></iframe>
```

桌面内容约 6200px，手机约 6400px；6600px 会留一点底部空白，但不会截断。更好的做法是让 topic 页面只放一个入口链接，避免 iframe 高度问题。

## 文案语气 / Voice

这一版刻意避开了一类很像 AI 的句式：

- 不用 “not X, but Y” / “not X. Y.” / “rather than” 这类对照结构。
- 不靠抽象金句撑气氛（例如 “a study in softness”、“explore the edges”），改用具体事实：丝绸的手感、绢豆腐在基底里的作用、风味范围、抹茶的实际味道。
- 句子长短要有变化，允许一句朴素的事实句跟在较有气氛的句子后面。
- 继续保持 Australian spelling：flavours / savoury / dairy-free。

后续改文案时，建议先在页面里全文搜索 `not`、`rather`、`instead`，确认没有重新引入这种对照结构。

## 修改文案

短文案可以直接在生成后的 HTML 里搜索替换。若要改结构或样式，建议改源文件：

- `topic.html` — 内容结构
- `topic.css` — 视觉与响应式
- `build.py` — 填入 Webimage URL、加入 Google Fonts `@import`，生成 `dist/` 两个文件

重新构建：

```bash
cd nopcommerce
python3 build.py
```

## 内容说明

- 八种风味：Matcha、Hojicha、Black Sesame、Yuzu、Strawberry、White Miso、Red Miso、Dark Chocolate。名称和风味描述是展示文案，请按正式配方校准。
- 第三条产品线仍是“Next chapter”占位，确认后替换。
- 抹茶只使用 “Japan / Premium / Fine” 等未过度具体的描述。
- 产品图片为概念示意，页面底部已使用 “Product images are indicative only.”。
- 页面保留了 “Contains: soy” 过敏原提示；如果正式配方或标签信息不同，请以最终标签为准。
- 未放联系方式、购买按钮，因为没有提供；可以在 topic 底部或页脚补。
- 英文使用 Australian spelling（flavours / savoury / dairy-free）。后续修改文案时请保持一致。

## 兼容性

- 无 jQuery；Hero 的 Canvas 动画使用一段内联 JS，没有 JS 时回退到 SVG。所有图片从 Webimage 加载。
- CSS 全部限定在 `#kinu-topic` 内，已用一套模拟店铺主题（全局修改 `h2`、`p`、`a`、`img`）验证过隔离性。
- 响应式：桌面 / 平板 / 手机。
- 支持 `prefers-reduced-motion`。
- 字体：Cormorant Garamond + Noto Serif SC，从 Google Fonts 加载；不再存放或内嵌字体文件。
- 单文件约 0.06 MB（不含远程图片和字体），topic body 存在数据库里。远程图片是原始尺寸的 PNG，已用 lazy loading；如果页面变慢，建议上传 600–800px 的 WebP 版本。
- standalone 文档语言为 `en-AU`，标题、描述、alt text 和 aria label 均为英文。
