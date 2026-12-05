# 公开项目索引

列出全部公开项目，按数学 / 图形 / 仿真 / 工具 / 游戏分类筛选。

在线：<https://wtsswt.github.io/projects/>

## 收录

| 项目 | 类别 | 在线页面 |
| --- | --- | --- |
| [taylor-lab](https://github.com/wtsswt/taylor-lab) | 数学 | [打开](https://wtsswt.github.io/taylor-lab/) |
| [calculus-cheatsheet](https://github.com/wtsswt/calculus-cheatsheet) | 数学 | [打开](https://wtsswt.github.io/calculus-cheatsheet/) |
| [metaball-liquid](https://github.com/wtsswt/metaball-liquid) | 图形 | [打开](https://wtsswt.github.io/metaball-liquid/) |
| [section-lab](https://github.com/wtsswt/section-lab) | 图形 | [打开](https://wtsswt.github.io/section-lab/) |
| [verlet-sandbox](https://github.com/wtsswt/verlet-sandbox) | 仿真 | [打开](https://wtsswt.github.io/verlet-sandbox/) |
| [physics-playground](https://github.com/wtsswt/physics-playground) | 仿真 | [打开](https://wtsswt.github.io/physics-playground/) |
| [cau-guide](https://github.com/wtsswt/cau-guide) | 工具 | [打开](https://wtsswt.github.io/cau-guide/) |
| [cau-logistics-lookup](https://github.com/wtsswt/cau-logistics-lookup) | 工具 | [打开](https://wtsswt.github.io/cau-logistics-lookup/) |
| [pe-score-calculator](https://github.com/wtsswt/pe-score-calculator) | 工具 | [打开](https://wtsswt.github.io/pe-score-calculator/) |
| [cau-freshman-pe-score-calculator](https://github.com/wtsswt/cau-freshman-pe-score-calculator) | 工具 | [打开](https://wtsswt.github.io/cau-freshman-pe-score-calculator/) |
| [seats-rotation-50-51](https://github.com/wtsswt/seats-rotation-50-51) | 工具 | —（Python 脚本） |
| [minimal-clock](https://github.com/wtsswt/minimal-clock) | 工具 | [打开](https://wtsswt.github.io/minimal-clock/) |
| [helix-jump](https://github.com/wtsswt/helix-jump) | 游戏 | [打开](https://wtsswt.github.io/helix-jump/) |

## 维护

新增项目时，在 `index.html` 的 `.grid` 里追加一个 `<article class="card">`，并同步更新上表。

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

筛选按钮上的数量、标题栏的收录数与类别数、右上角计数均由脚本按卡片自动统计，无需手动改。新增类别时补一个 `<button class="chip" data-filter="xxx">` 即可。

## 本地预览

```bash
python3 -m http.server 8000
```
