<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/hero-v8-mobile.svg" />
    <img src="assets/hero-v8.svg" width="100%" alt="dedehorse 的像素实验室：智能车、代码、电路与数学模型" />
  </picture>
</p>

中南大学自动化本科生。主要做嵌入式控制、FPGA 和数学建模。

## 精选项目

### 01 / [TC387 智能车：无线遥测与在线调参](https://github.com/dedehorse/21th-smart-car-vofa)
摄像头识别赛道，控制环驱动车模。我用 VOFA+ 看实时波形，也能在线调整 PID、基础速度和目标偏航角。仓库里有控制框图、工程目录和调参说明。

↳ [三串级控制实验](https://github.com/dedehorse/21th-smart-car-three-cascade-loop)：把方向/角度、角速度和轮速拆成三层控制。完整实车验证待完成。

### 02 / [FPGA 实验器材核对](https://github.com/dedehorse/fpga-equipment-check)
用安路 EG4S20 做器材介绍、取用核对和归还评分。仓库提供 RTL 源码和 Flash 镜像；三个阶段已编译，时序收敛和完整实板联动仍待验证。

### 03 / [MathModel Unified](https://github.com/dedehorse/mathmodel-unified)
把读题建模、可复现求解、出图、论文和终审整理成一个 Codex skill。可以跑完整流程，也可以只做一环，比如检查论文里的数字能不能追溯到计算结果。

<details>
<summary>其他项目与进行中的实验</summary>

- **智能车**：复盘 TC387 工程，拆开检查感知、控制和遥测接口。
- **STM32**：做过 H7R3 摄像头采集、LCD 显示实验和端侧手写识别。
- **数模**：做过电池退化与寿命预测、微网调控、复杂地形车机协同配送。
- **课程实验**：[CEG 和弦的傅里叶变换与采样率分析](https://github.com/dedehorse/ceg-fourier-report)。

</details>

*Code, circuits & curiosity.*
