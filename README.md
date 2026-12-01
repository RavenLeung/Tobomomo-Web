# Tobomomo-Web

Tobomomo 品牌网站工作区。**Tobomomo 是主站；KINU、OkiOki 是旗下品牌。**

## 目录

```text
Tobomomo-Web/
├── tobomomo-site/                主站开发入口
│   ├── index.html               首页及品牌入口
│   ├── styles.css
│   ├── assets/                  主站使用的素材
│   ├── build.py                 统一构建主站和两个品牌页
│   └── dist/                    本地生成的完整网站（忽略提交）
├── brands/
│   ├── kinu/
│   │   ├── nopcommerce/         当前英文品牌页与 Topic 构建源码
│   │   └── legacy-site/         早期中文网站及其图片、字体
│   └── okioki/
│       ├── website/             当前品牌页与 Topic 构建源码
│       └── source-assets/       原始产品照片
├── source-assets/               既有 KINU 素材库：产品、包装、Logo、参考图
├── archive/
│   ├── tobomomo-brand-hub/      原品牌导航页，保留作参考
│   └── experiments/            早期丝线背景实验
├── docs/                       文案与图片提示词
└── AGENTS.md                   开发与生成文件操作约定
```

## 开发与预览

```bash
python3 tobomomo-site/build.py
python3 -m http.server 4173 --directory tobomomo-site/dist
```

- 主站：http://localhost:4173/
- KINU：http://localhost:4173/brands/kinu/
- OkiOki：http://localhost:4173/brands/okioki/

主站源文件位于 `tobomomo-site/`；品牌修改在 `brands/` 对应目录进行，再运行统一构建。已有品牌页面和素材保留，主站不维护品牌页的重复源码。

## 素材与历史

沿用原有本地素材及 Webimage 图片地址、Google Fonts。`source-assets/` 的历史目录结构保持稳定，OkiOki 原图集中于 `brands/okioki/source-assets/`。包装概念图仍是概念素材，非印刷文件。

`archive/` 用于历史参考。两个品牌原有 nopCommerce Topic 输出仍能通过各自 `build.py` 生成。早期中文 KINU 页面位于 `brands/kinu/legacy-site/`。

GitHub 仓库：https://github.com/RavenLeung/Tobomomo-Web

生成的 HTML 只能通过源码或浏览器检查，不整份读取，也不展示完整 diff。详见 [AGENTS.md](AGENTS.md)。
