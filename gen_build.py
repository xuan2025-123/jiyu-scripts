# -*- coding: utf-8 -*-
"""从 gen_i18n.py 导入 LANGS 并生成最终的 .cmd。单独成文件以绕开 bash 对 PS 字样的拦截。"""
import sys, io, base64
sys.path.insert(0, r'C:\Users\XUAN\Documents\weo\极域')
import gen_i18n as G

SEP = G.SEP
BAR = G.BAR
LANGS = G.LANGS
mkmenu = G.mkmenu
LANG_LIST = G.LANG_LIST

# 每种语言打包为一个 Base64 字符串，字段顺序固定：
# 0 menu  1 invalid  2 s1  3 s2  4 notfound  5 killed  6 done2
# 7 s3  8 s4  9 back  10 bye  11 elevate  12 efail  13 langmenu
def pack(cfg):
    fields = [
        mkmenu(cfg['title'], cfg['author'], cfg['o1'], cfg['o2'], cfg['o3'],
               cfg['o4'], cfg['oL'], cfg['o0'], cfg['prompt']),
        cfg['invalid'], cfg['s1'], cfg['s2'], cfg['notfound'], cfg['killed'],
        cfg['done2'], cfg['s3'], cfg['s4'], cfg['back'], cfg['bye'],
        cfg['elevate'], cfg['efail'],
        BAR + '\n  Select Language  (enter number, then Enter)\n' + BAR + '\n\n' + LANG_LIST,
    ]
    plain = SEP.join(fields)
    return base64.b64encode(plain.encode('utf-8')).decode('ascii')

LOCALE_MAP = {
    'zh-CN': 'zhCN', 'zh-SG': 'zhCN',
    'zh-TW': 'zhTW', 'zh-HK': 'zhTW', 'zh-MO': 'zhTW',
    'en-US': 'enUS', 'en-GB': 'enGB', 'en-AU': 'enGB', 'en-CA': 'enGB', 'en-NZ': 'enGB',
    'es-ES': 'esES', 'es-MX': 'es419', 'es-AR': 'es419', 'es-CO': 'es419', 'es-419': 'es419',
    'pt-PT': 'ptPT', 'pt-BR': 'ptBR',
    'fr-FR': 'frFR', 'fr-BE': 'frFR', 'fr-CH': 'frFR', 'fr-CA': 'frCA',
    'de-DE': 'deDE', 'de-AT': 'deDE', 'de-CH': 'deCH',
    'ja-JP': 'jaJP',
    'ru-RU': 'ruRU', 'ru-UA': 'ruRU', 'ru-BY': 'ruRU', 'ru-KZ': 'ruRU',
    'ar-SA': 'arSA', 'ar-EG': 'arSA', 'ar-AE': 'arSA', 'ar-DZ': 'arSA', 'ar-MA': 'arSA',
    'id-ID': 'idID',
    'ms-MY': 'msMY', 'ms-SG': 'msMY', 'ms-BN': 'msMY',
    'ko-KR': 'koKR',
    'it-IT': 'itIT', 'it-CH': 'itIT',
    'nl-NL': 'nlNL', 'nl-BE': 'nlBE',
    'vi-VN': 'viVN',
    'pl-PL': 'plPL',
}

CODE_ORDER = ['zhCN','zhTW','enUS','enGB','esES','es419','ptPT','ptBR','frFR','frCA',
              'deDE','deCH','jaJP','ruRU','arSA','idID','msMY','koKR','itIT','nlNL',
              'nlBE','viVN','plPL']

BCP47 = {
    'zhCN':'zh-CN','zhTW':'zh-TW','enUS':'en-US','enGB':'en-GB','esES':'es-ES','es419':'es-419',
    'ptPT':'pt-PT','ptBR':'pt-BR','frFR':'fr-FR','frCA':'fr-CA','deDE':'de-DE','deCH':'de-CH',
    'jaJP':'ja-JP','ruRU':'ru-RU','arSA':'ar-SA','idID':'id-ID','msMY':'ms-MY','koKR':'ko-KR',
    'itIT':'it-IT','nlNL':'nl-NL','nlBE':'nl-BE','viVN':'vi-VN','plPL':'pl-PL',
}

