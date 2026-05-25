# README Spark

[English](README.md)

在发布前给 README 做一次快速体检。README Spark 是一个轻量 Python CLI：读取 README，输出简洁的质量分数，并给出最值得优先修复的下一步动作，让 GitHub 首屏更容易被理解。

```text
Launch score: 82/100
Next action: add a screenshot or terminal demo.
```

## 为什么需要它

README 通常是用户决定是否尝试、分享或 Star 项目的第一屏。README Spark 帮维护者快速发现常见发布阻碍：价值不清楚、缺少快速开始、没有示例、信任信号不足、下一步动作不明确等。

## 快速开始

```bash
python -m pip install -e .
python -m readme_spark
python -m readme_spark README.md
```

安装为 editable package 后也可以运行：

```bash
readme-spark README.md
```

## 检查内容

- 项目用途是否能在首屏看懂
- 是否有 Quick Start
- 是否有示例输出或 Demo 信号
- 是否给出发布准备度提示
- 是否提供简短、可执行的改进清单

## 示例输出

```text
Launch score: 82/100
Next action: add a screenshot or terminal demo.
```

## 适合谁

- 准备发布新仓库的开源维护者
- 正在打磨 launch 页面或 GitHub 首屏的独立开发者
- 希望项目更容易被理解的开发者工具作者
- 发布前审查 README 的贡献者

## 设计理念

README Spark 刻意保持小而直接。它不替代人工审美、品牌表达或完整文档审查，只聚焦那些能快速修复、并能提升项目理解速度的问题。

## 开发

```bash
python -m pip install -e .
python -m pytest -q
```

## 许可证

MIT
