# Tobomomo — Our Brands

`/en/our-brand` 的品牌导航页：一张 KINU 卡片、一张 OkiOki 卡片，整张卡片可点进对应产品页。

## 先看效果

- 独立页：`dist/our-brand-standalone.html`（可直接打开）
- nopCommerce topic：`dist/our-brand-nopcommerce-topic.html`（贴进 `/en/our-brand` 的 topic）
- 预览：`preview-desktop.jpg`、`preview-mobile.jpg`、`preview-topic.jpg`（最后一张是在 tobomomo 线上主题里验证的效果）

## 页面内容

- 标题：**Our brands.**
- 引言：Two Japanese sweet houses, each with its own way with sugar.
- **01 / KINU** → `https://tobomomo.com.au/en/kinu-product`
  - KINU 印章 + 字标
  - Silken tofu gelato & matcha
- **02 / OKIOKI** → `https://tobomomo.com.au/en/okioki-product`
  - OkiOki 官方 PNG logo（深色卡片上反白）
  - Crystal candy & can cake

卡片整张是 `<a>`，键盘可聚焦，有 focus 样式；没有 JS。

## 贴进 nopCommerce

1. 后台进入 **Content management → Topics**，编辑 `/en/our-brand` 对应的 topic（页面标题现在是 `Brands`）。
2. 编辑器切到 **Source code / HTML 源码**。
3. **全选并删除现有的占位内容**（当前是 `<p>我們的品牌</p>`）。
4. 打开 `dist/our-brand-nopcommerce-topic.html`，全选复制、粘贴。
5. 保存，清一次 nopCommerce 缓存，前台刷新。
6. 手机宽度检查一次。

topic 片段只有 `<style>` + `<div id="our-brands">`，没有 `<html>` / `<head>` / `<body>`，也没有 `<script>`，所以不会被 Summernote 的脚本过滤影响。

### tobomomo 主题适配

和 OkiOki 页面一样，这个主题会把 topic 包在 `#ph-topic.tobomomo-topic-panel` 里，限制 1200px、加白卡片、居中文字。topic 片段已包含：

```css
.page.topic-page > .page-title { display: none; }
#ph-topic .page-title { display: none; }
.page.topic-page > .page-body { width: 100%; max-width: none; margin: 0; padding: 0; }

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
```

- 页面标题 `Brands` 会被隐藏，改用页面里的 **Our brands.** 作为 H1。如果想保留主题标题，删掉前两条 `display:none` 即可。
- 如果只贴页面内容、没有这些覆盖，页面会被压成 1200px 白卡片并居中。

### 字体 / 图片

- 字体：Fraunces + DM Sans，Google Fonts `@import`；如果 Google 被拦截，会回退到 Georgia / Helvetica。
- KINU 印章：来自 `assets/kinu-seal.png`，构建时内嵌成 data URI（约 3.6KB）。
- OkiOki logo：`https://tobomomo.com.au/webimage/okioki.png`，深色卡片上用 CSS `filter: brightness(0) invert(1)` 反白。
- 没有大图，所以页面很轻：topic 约 19KB。

## 构建

```bash
cd brand-hub
python3 build.py
```

生成：

| 文件 | 用途 |
| --- | --- |
| `dist/our-brand-standalone.html` | 独立预览页 |
| `dist/our-brand-nopcommerce-topic.html` | 粘贴到 topic 的片段 |

`build.py` 会检查 topic 片段里没有 `html/head/body/link/script`、没有本地 `assets/` 引用，并且只有 2 张图片（KINU 印章 + OkiOki logo）。

## 已验证

- 390 / 1440 宽度无横向溢出。
- 在 tobomomo 线上 `/en/our-brand` 的模拟注入中：主题白色卡片和居中样式被覆盖，页面全宽、左对齐，`Brands` 页面标题隐藏，两张卡片和两个 logo 正常，链接指向正确的产品页。
- 卡片链接、焦点样式、移动端堆叠均正常。
