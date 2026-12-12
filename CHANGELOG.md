# 更新日志

所有版本更新遵循 [语义化版本控制](https://semver.org/lang/zh-CN/) 规范。同一版本内多次修改更新既有条目为最终形态，不追加过程记录。

## [1.0.2] - 2026-12-12

- 新增 `get_meta()` 返回 `ModuleMeta`：声明名称、版本、作者、i18n 简介（`rate_limiter.meta.description`，五语已注册）、分组、标签、`min_sdk_version = "2.10.0"` 与 services 空白名单（本模块不对外提供模块间调用服务）。
- `min_sdk_version` 由类属性收敛进 `get_meta()`；`pyproject.toml` 新增 `[tool.erispulse].min_sdk = "2.10.0"` 市场镜像。
- 限流策略、配置键与命令面无变化。

## [1.0.1] - 2026-12-12

- 声明类属性 `min_sdk_version = "2.10.0"`：ErisPulse 低于该版本时加载期报错并跳过本模块。
- 审计确认所用 SDK API（ConfigClass 标量 schema、i18n.register/unregister_domain、on_config_update、event.mark_processed）均在 2.10.0 存在，地板定稿 2.10.0。