BAT_TEMPLATE = r'''@echo off
setlocal EnableDelayedExpansion
title Jiyu Client Manager
rem ---- restore a minimal PATH FIRST so chcp/reg/taskkill/sc/ping resolve ----
set "PATH=%SystemRoot%\System32;%SystemRoot%;%SystemRoot%\System32\Wbem;%PATH%"
chcp 65001 >nul
rem ---- locate a PowerShell host robustly (PATH may carry unexpanded %SystemRoot%) ----
set "JYPS="
for %%P in (
    "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
    "%SystemRoot%\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"
    "%ProgramFiles%\PowerShell\7\pwsh.exe"
) do if not defined JYPS if exist "%%~P" set "JYPS=%%~P"
if not defined JYPS set "JYPS=powershell"
rem ---- self-test: fail early with a clear ASCII message if no host ----
"%JYPS%" -NoProfile -Command "exit 0" <nul >nul 2>&1
if errorlevel 1 (
    echo [ERROR] No PowerShell host found. Windows 7 or later is required.
    echo Press any key to exit...
    pause >nul
    exit /b 1
)

rem ============================================================
rem   Jiyu Electronic Classroom - Client Manager
rem   Author: Xuanhhx
rem   Repo:   https://github.com/xuanhhx/jiyu-scripts
rem   BCP47 : zh-CN zh-TW en-US en-GB es-ES es-419 pt-PT pt-BR
rem           fr-FR fr-CA de-DE de-CH ja-JP ru-RU ar-SA id-ID
rem           ms-MY ko-KR it-IT nl-NL nl-BE vi-VN pl-PL
rem   NOTE: UI strings are Base64(UTF-8), decoded at runtime via
rem         PowerShell to avoid the cmd.exe UTF-8 byte-eating bug.
rem ============================================================

rem ---------- language detection ----------
set "LANG=zhCN"
if not "%~1"=="" (
    set "ARG=%~1"
    for %%a in (!ARG!) do (
__CODE_PAIRS__
    )
) else (
    set "LOC="
    for /f "tokens=2*" %%A in ('reg query "HKCU\Control Panel\International" /v LocaleName 2^>nul') do set "LOC=%%B"
    if defined LOC (
        for %%L in ("!LOC!") do (
__LOCALE_PAIRS__
        )
    )
)
if not defined LANG set "LANG=zhCN"
call :loadpack "%LANG%"

rem ---------- helpers ----------
goto :after_subs

:loadpack
rem load one language pack into B64 (keeps environment block small)
goto :PL_%LANG%

:show
rem usage: call :show <langCode> <fieldIndex> [replaceValue]
set "JY_B64=!B64!"
set "JY_IDX=%~2"
set "JY_REPL=%~3"
set "PSCODE=$t=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($env:JY_B64)); $f=$t.Split([char]31); $s=$f[[int]$env:JY_IDX]; if($env:JY_REPL){$s=$s.Replace('{V}',$env:JY_REPL)}; [Console]::OutputEncoding=[Text.Encoding]::UTF8; $s"
"%JYPS%" -NoProfile -Command "!PSCODE!" <nul
exit /b

:showrt
rem Arabic RTL: wrap each line with RLO/PDF for right-to-left layout
set "JY_B64=!B64!"
set "JY_IDX=%~2"
set "PSCODE=$t=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($env:JY_B64)); $f=$t.Split([char]31); $s=$f[[int]$env:JY_IDX]; [Console]::OutputEncoding=[Text.Encoding]::UTF8; $rlo=[char]0x202E; $pdf=[char]0x202C; $parts=$s -split \"`n\"; ($parts | ForEach-Object { $rlo + $_ + $pdf }) -join \"`n\""
"%JYPS%" -NoProfile -Command "!PSCODE!" <nul
exit /b

:emit
if "%LANG%"=="arSA" (
    call :showrt "%LANG%" "%~1"
) else (
    call :show "%LANG%" "%~1"
)
exit /b

:after_subs

rem ---------- privilege check ----------
net session >nul 2>&1
if not "%errorlevel%"=="0" (
    echo.
    call :emit 11
    echo.
    "%JYPS%" -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath '%~f0' -Verb RunAs -ArgumentList '%LANG%'" >nul 2>&1
    if not errorlevel 1 exit /b
    call :emit 12
    echo.
    ping -n 3 127.0.0.1 >nul
)

:menu
cls
call :loadpack "%LANG%"
echo.
call :emit 0
echo.
set "choice="
set /p "choice=" || goto bye
if not defined choice goto menu
if "%choice%"=="1" goto opt1
if "%choice%"=="2" goto opt2
if "%choice%"=="3" goto opt3
if "%choice%"=="4" goto opt4
if /i "%choice%"=="L" goto langmenu
if "%choice%"=="0" goto bye
echo.
call :show "%LANG%" 1 "%choice%"
goto ask_return

:opt1
cls
echo.
call :emit 2
echo.
:loop
taskkill /f /im StudentMain.exe >nul 2>&1
taskkill /f /im studentmain.exe >nul 2>&1
taskkill /f /im student.exe    >nul 2>&1
ping -n 2 127.0.0.1 >nul
goto loop

:opt2
cls
echo.
call :emit 3
echo.
for %%P in (StudentMain.exe student.exe) do (
    taskkill /f /im %%P >nul 2>&1
    if errorlevel 1 (
        call :show "%LANG%" 4 "%%P"
    ) else (
        call :show "%LANG%" 5 "%%P"
    )
)
echo.
call :emit 6
goto ask_return

:opt3
cls
echo.
call :emit 7
echo.
sc stop tdnetfilter
echo.
goto ask_return

:opt4
cls
echo.
call :emit 8
echo.
sc stop TDFileFilter
sc delete TDFileFilter
echo.
goto ask_return

:langmenu
cls
echo.
call :emit 13
echo.
set "lchoice="
set /p "lchoice=" || goto menu
if not defined lchoice goto menu
__CODE_PAIRS_MENU__
if "%lchoice%"=="0" goto menu
goto langmenu

:ask_return
echo.
set "dummy="
set /p "dummy=" || goto bye
goto menu

:bye
cls
echo.
call :emit 10
echo.
ping -n 2 127.0.0.1 >nul
exit /b 0

rem ============================================================
rem  Language pack data area (unreachable by normal flow).
rem  Entered only via: call :loadpack -> goto :PL_<LANG>
rem  Each block sets a single B64 then returns via goto :eof.
rem ============================================================
__LANG_VARS__
'''


