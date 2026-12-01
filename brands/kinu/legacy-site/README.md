# KINU 絹 — 产品介绍页

一个单页、静态、无外部依赖的品牌产品介绍页。以「絹」的触感为线索，串联豆腐雪糕与日本抹茶两条产品线，并为第三条产品线预留了「第三篇章」。

## 预览

```bash
cd brands/kinu/legacy-site
python3 -m http.server 4173
```

打开 <http://localhost:4173>。

也可以直接双击 `index.html` 预览；部分浏览器在 `file://` 下会限制字体或图片加载，建议使用本地服务器。

## 页面结构

1. **Hero** — 品牌名、主张「柔滑，有形。」与抹茶豆腐雪糕主视觉
2. **序 / THE NAME** — 解释 KINU / 絹 的品牌含义与植物基理念
3. **01 / SILKEN TOFU GELATO** — 八种风味的完整产品阵列
4. **02 / JAPANESE MATCHA** — 日本高级抹茶产品章节
5. **03 / NEXT CHAPTER** — 第三产品线的预留章节
6. **Closing** — 品牌收束与页脚

## 文件

- `index.html` — 页面结构与文案
- `styles.css` — 版式、颜色、响应式与动效
- `script.js` — 滚动显现、阅读进度、移动端菜单、锚点导航
- `assets/img/` — 优化后的 WebP 产品图、包装图、Logo 与社交分享图
- `assets/fonts/` — 已按页面文案子集化的 Cormorant Garamond 与 Noto Serif SC
- `assets/fonts/licenses/` — 两款字体的 SIL Open Font License 授权文本
- `preview-desktop.jpg` / `preview-mobile.jpg` — 页面预览图

## 需要确认 / 后续可替换

- **八种风味**：当前从已有素材中选用抹茶、焙茶、黑芝麻、柚子、草莓、白味噌、赤味噌、黑巧克力。名称与风味描述为展示用文案，请按实际配方校准；未使用的 pistachio、mango 素材仍保留在项目根目录。
- **抹茶信息**：仅使用「日本 / 高级 / 细腻」等未过度具体的描述；如确认产地、等级、品种、净含量，可替换对应文案。
- **产品图**：均为现有 AI 概念素材，非实拍；正式上线建议替换为实拍图。
- **包装图**：来自 `source-assets/packaging/v2/` 的概念效果图，非印刷稿；页面底部已注明「产品图片为概念示意」。
- **第三产品线**：目前为品牌化占位章节，确认产品后可替换为完整产品介绍。
- **联系 / 购买入口**：未提供联系方式与电商链接，因此页面未放置虚假 CTA；可在页脚或 Closing 区补充。

## 技术说明

- 响应式断点：1180 / 900 / 600px，兼顾桌面、平板与手机。
- 支持 `prefers-reduced-motion`，并在无 JavaScript 时保留全部内容。
- 已使用 axe 进行 WCAG 2.1 AA 自动检查，桌面与移动端均无违规项。
- 字体为页面文案子集；如果大幅修改中文文案，部分新字会回退到系统宋体。需要完全一致时，请重新生成 `assets/fonts/noto-serif-sc.woff2`（或直接使用系统字体回退）。
