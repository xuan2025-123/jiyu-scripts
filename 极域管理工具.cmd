@echo off
setlocal

rem ============================================================
rem   极域电子教室 学生端管理工具
rem   作者：Xuan
rem
rem   合并自原先分散的 6 个批处理：
rem     关极域(但教师端显示断开).cmd
rem     解除极域1关极域(但教师端显示断开).cmd
rem     解除极域2关极域(但教师端显示断开).cmd
rem     解除极域3关极域(但教师端显示断开).cmd
rem     网页.cmd
rem     卸载TDFileFilter驱动.cmd
rem ============================================================

title 极域管理工具

rem 保证系统内置命令可用（taskkill / sc / ping 均位于 System32）
set "PATH=%SystemRoot%\System32;%SystemRoot%;%PATH%"

rem ---------- 管理员权限自检与自提权 ----------
rem 说明：停止/删除驱动服务需要管理员权限；
rem       结束学生端进程（taskkill）在普通权限下通常也能生效。
net session >nul 2>&1
if not "%errorlevel%"=="0" (
    echo.
    echo   [!] 当前不是管理员权限，正在尝试以管理员身份重新运行...
    echo.
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath '%~f0' -Verb RunAs" >nul 2>&1
    if not errorlevel 1 (
        rem 提权成功，已在新窗口启动管理员实例，本窗口退出
        exit /b
    )
    echo   [X] 提权失败（可能已取消 UAC 提示）。
    echo       将以降级权限继续运行：选项 [3] [4] 可能失败，
    echo       建议右键本文件选择"以管理员身份运行"以获得完整功能。
    echo.
    ping -n 3 127.0.0.1 >nul
)

rem ---------- 主菜单 ----------
:menu
cls
echo.
echo  ============================================================
echo            极域电子教室 学生端管理工具
echo                   作者：Xuan
echo  ============================================================
echo.
echo    [1]  关闭极域            持续监视并结束学生端进程
echo    [2]  解除极域            一次性结束学生端进程
echo    [3]  停止网页过滤驱动        sc stop tdnetfilter
echo    [4]  卸载 TDFileFilter 驱动   sc stop + sc delete
echo    [0]  退出
echo.
set "choice="
set /p "choice=请输入编号后回车：" || goto bye
if not defined choice goto menu

if "%choice%"=="1" goto opt1
if "%choice%"=="2" goto opt2
if "%choice%"=="3" goto opt3
if "%choice%"=="4" goto opt4
if "%choice%"=="0" goto bye
echo.
echo   [!] 无效的选项 "%choice%"。
goto ask_return

rem ---------- [1] 关闭极域（循环监视）----------
:opt1
cls
echo.
echo  ============================================================
echo   [1] 关闭极域 —— 持续监视并结束学生端进程
echo  ============================================================
echo.
echo   教师端会显示学生端"断开"。按 Ctrl+C 可中断本模式。
echo.
:loop
taskkill /f /im StudentMain.exe >nul 2>&1
taskkill /f /im studentmain.exe >nul 2>&1
taskkill /f /im student.exe    >nul 2>&1
ping -n 2 127.0.0.1 >nul
goto loop

rem ---------- [2] 解除极域（一次性）----------
:opt2
cls
echo.
echo  ============================================================
echo   [2] 解除极域 —— 一次性结束学生端进程
echo  ============================================================
echo.
for %%P in (StudentMain.exe student.exe) do (
    taskkill /f /im %%P >nul 2>&1
    if errorlevel 1 (
        echo     - 未找到进程 %%P
    ) else (
        echo     [OK] 已结束进程 %%P
    )
)
echo.
echo   完成。教师端会显示学生端"断开"。
goto ask_return

rem ---------- [3] 停止网页过滤驱动 ----------
:opt3
cls
echo.
echo  ============================================================
echo   [3] 停止网页过滤驱动 (tdnetfilter)
echo  ============================================================
echo.
sc stop tdnetfilter
echo.
echo   状态：sc query tdnetfilter 可查看服务当前状态
goto ask_return

rem ---------- [4] 卸载 TDFileFilter 驱动 ----------
:opt4
cls
echo.
echo  ============================================================
echo   [4] 卸载 TDFileFilter 驱动
echo  ============================================================
echo.
echo   注意：驱动正在被极域程序使用时，停止可能失败。
echo.
sc stop TDFileFilter
sc delete TDFileFilter
echo.
echo   如提示服务被标记为删除但仍存在，重启系统后即完全移除。
goto ask_return

rem ---------- 返回主菜单 ----------
:ask_return
echo.
set "dummy="
set /p "dummy=按回车键返回主菜单..." || goto bye
goto menu

rem ---------- 退出 ----------
:bye
cls
echo.
echo   感谢使用，再见。
echo.
ping -n 2 127.0.0.1 >nul
exit /b 0