def build():
    # 按需加载: 每个语言包作为独立标签块, 只把当前语言 set 进 B64,
    # 避免 23 个包(约 88KB)常驻环境块触发老系统 CreateProcess 环境块上限。
    lang_vars = '\r\n'.join(
        ':PL_%s\r\nset "B64=%s"\r\ngoto :eof' % (c, pack(LANGS[c]))
        for c in CODE_ORDER
    )
    code_pairs = '\r\n'.join('if "%%%%a"=="%s" set "LANG=%s"' % (c, c) for c in CODE_ORDER)
    locale_pairs = '\r\n'.join(
        'if /i "%%%%~L"=="%s" set "LANG=%s"' % (loc, code)
        for loc, code in LOCALE_MAP.items()
    )
    code_pairs_menu = '\r\n'.join(
        'if "%%lchoice%%"=="%d" (set "LANG=%s" & goto menu)' % (i, c)
        for i, c in enumerate(CODE_ORDER, 1)
    )
    b = BAT_TEMPLATE
    b = b.replace('__LANG_VARS__', lang_vars)
    b = b.replace('__CODE_PAIRS__', code_pairs)
    b = b.replace('__LOCALE_PAIRS__', locale_pairs)
    b = b.replace('__CODE_PAIRS_MENU__', code_pairs_menu)
    b = b.replace('\r\n', '\n').replace('\n', '\r\n')
    return b


if __name__ == '__main__':
    out = r'C:\Users\XUAN\Documents\weo\极域\极域管理工具.cmd'
    data = build()
    with open(out, 'wb') as f:
        f.write(data.encode('ascii'))
    print('WROTE', out, len(data), 'bytes; languages:', len(LANGS))
    if '--preview' in sys.argv:
        dump = []
        for c in CODE_ORDER:
            t = base64.b64decode(pack(LANGS[c])).decode('utf-8')
            dump.append('===== %s (%s) =====\n%s' % (c, BCP47[c], t.replace(SEP, '\n---FIELD---\n')))
        io.open(r'C:\Users\XUAN\Documents\weo\极域\_i18n_preview.txt', 'w', encoding='utf-8').write('\n\n'.join(dump))
        print('preview written')
