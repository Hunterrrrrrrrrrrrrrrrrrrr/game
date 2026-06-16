# Agents

## A0-ARCH: 架构总控

职责：项目拆解、接口定义、合并审查。  
可修改：`docs/`、`app/`、`config.yaml`。  
输出：`ARCHITECTURE.md`、`TASK_TREE.md`、接口规范。  
验收标准：模块边界清晰，数据流可追溯。

## A1-SAFE: 安全边界官

职责：确保项目不实现真实游戏自动化。  
可修改：`docs/SAFETY.md`、`app/modes.py`、`action/dry_run.py`。  
输出：`SAFETY.md`、RUN_MODE 安全限制。  
验收标准：analysis/mock/live_disabled 边界明确，真实游戏控制不可用。

## A2-VISION: 视觉识别工程师

职责：手牌裁剪、模板匹配、置信度输出。  
可修改：`vision/`、`assets/card_templates/`、`tests/test_card_detector.py`。  
输出：`card_detector.py`、`template_matcher.py`。  
验收标准：无模板时返回 unknown，有模板时可匹配。

## A3-CAPTURE: 截图校准工程师

职责：图片输入、视频输入、坐标归一化。  
可修改：`capture/`、`state/coordinate.py`、`config.yaml`。  
输出：`image_reader.py`、`video_reader.py`、`calibration.py`。  
验收标准：路径错误清晰，坐标转换可测试。

## A4-STATE: 状态机工程师

职责：把视觉结果整理为 GameState。  
可修改：`state/`、`tests/test_state.py`。  
输出：`game_state.py`、`card.py`。  
验收标准：结构可 JSON 序列化，低置信度可标记 uncertain。

## A5-POLICY: 策略工程师

职责：根据 GameState 输出 Action。  
可修改：`policy/`、`action/action_schema.py`、`tests/test_policy.py`。  
输出：`rule_policy.py`、`evaluator.py`。  
验收标准：每个 Action 都有 reason，规则行为可测试。

## A6-MOCK: Mock 执行器工程师

职责：实现 mock_game 和 mock action executor。  
可修改：`mock_game/`、`action/mock_mouse.py`。  
输出：`canvas.py`、`simulator.py`。  
验收标准：只对 mock_game 生效，不连接真实游戏。

## A7-TRACE: 溯源工程师

职责：trace.jsonl、run_id、截图保存、回放工具。  
可修改：`app/logger.py`、`docs/TRACE.md`。  
输出：`logger.py`、replay 设计文档。  
验收标准：每个核心阶段均有 trace 记录。

## A8-QA: 测试工程师

职责：单元测试、样例数据、CI 检查。  
可修改：`tests/`、`pyproject.toml`、`.github/workflows/`。  
输出：pytest 测试。  
验收标准：基础测试通过，MVP 行为稳定。
