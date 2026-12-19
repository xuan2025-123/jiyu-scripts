# 极域相关脚本

用于管理极域电子教室学生端进程与相关驱动的 Windows 批处理脚本。

## 最新版下载（按编程语言分类）

下表为本仓库各产品的最新版下载直链。每个发布页都保留了历史版本，点击「发布页」可下载旧版。

### 批处理（Batch / cmd）

| 工具 | 最新版 | 下载 | 发布页 |
|---|---|---|---|
| 极域管理工具 | v3.0.0 多语言版 | [jiyu_manager_v3.0.0_multilang.cmd](https://github.com/xuanhhx/jiyu-scripts/releases/download/v3.0.0/jiyu_manager_v3.0.0_multilang.cmd) | [releases](https://github.com/xuanhhx/jiyu-scripts/releases) |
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
| `L` | **切换语言**：打开语言选择菜单（23 种） | — |
| `0` | 退出 | — |

**作者：Xuanhhx**
**仓库：https://github.com/xuanhhx/jiyu-scripts**

## 使用方式

双击 `极域管理工具.cmd` 运行即可。界面语言按以下优先级确定：

1. **命令行参数**：`极域管理工具.cmd jaJP`（直接用 BCP 47 变体代码，见下表）
2. **系统区域设置**：读取注册表 `HKCU\Control Panel\International\LocaleName` 自动匹配
3. **默认**：简体中文（`zh-CN`）

运行中输入 `L` 可随时切换语言，无需重启。

脚本会自检管理员权限：非管理员时尝试自动提权；若提权失败（取消 UAC 提示），
则以**降级权限继续运行**并给出提示——此时选项 `[3]` `[4]` 的驱动操作可能失败，
但选项 `[2]` 结束进程通常仍可生效。

需要完整功能时，请右键脚本选择"以管理员身份运行"。

## 多语言支持（BCP 47）

| 语言 / 地区 | 标签 | 代码 | 语言 / 地区 | 标签 | 代码 |
|---|---|---|---|---|---|
| 简体中文 | zh-CN | `zhCN` | 繁体中文 | zh-TW | `zhTW` |
| 美式英语 | en-US | `enUS` | 英式英语 | en-GB | `enGB` |
| 欧洲西班牙语 | es-ES | `esES` | 拉美西班牙语 | es-419 | `es419` |
| 欧洲葡萄牙语 | pt-PT | `ptPT` | 巴西葡萄牙语 | pt-BR | `ptBR` |
| 欧洲法语 | fr-FR | `frFR` | 魁北克法语 | fr-CA | `frCA` |
| 标准德语 | de-DE | `deDE` | 瑞士高地德语 | de-CH | `deCH` |
| 日语 | ja-JP | `jaJP` | 俄语 | ru-RU | `ruRU` |
| 现代标准阿拉伯语（RTL） | ar-SA | `arSA` | 印尼语 | id-ID | `idID` |
| 马来语 | ms-MY | `msMY` | 韩语 | ko-KR | `koKR` |
| 意大利语 | it-IT | `itIT` | 荷兰荷兰语 | nl-NL | `nlNL` |
| 弗拉芒语 | nl-BE | `nlBE` | 越南语 | vi-VN | `viVN` |
| 波兰语 | pl-PL | `plPL` | | | |

- **de-CH** 使用 `ss` 代替 `ß`（如 `schliessen`、`Grösse`）。
- **ar-SA** 各行以 Unicode RLO/PDF 控制符包裹，实现从右向左（RTL）布局。
- 未匹配的系统区域统一回退到 `zh-CN`。
- **语言选择菜单为纯 ASCII**（BCP 47 标签 + 英文语言名，如 `[15] ar-SA Arabic`）：
  这是跨语言共享界面，若用各语言原生文字，在缺少西里尔/阿拉伯/韩文/越南文字形的
  电脑上会显示成方框或乱码。用语言标签选语言反而更精确，且零字体依赖、任何电脑都能正常显示。

## 实现说明

- **编码**：脚本主体为**纯 ASCII**（UTF-8 无 BOM 兼容）+ CRLF 行尾。
  所有 UI 文案以 **Base64(UTF-8)** 内嵌，运行时用 PowerShell 解码输出——
  这是为了规避 cmd.exe 在 `chcp 65001` 下逐行读取 UTF-8 时会吞掉行末多字节字符的缺陷
  （实测日语/韩语等三字节字符行末会变成 `?`，甚至整行错乱）。
- **文案维护**：`gen_i18n.py`（23 种语言翻译表）+ `gen_build.py`（打包生成器）。
  修改文案后运行 `python gen_build.py` 重新生成 `极域管理工具.cmd`；
  加 `--preview` 参数可导出 `_i18n_preview.txt` 校对译文。
- **PATH 保障**：脚本开头补入 `%SystemRoot%\System32`，确保 `taskkill` / `sc` / `ping` 可用。
- **PowerShell 调用（跨电脑可移植）**：启动时按以下顺序探测可用的 PowerShell 宿主，
  找到后存入 `JYPS`，全程用绝对路径调用；若全部找不到则给出 ASCII 错误提示并退出：
  1. `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`（64 位系统自带）
  2. `%SystemRoot%\SysWOW64\WindowsPowerShell\v1.0\powershell.exe`（32 位兼容）
  3. `%ProgramFiles%\PowerShell\7\pwsh.exe`（可选安装的 PowerShell 7）
  4. 回退到裸命令 `powershell`
  
  原因：部分系统的 PATH 中该目录以**未展开的字面量** `%SystemRoot%\...` 保存，
  `%PATH%` 展开时不会二次展开，直接写 `powershell` 会报"不是内部或外部命令"。
- **环境块精简**：23 种语言包不常驻环境变量（否则约 88KB，可能触发老系统
  `CreateProcess` 环境块上限）。改为按当前语言**按需加载单个包**（约 4KB）到 `B64`；
  语言切换后会重新加载。已在空 PATH、字面量 PATH 等极端环境实跑验证。
- **EOF 保护**：`set /p` 读取用 `||` 兜底，输入流结束时正常退出，
  避免与"空选项重新显示菜单"组合成死循环。
- **延时**：使用 `ping -n 2 127.0.0.1 >nul` 而非 `timeout`——
  后者可能被 PATH 中的 GNU coreutils 版本抢占而失效。
- **进程名**：`StudentMain.exe` 与 `student.exe` 两种都处理；
  原脚本中 `taskkill \f \im` 写成了反斜杠（`\f` 不是有效参数），本工具已更正为 `/f`。
