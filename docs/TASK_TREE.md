# Task Tree

```text
ROOT: CARDVISION-LAB
│
├── T0: 项目初始化
│   ├── T0.1 创建目录结构
│   ├── T0.2 创建 config.yaml
│   └── T0.3 创建 main.py
│
├── T1: 输入层
│   ├── T1.1 图片输入
│   ├── T1.2 视频输入
│   ├── T1.3 安全窗口截图 stub
│   └── T1.4 坐标校准
│
├── T2: 视觉识别
│   ├── T2.1 手牌区域裁剪
│   ├── T2.2 卡槽切分
│   ├── T2.3 模板匹配
│   └── T2.4 置信度输出
│
├── T3: 状态建模
│   ├── T3.1 Card 数据结构
│   ├── T3.2 GameState 数据结构
│   └── T3.3 低置信度处理
│
├── T4: 策略层
│   ├── T4.1 RulePolicy
│   ├── T4.2 ActionSchema
│   └── T4.3 Reason 输出
│
├── T5: Mock 执行
│   ├── T5.1 mock_game canvas
│   ├── T5.2 mock executor
│   └── T5.3 dry-run mode
│
├── T6: 溯源系统
│   ├── T6.1 trace.jsonl
│   ├── T6.2 run_id
│   ├── T6.3 保存截图
│   └── T6.4 replay 工具
│
└── T7: 集成测试
    ├── T7.1 单帧 pipeline
    ├── T7.2 多帧 replay
    └── T7.3 mock 策略演示
```
