# 公开项目索引

个人公开项目索引，收录校园工具、数学、图形、仿真和游戏，支持分类筛选与搜索。

索引页按 **工具 → 数学 → 图形 → 仿真 → 游戏** 排序，工具类置顶。

在线：<https://wtsswt.github.io/projects/>
视觉规范：[图纸风格视觉规范.md](图纸风格视觉规范.md)

## 使用

点击标题旁的「数字杂货铺」进入[像素小店](https://wtsswt.github.io/digital-shop/)，换个方式浏览项目。

按 `/` 聚焦搜索框，可按编号、中英文名称、仓库名、常用别名、类别和简介搜索，空格分隔的关键词需同时匹配。返回本页时恢复本次筛选，搜索词不写入网址。搜索与分类可叠加，右侧显示匹配数和总数。点击卡片打开项目，点击「源码」单独访问仓库。页面跟随系统明暗模式。

## 分类原则

| 类别 | `data-cat` | 收录标准 |
| --- | --- | --- |
| 工具 | `tools` | 解决具体事务的页面或脚本：校园信息、成绩测算、日常小件 |
| 数学 | `math` | 公式、逼近、题库类学习页面 |
| 图形 | `graphics` | 以渲染 / 几何可视化为核心的页面 |
| 仿真 | `sim` | 有物理模型驱动的可交互场景 |
| 游戏 | `game` | 有输赢或得分机制 |

## 收录

| # | 项目 | 类别 | 在线页面 |
| --- | --- | --- | --- |
| 01 | [cau-guide](https://github.com/wtsswt/cau-guide) | 工具 | [打开](https://wtsswt.github.io/cau-guide/) |
| 02 | [cau-logistics-lookup](https://github.com/wtsswt/cau-logistics-lookup) | 工具 | [打开](https://wtsswt.github.io/cau-logistics-lookup/) |
| 03 | [pe-score-calculator](https://github.com/wtsswt/pe-score-calculator) | 工具 | [打开](https://wtsswt.github.io/pe-score-calculator/) |
| 04 | [cau-freshman-pe-score-calculator](https://github.com/wtsswt/cau-freshman-pe-score-calculator) | 工具 | [打开](https://wtsswt.github.io/cau-freshman-pe-score-calculator/) |
| 05 | [seats-rotation-50-51](https://github.com/wtsswt/seats-rotation-50-51) | 工具 | —（Python 脚本） |
| 06 | [minimal-clock](https://github.com/wtsswt/minimal-clock) | 工具 | [打开](https://wtsswt.github.io/minimal-clock/) |
| 07 | [digital-shop](https://github.com/wtsswt/digital-shop) | 工具 | [打开](https://wtsswt.github.io/digital-shop/) |
| 08 | [ip-check](https://github.com/wtsswt/ip-check) | 工具 | [打开](https://wtsswt.github.io/ip-check/) |
| 09 | [taylor-lab](https://github.com/wtsswt/taylor-lab) | 数学 | [打开](https://wtsswt.github.io/taylor-lab/) |
| 10 | [calculus-cheatsheet](https://github.com/wtsswt/calculus-cheatsheet) | 数学 | [打开](https://wtsswt.github.io/calculus-cheatsheet/) |
| 11 | [metaball-liquid](https://github.com/wtsswt/metaball-liquid) | 图形 | [打开](https://wtsswt.github.io/metaball-liquid/) |
| 12 | [section-lab](https://github.com/wtsswt/section-lab) | 图形 | [打开](https://wtsswt.github.io/section-lab/) |
| 13 | [verlet-sandbox](https://github.com/wtsswt/verlet-sandbox) | 仿真 | [打开](https://wtsswt.github.io/verlet-sandbox/) |
| 14 | [physics-playground](https://github.com/wtsswt/physics-playground) | 仿真 | [打开](https://wtsswt.github.io/physics-playground/) |
| 15 | [helix-jump](https://github.com/wtsswt/helix-jump) | 游戏 | [打开](https://wtsswt.github.io/helix-jump/) |

## 维护

新增项目时，在 `index.html` 的 `.grid` 里按类别插入一个 `<article class="card">`，并同步更新上表。

- **编号**：全站连续编号（01—15），筛选后留空号是正常的。
- **插入位置**：同类相邻，跨类按上表顺序，工具类永远在最前。
- **`data-cat`**：必须与筛选按钮的 `data-filter` 一致，否则计数与筛选都会漏掉。

卡片结构：

```html
<article class="card" data-cat="tools">
  <div class="card-top"><span class="no">14</span><p class="cat">工具</p></div>
  <h2>项目名</h2>
  <p class="en">Project Name</p>
  <p class="desc">一句话简介。</p>
  <div class="links">
    <a class="btn primary" href="https://wtsswt.github.io/xxx/">打开页面<span class="arw">↗</span></a>
    <a class="btn ghost" href="https://github.com/wtsswt/xxx" aria-label="项目名 源代码">源码</a>
  </div>
</article>
```

筛选按钮上的数量、标题栏的收录数与类别数、工具栏计数均由脚本按卡片自动统计，无需手动维护。筛选按钮中的数字是脚本运行前的备用值；新增项目时同步更新，避免脚本未运行时显示旧数。新增类别时补一个 `<button class="chip" data-filter="xxx">` 即可。

源码链接虽然有可见文字“源码”，`aria-label` 还补上项目名，方便读屏用户区分卡片中多个名称相同的链接。

## 本地预览

```bash
python3 -m http.server 8000
```


发布前运行 `python3 check.py` 对照卡片编号、链接和分类数量。

## 访问统计和本地检查

联网时加载百度统计，用来了解索引访问情况。断网或拦截脚本时，已保存的索引仍能搜索和筛选。打开远端项目需要网络。搜索条件随浏览历史恢复，和访问统计分开。

另可用 Python 3、Playwright 和 Chromium 运行 `python3 check_interactions.py`。将 helix-jump、taylor-lab、physics-playground、verlet-sandbox 放在与本仓库同级的目录。检查固定种子穿层、80 阶展开与奇点提示、双摆暂停和布料转屏。日常目录检查仍单独运行 `python3 check.py`。
