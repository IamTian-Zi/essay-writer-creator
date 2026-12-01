# 用 Python 生成论文图表

## 先确定图要证明什么

| 要传达的发现 | 建议图表 | 需要交代的量 |
| --- | --- | --- |
| 方法是否改善 | 同样本的模型对照表，必要时配分组点图和区间 | 基线、主指标和方向、评估样本量、差值及区间口径 |
| 趋势、预测及失效 | 实测和模型同图，附基线。按需加区间带和残差分图 | 时间、单位、训练截止及预测区间类型。缺测处断线，异常不用平滑隐藏 |
| 分类或排序能否支撑行动 | PR 曲线、混淆矩阵、校准图或 Top-K 命中曲线 | 正类定义、类别数、评估划分、阈值和调查预算 |
| 参数或权重如何改变结论 | 灵敏度曲线、双色翻转图或二维情景热图 | 基准设定、扰动范围、指标单位及决策翻转点 |
| 比例、组成及空间差异 | 分组点图、百分比堆叠或同色标地图 | 组大小、分母或地理边界、缺测、相同尺度 |
| 自定义特征或跨问衔接 | 用 Matplotlib 绘制计算示例或小型流程图 | 标出输入、变换、单位和交付的变量 |

## 编制与核查

1. 从项目内数据或已验证输出读入必要字段，以显式键合并和排序。核对粒度、筛选、计数与缺失。表格和图尽量共用已核对的聚合结果，将绘图用值保存为 CSV 或沿用现成的结果文件。
2. 优先使用 Matplotlib。森林图、校准图及空间图可以使用适合的 Python 包组织数据，图件由可运行脚本产生。非交互式环境可在导入 `pyplot` 之前选择 `Agg` 后端。
3. 采用一致的线宽、字体、颜色、单位及尺度。线型、点形和标注共同区分系列。用轴标题说明单位。连续量采用一致且含义清楚的颜色映射，比较图共用合理尺度。影响读数的非零轴起点和变换在轴上可识别。
4. 以最终排版尺寸渲染并检查字号、图例、中文和负号、截断、重叠及灰度可分辨度。线图可导出矢量 PDF 供 LaTeX 使用，同时留高分辨率 PNG 用于预览或 Word。特殊格式按模板要求选择。将图件路径和生成脚本写入证据工作表。

## 可复用的图形代码

将 [paper_figures.py](../scripts/paper_figures.py) 放在项目绘图脚本同目录，或从其所在目录导入。辅助函数依赖 `matplotlib`。按每张图的实际证据选图形，模型指标和区间在绘图前计算。以下用真实结果表列名的约定演示时间预测图，列名、单位和输出路径按当前项目调整。

```python
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from paper_figures import paper_style, save_figure

data = pd.read_csv(Path("results") / "predictions.csv", parse_dates=["date"])
data = data.sort_values("date")
if data["date"].isna().any() or data["date"].duplicated().any():
    raise ValueError("This single-series figure requires one row per date.")

with paper_style(language="en"):
    fig, ax = plt.subplots(figsize=(6.2, 3.1))
    ax.plot(data["date"], data["observed"], label="Observed", color="#222222")
    ax.plot(data["date"], data["baseline"], label="Baseline", linestyle=":")
    ax.plot(data["date"], data["prediction"], label="Model", linestyle="--")
    ax.set(xlabel="Date", ylabel="Daily reports (count)")
    ax.legend()
    save_figure(fig, Path("figures") / "heldout_forecast")
    plt.close(fig)
```

对中文图使用 `paper_style(language="zh")`，脚本会选用已安装的常见中文字体。已有指定字体时传入 `font_family`。如需预测区间，核对上下界、数据对齐和统计口径后再用 `fill_between` 绘制。图注说明评估范围、模型区别及区间类型，正文写明图所支持的发现。
