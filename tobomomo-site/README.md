# Tobomomo 主站开发

主站是 Tobomomo，KINU 和 OkiOki 是旗下品牌。此目录是新的主站开发入口，当前复用原品牌导航页作为首页基础；两个品牌页继续维护各自的源文件。

在仓库根目录运行：

```bash
python3 tobomomo-site/build.py
python3 -m http.server 4173 --directory tobomomo-site/dist
```

访问 http://localhost:4173/ 。品牌路径为 `/brands/kinu/` 和 `/brands/okioki/`。

- `index.html`：主站首页与品牌入口。
- `styles.css`：主站样式。
- `assets/`：首页实际使用的素材。
- `build.py`：从两个品牌的源码构建，并组装完整主站。
- `dist/`：生成结果，不手动修改、不整份读取、不提交。

图片和字体沿用现有来源，品牌页仍依赖外部 Webimage 图片和 Google Fonts。当前是本地开发基础，未发布。

Shared navigation: edit header.html, navigation.css and navigation.js in tobomomo-site. Integrated brand pages are assembled from brand sources by build.py; standalone Topic output remains independent. Desktop chapter sidebar switches to a collapsible directory below 1100px.

New brand content and navigation are maintained in brands.json and rendered by build_brands.py. New pages use new-brand.css. Logos: gimmeshi.png (Ginmeshi), sunspire.png, fruttlab.png; supplied by owner. No product photographs supplied for the new brands.

## Direct file preview

After building, double-click `dist/index.html`. Keep the entire dist folder together so CSS, scripts and brand pages remain available. External images and Google Fonts still require internet. Both file preview and localhost use the same build.

Footer social buttons: edit social.html to replace the example.com demo URLs with official Instagram and Facebook links; remove the Demo links label when ready. Styling is in social.css, shared by all six pages.
