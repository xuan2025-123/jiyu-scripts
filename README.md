# 极域相关脚本

用于管理极域电子教室学生端进程与相关驱动的 Windows 批处理脚本。

## 最新版下载（按编程语言分类）

下表为本仓库各产品的最新版下载直链。每个发布页都保留了历史版本，点击「发布页」可下载旧版。

### 批处理（Batch / cmd）

| 工具 | 最新版 | 下载 | 发布页 |
|---|---|---|---|
| 极域管理工具 v2.0.0 | v2.0.0 | [jiyu_manager_v2.0.0.cmd](https://github.com/xuanhhx/jiyu-scripts/releases/download/v2.0.0/jiyu_manager_v2.0.0.cmd) | [releases](https://github.com/xuanhhx/jiyu-scripts/releases) |
| 极域脚本合集 v1.0.0 | v1.0.0 | [jiyu_scripts_v1.0.0_6scripts.zip](https://github.com/xuanhhx/jiyu-scripts/releases/download/v1.0.0/jiyu_scripts_v1.0.0_6scripts.zip) | [releases](https://github.com/xuanhhx/jiyu-scripts/releases) |

> 全仓库、全语言的最新版汇总见 [weo 仓库 README](https://github.com/xuanhhx/weo#最新版下载按编程语言分类)。

## 脚本

| 文件 | 说明 |
|---|---|
| `极域管理工具.cmd` | 菜单式整合工具，合并了原先分散的 6 个批处理 |

## 功能菜单

| 选项 | 功能 | 对应原脚本 |
|---|---|---|
| `1` | **关闭极域**：持续监视并结束学生端进程（教师端显示"断开"） | `关极域(但教师端显示断开).cmd` |
| `2` | **解除极域**：一次性结束学生端进程 | `解除极域1/2/3关极域(但教师端显示断开).cmd` |
| `3` | **停止网页过滤驱动**：`sc stop tdnetfilter` | `网页.cmd` |
| `4` | **卸载 TDFileFilter 驱动**：`sc stop` + `sc delete` | `卸载TDFileFilter驱动.cmd` |
| `0` | 退出 | — |

**作者：Xuan**

## 使用方式

双击 `极域管理工具.cmd` 运行即可。

脚本会自检管理员权限：非管理员时尝试自动提权；若提权失败（取消 UAC 提示），
则以**降级权限继续运行**并给出提示——此时选项 `[3]` `[4]` 的驱动操作可能失败，
但选项 `[2]` 结束进程通常仍可生效。

需要完整功能时，请右键脚本选择"以管理员身份运行"。

## 实现说明

- **编码**：GBK（简体中文 ANSI 代码页）+ CRLF 行尾。
  cmd.exe 不支持带 BOM 的 UTF-8 批处理（BOM 会被当作命令的一部分，导致 `@echo off` 失效）。
- **PATH 保障**：脚本开头补入 `%SystemRoot%\System32`，确保 `taskkill` / `sc` / `ping` 可用。
- **EOF 保护**：`set /p` 读取用 `||` 兜底，输入流结束时正常退出，
  避免与"空选项重新显示菜单"组合成死循环。
- **延时**：使用 `ping -n 2 127.0.0.1 >nul` 而非 `timeout`——
  后者可能被 PATH 中的 GNU coreutils 版本抢占而失效。
- **进程名**：`StudentMain.exe` 与 `student.exe` 两种都处理；
  原脚本中 `taskkill \f \im` 写成了反斜杠（`\f` 不是有效参数），本工具已更正为 `/f`。
