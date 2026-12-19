# -*- coding: utf-8 -*-
"""
极域管理工具 多语言文案生成器
为 gen 出的 极域管理工具.cmd 生成 23 种 BCP47 语言的内嵌 Base64 文案表。
脚本主体保持纯 ASCII，运行时用 PowerShell 解码输出，规避 cmd 在 UTF-8 代码页下吞字节的缺陷。
"""
import base64

SEP = "\x1f"  # 字段分隔符 (Unit Separator)，不会出现在文案中

def mkmenu(title, author, o1, o2, o3, o4, oL, o0, prompt):
    return (
        "============================================================\n"
        f"          {title}\n"
        f"               {author}: Xuanhhx\n"
        "      https://github.com/xuanhhx/jiyu-scripts\n"
        "============================================================\n\n"
        f"  [1]  {o1}\n"
        f"  [2]  {o2}\n"
        f"  [3]  {o3}\n"
        f"  [4]  {o4}\n"
        f"  [L]  {oL}\n"
        f"  [0]  {o0}\n\n"
        f"{prompt}\n"
    )

# 语言选择菜单统一用纯 ASCII（BCP47 标签 + 英文语言名）。
# 原因：控制台字体在缺少西里尔/阿拉伯/韩文/越南文字形的电脑上会把这些语言名
# 显示成方框或乱码（截图所见），而语言选择菜单是跨语言共享界面，必须零字体依赖。
# 顺序须与 gen_build.py 的 CODE_ORDER 完全一致。
_LANG_NAMES = [
    ("zh-CN", "Chinese (Simplified)"),
    ("zh-TW", "Chinese (Traditional)"),
    ("en-US", "English (US)"),
    ("en-GB", "English (UK)"),
    ("es-ES", "Spanish (Spain)"),
    ("es-419", "Spanish (Latin America)"),
    ("pt-PT", "Portuguese (Portugal)"),
    ("pt-BR", "Portuguese (Brazil)"),
    ("fr-FR", "French (France)"),
    ("fr-CA", "French (Canada)"),
    ("de-DE", "German (Germany)"),
    ("de-CH", "German (Swiss)"),
    ("ja-JP", "Japanese"),
    ("ru-RU", "Russian"),
    ("ar-SA", "Arabic"),
    ("id-ID", "Indonesian"),
    ("ms-MY", "Malay"),
    ("ko-KR", "Korean"),
    ("it-IT", "Italian"),
    ("nl-NL", "Dutch (Netherlands)"),
    ("nl-BE", "Dutch (Belgium)"),
    ("vi-VN", "Vietnamese"),
    ("pl-PL", "Polish"),
]


def _build_lang_list():
    rows = []
    for i in range(0, len(_LANG_NAMES), 2):
        cells = []
        for k in (i, i + 1):
            if k < len(_LANG_NAMES):
                tag, name = _LANG_NAMES[k]
                cells.append("  [%d] %-7s %s" % (k + 1, tag, name))
        rows.append(cells[0].ljust(38) + cells[1] if len(cells) == 2 else cells[0])
    rows.append("  [0]  Back / Exit")
    return "\n".join(rows) + "\n"


LANG_LIST = _build_lang_list()

LANGS = {}

def add(code, title, author, o1, o2, o3, o4, oL, o0, prompt, invalid,
        s1, s2, notfound, killed, done2, s3, s4, back, bye, elevate, efail, langtitle):
    LANGS[code] = dict(
        title=title, author=author, o1=o1, o2=o2, o3=o3, o4=o4, oL=oL, o0=o0,
        prompt=prompt, invalid=invalid, s1=s1, s2=s2, notfound=notfound,
        killed=killed, done2=done2, s3=s3, s4=s4, back=back, bye=bye,
        elevate=elevate, efail=efail, langtitle=langtitle,
    )

BAR = "============================================================"

# 1 zh-CN
add("zhCN", "\u6781\u57df\u7535\u5b50\u6559\u5ba4 \u5b66\u751f\u7aef\u7ba1\u7406\u5de5\u5177", "\u4f5c\u8005",
    "\u5173\u95ed\u6781\u57df  \u6301\u7eed\u76d1\u89c6\u5e76\u7ed3\u675f\u5b66\u751f\u7aef\u8fdb\u7a0b",
    "\u89e3\u9664\u6781\u57df  \u4e00\u6b21\u6027\u7ed3\u675f\u5b66\u751f\u7aef\u8fdb\u7a0b",
    "\u505c\u6b62\u7f51\u9875\u8fc7\u6ee4\u9a71\u52a8  sc stop tdnetfilter",
    "\u5378\u8f7d TDFileFilter \u9a71\u52a8  sc stop + sc delete",
    "\u5207\u6362\u8bed\u8a00", "\u9000\u51fa", "\u8bf7\u8f93\u5165\u7f16\u53f7\u540e\u56de\u8f66\uff1a",
    '  [!] \u65e0\u6548\u7684\u9009\u9879 "{V}"\u3002',
    BAR+"\n  [1] \u5173\u95ed\u6781\u57df \u2014\u2014 \u6301\u7eed\u76d1\u89c6\u5e76\u7ed3\u675f\u5b66\u751f\u7aef\u8fdb\u7a0b\n"+BAR+"\n\n  \u6559\u5e08\u7aef\u4f1a\u663e\u793a\u5b66\u751f\u7aef\u201c\u65ad\u5f00\u201d\u3002\u6309 Ctrl+C \u53ef\u4e2d\u65ad\u672c\u6a21\u5f0f\u3002",
    BAR+"\n  [2] \u89e3\u9664\u6781\u57df \u2014\u2014 \u4e00\u6b21\u6027\u7ed3\u675f\u5b66\u751f\u7aef\u8fdb\u7a0b\n"+BAR,
    "    - \u672a\u627e\u5230\u8fdb\u7a0b {V}", "    [OK] \u5df2\u7ed3\u675f\u8fdb\u7a0b {V}",
    '  \u5b8c\u6210\u3002\u6559\u5e08\u7aef\u4f1a\u663e\u793a\u5b66\u751f\u7aef\u201c\u65ad\u5f00\u201d\u3002',
    BAR+"\n  [3] \u505c\u6b62\u7f51\u9875\u8fc7\u6ee4\u9a71\u52a8 (tdnetfilter)\n"+BAR+"\n\n  \u72b6\u6001\uff1asc query tdnetfilter \u53ef\u67e5\u770b\u670d\u52a1\u5f53\u524d\u72b6\u6001",
    BAR+"\n  [4] \u5378\u8f7d TDFileFilter \u9a71\u52a8\n"+BAR+"\n\n  \u6ce8\u610f\uff1a\u9a71\u52a8\u6b63\u5728\u88ab\u6781\u57df\u7a0b\u5e8f\u4f7f\u7528\u65f6\uff0c\u505c\u6b62\u53ef\u80fd\u5931\u8d25\u3002\n\n  \u5982\u63d0\u793a\u670d\u52a1\u88ab\u6807\u8bb0\u4e3a\u5220\u9664\u4f46\u4ecd\u5b58\u5728\uff0c\u91cd\u542f\u7cfb\u7edf\u540e\u5373\u5b8c\u5168\u79fb\u9664\u3002",
    "\u6309\u56de\u8f66\u952e\u8fd4\u56de\u4e3b\u83dc\u5355...", "  \u611f\u8c22\u4f7f\u7528\uff0c\u518d\u89c1\u3002",
    "  [!] \u5f53\u524d\u4e0d\u662f\u7ba1\u7406\u5458\u6743\u9650\uff0c\u6b63\u5728\u5c1d\u8bd5\u4ee5\u7ba1\u7406\u5458\u8eab\u4efd\u91cd\u65b0\u8fd0\u884c...",
    '  [X] \u63d0\u6743\u5931\u8d25\uff08\u53ef\u80fd\u5df2\u53d6\u6d88 UAC \u63d0\u793a\uff09\u3002\n      \u5c06\u4ee5\u964d\u7ea7\u6743\u9650\u7ee7\u7eed\u8fd0\u884c\uff1a\u9009\u9879 [3] [4] \u53ef\u80fd\u5931\u8d25\uff0c\n      \u5efa\u8bae\u53f3\u952e\u672c\u6587\u4ef6\u9009\u62e9\u201c\u4ee5\u7ba1\u7406\u5458\u8eab\u4efd\u8fd0\u884c\u201d\u4ee5\u83b7\u5f97\u5b8c\u6574\u529f\u80fd\u3002',
    "\u9009\u62e9\u8bed\u8a00 / Select Language")

# 2 zh-TW
add("zhTW", "\u6a5f\u57df\u9fb3\u5b50\u6559\u5ba4 \u5b78\u751f\u7aef\u7ba1\u7406\u5de5\u5177", "\u4f5c\u8005",
    "\u95dc\u9589\u6a5f\u57df  \u6301\u7e8c\u76e3\u8996\u4e26\u7d50\u675f\u5b78\u751f\u7aef\u88fd\u7a0b",
    "\u89e3\u9664\u6a5f\u57df  \u4e00\u6b21\u6027\u7d50\u675f\u5b78\u751f\u7aef\u88fd\u7a0b",
    "\u505c\u6b62\u7db2\u9801\u904e\u6ffe\u9a5c\u52d5\u7a0b  sc stop tdnetfilter",
    "\u5378\u8f09 TDFileFilter \u9a5c\u52d5\u7a0b  sc stop + sc delete",
    "\u5207\u63db\u8a9e\u8a00", "\u7d50\u675f", "\u8acb\u8f38\u5165\u7de8\u865f\u5f8c\u6309 Enter\uff1a",
    '  [!] \u7121\u6548\u7684\u9078\u9808 "{V}"\u3002',
    BAR+"\n  [1] \u95dc\u9589\u6a5f\u57df \u2014\u2014 \u6301\u7e8c\u76e3\u8996\u4e26\u7d50\u675f\u5b78\u751f\u7aef\u88fd\u7a0b\n"+BAR+"\n\n  \u6559\u5eab\u7aef\u6703\u986f\u793a\u5b78\u751f\u7aef\u300c\u96e2\u7dda\u300d\u3002\u6309 Ctrl+C \u53ef\u4e2d\u65b7\u6b64\u6a21\u5f0f\u3002",
    BAR+"\n  [2] \u89e3\u9664\u6a5f\u57df \u2014\u2014 \u4e00\u6b21\u6027\u7d50\u675f\u5b78\u751f\u7aef\u88fd\u7a0b\n"+BAR,
    "    - \u672a\u627e\u5230\u88fd\u7a0b {V}", "    [OK] \u5df2\u7d50\u675f\u88fd\u7a0b {V}",
    '  \u5b8c\u6210\u3002\u6559\u5eab\u7aef\u6703\u986f\u793a\u5b78\u751f\u7aef\u300c\u96e2\u7dda\u300d\u3002',
    BAR+"\n  [3] \u505c\u6b62\u7db2\u9801\u904e\u6ffe\u9a5c\u52d5\u7a0b (tdnetfilter)\n"+BAR+"\n\n  \u72c2\u614b\uff1asc query tdnetfilter \u53ef\u67e5\u770b\u670d\u52d9\u7576\u524d\u72c2\u614b",
    BAR+"\n  [4] \u5378\u8f09 TDFileFilter \u9a5c\u52d5\u7a0b\n"+BAR+"\n\n  \u6ce8\u610f\uff1a\u9a5c\u52d5\u7a0b\u6b63\u5728\u88ab\u6a5f\u57df\u7a0b\u5f0f\u4f7f\u7528\u6642\uff0c\u505c\u6b62\u53ef\u80fd\u5931\u6557\u3002\n\n  \u5982\u63d0\u793a\u670d\u52d9\u88ab\u6a19\u8a18\u70ba\u522a\u9664\u4f46\u4ecd\u5b58\u5728\uff0c\u91cd\u555f\u7cfb\u7d1f\u5f8c\u5373\u5b8c\u5168\u79fb\u9664\u3002",
    "\u6309 Enter \u9375\u8fd4\u56de\u4e3b\u9078\u9808...", "  \u611f\u8c22\u4f7f\u7528\uff0c\u518d\u898b\u3002",
    "  [!] \u7576\u524d\u4e0d\u662f\u7ba1\u7406\u54e1\u6ac9\u9650\uff0c\u6b63\u5728\u5617\u8a66\u4ee5\u7ba1\u7406\u54e1\u8eab\u4efd\u91cd\u65b0\u57f7\u884c...",
    '  [X] \u63d0\u6ac9\u5931\u6557\uff08\u53ef\u80fd\u5df2\u53d6\u6d88 UAC \u63d0\u793a\uff09\u3002\n      \u5c07\u4ee5\u964d\u7ea7\u6ac9\u9650\u7e8c\u7e8c\u57f7\u884c\uff1a\u9078\u9808 [3] [4] \u53ef\u80fd\u5931\u6557\uff0c\n      \u5efa\u8b70\u53f3\u9375\u672c\u6a94\u6a21\u64c7\u64c4\u300c\u4ee5\u7ba1\u7406\u54e1\u8eab\u4efd\u57f7\u884c\u300d\u4ee5\u7372\u5f97\u5b8c\u6174\u529f\u80fd\u3002',
    "\u9078\u64c7\u8a9e\u8a00 / Select Language")

# 3 en-US
add("enUS", "Mythicsoft Classroom Client Tool", "Author",
    "Shut down client  continuously monitor and kill client process",
    "Unlock client  kill client process once",
    "Stop web filter driver  sc stop tdnetfilter",
    "Uninstall TDFileFilter driver  sc stop + sc delete",
    "Change language", "Exit", "Enter a number and press Enter:",
    '  [!] Invalid option "{V}".',
    BAR+"\n  [1] Shut down client - continuously monitor and kill client process\n"+BAR+"\n\n  The teacher console will show the client as \"disconnected\". Press Ctrl+C to stop this mode.",
    BAR+"\n  [2] Unlock client - kill client process once\n"+BAR,
    "    - Process {V} not found", "    [OK] Terminated process {V}",
    '  Done. The teacher console will show the client as "disconnected".',
    BAR+"\n  [3] Stop web filter driver (tdnetfilter)\n"+BAR+"\n\n  Status: run \"sc query tdnetfilter\" to check the service state",
    BAR+"\n  [4] Uninstall TDFileFilter driver\n"+BAR+"\n\n  Note: stopping may fail while the driver is in use by the client.\n\n  If the service is marked for deletion but still exists, reboot to remove it completely.",
    "Press Enter to return to the main menu...", "  Thank you for using. Goodbye.",
    "  [!] Not running as administrator. Attempting to relaunch with elevated privileges...",
    '  [X] Elevation failed (the UAC prompt may have been cancelled).\n      Continuing with reduced privileges: options [3] [4] may fail.\n      Right-click this file and choose "Run as administrator" for full functionality.',
    "Select Language")

# 4 en-GB
add("enGB", "Mythicsoft Classroom Client Tool", "Author",
    "Shut down client  continuously monitor and end client process",
    "Unlock client  end client process once",
    "Stop web filtering driver  sc stop tdnetfilter",
    "Uninstall TDFileFilter driver  sc stop + sc delete",
    "Change language", "Exit", "Enter a number and press Enter:",
    '  [!] Invalid option "{V}".',
    BAR+"\n  [1] Shut down client - continuously monitor and end client process\n"+BAR+"\n\n  The teacher console will show the client as \"disconnected\". Press Ctrl+C to stop this mode.",
    BAR+"\n  [2] Unlock client - end client process once\n"+BAR,
    "    - Process {V} not found", "    [OK] Ended process {V}",
    '  Finished. The teacher console will show the client as "disconnected".',
    BAR+"\n  [3] Stop web filtering driver (tdnetfilter)\n"+BAR+"\n\n  Status: run \"sc query tdnetfilter\" to check the service state",
    BAR+"\n  [4] Uninstall TDFileFilter driver\n"+BAR+"\n\n  Note: stopping may fail while the driver is in use by the client.\n\n  If the service is marked for deletion but still exists, reboot to remove it completely.",
    "Press Enter to return to the main menu...", "  Thank you for using. Goodbye.",
    "  [!] Not running as administrator. Attempting to relaunch with elevated privileges...",
    '  [X] Elevation failed (the UAC prompt may have been cancelled).\n      Continuing with reduced privileges: options [3] [4] may fail.\n      Right-click this file and choose "Run as administrator" for full functionality.',
    "Select Language")

# 5 es-ES
add("esES", "Herramienta de cliente del aula electr\u00f3nica", "Autor",
    "Cerrar cliente  monitorizar y finalizar el proceso continuamente",
    "Desbloquear cliente  finalizar el proceso una vez",
    "Detener controlador de filtrado web  sc stop tdnetfilter",
    "Desinstalar controlador TDFileFilter  sc stop + sc delete",
    "Cambiar idioma", "Salir", "Introduzca un n\u00famero y pulse Enter:",
    '  [!] Opci\u00f3n no v\u00e1lida "{V}".',
    BAR+"\n  [1] Cerrar cliente - monitorizar y finalizar el proceso continuamente\n"+BAR+"\n\n  El profesor ver\u00e1 el cliente como \"desconectado\". Pulse Ctrl+C para detener este modo.",
    BAR+"\n  [2] Desbloquear cliente - finalizar el proceso una vez\n"+BAR,
    "    - No se encontr\u00f3 el proceso {V}", "    [OK] Proceso {V} finalizado",
    '  Hecho. El profesor ver\u00e1 el cliente como "desconectado".',
    BAR+"\n  [3] Detener controlador de filtrado web (tdnetfilter)\n"+BAR+"\n\n  Estado: ejecute \"sc query tdnetfilter\" para consultar el servicio",
    BAR+"\n  [4] Desinstalar controlador TDFileFilter\n"+BAR+"\n\n  Nota: puede fallar la detenci\u00f3n si el cliente est\u00e1 usando el controlador.\n\n  Si el servicio aparece marcado para eliminaci\u00f3n pero sigue existiendo, reinicie el sistema.",
    "Pulse Enter para volver al men\u00fa principal...", "  Gracias por usar. Adi\u00f3s.",
    "  [!] No se est\u00e1 ejecutando como administrador. Intentando relanzar con privilegios elevados...",
    '  [X] Error al elevar privilegios (puede haberse cancelado el aviso UAC).\n      Continuando con privilegios reducidos: las opciones [3] [4] pueden fallar.\n      Haga clic derecho y elija "Ejecutar como administrador" para disponer de todas las funciones.',
    "Seleccionar idioma")

# 6 es-419
add("es419", "Herramienta de cliente del aula electr\u00f3nica", "Autor",
    "Apagar cliente  monitorear y finalizar el proceso continuamente",
    "Desbloquear cliente  finalizar el proceso una vez",
    "Detener controlador de filtrado web  sc stop tdnetfilter",
    "Desinstalar controlador TDFileFilter  sc stop + sc delete",
    "Cambiar idioma", "Salir", "Ingrese un n\u00famero y presione Enter:",
    '  [!] Opci\u00f3n no v\u00e1lida "{V}".',
    BAR+"\n  [1] Apagar cliente - monitorear y finalizar el proceso continuamente\n"+BAR+"\n\n  El profesor ver\u00e1 el cliente como \"desconectado\". Presione Ctrl+C para detener este modo.",
    BAR+"\n  [2] Desbloquear cliente - finalizar el proceso una vez\n"+BAR,
    "    - No se encontr\u00f3 el proceso {V}", "    [OK] Proceso {V} finalizado",
    '  Listo. El profesor ver\u00e1 el cliente como "desconectado".',
    BAR+"\n  [3] Detener controlador de filtrado web (tdnetfilter)\n"+BAR+"\n\n  Estado: ejecute \"sc query tdnetfilter\" para consultar el servicio",
    BAR+"\n  [4] Desinstalar controlador TDFileFilter\n"+BAR+"\n\n  Nota: puede fallar la detenci\u00f3n si el cliente est\u00e1 usando el controlador.\n\n  Si el servicio aparece marcado para eliminaci\u00f3n pero sigue existiendo, reinicie el sistema.",
    "Presione Enter para volver al men\u00fa principal...", "  Gracias por usar. Adi\u00f3s.",
    "  [!] No se est\u00e1 ejecutando como administrador. Intentando relanzar con privilegios elevados...",
    '  [X] Error al elevar privilegios (puede haberse cancelado el aviso UAC).\n      Continuando con privilegios reducidos: las opciones [3] [4] pueden fallar.\n      Haga clic derecho y elija "Ejecutar como administrador" para disponer de todas las funciones.',
    "Seleccionar idioma")

# 7 pt-PT
add("ptPT", "Ferramenta de cliente da sala de aula eletr\u00f3nica", "Autor",
    "Fechar cliente  monitorizar e terminar o processo continuamente",
    "Desbloquear cliente  terminar o processo uma vez",
    "Parar controlador de filtragem web  sc stop tdnetfilter",
    "Desinstalar controlador TDFileFilter  sc stop + sc delete",
    "Mudar idioma", "Sair", "Introduza um n\u00famero e prima Enter:",
    '  [!] Op\u00e7\u00e3o inv\u00e1lida "{V}".',
    BAR+"\n  [1] Fechar cliente - monitorizar e terminar o processo continuamente\n"+BAR+"\n\n  O professor ver\u00e1 o cliente como \"desligado\". Prima Ctrl+C para parar este modo.",
    BAR+"\n  [2] Desbloquear cliente - terminar o processo uma vez\n"+BAR,
    "    - Processo {V} n\u00e3o encontrado", "    [OK] Processo {V} terminado",
    '  Conclu\u00eddo. O professor ver\u00e1 o cliente como "desligado".',
    BAR+"\n  [3] Parar controlador de filtragem web (tdnetfilter)\n"+BAR+"\n\n  Estado: execute \"sc query tdnetfilter\" para verificar o servi\u00e7o",
    BAR+"\n  [4] Desinstalar controlador TDFileFilter\n"+BAR+"\n\n  Nota: a paragem pode falhar se o controlador estiver em uso pelo cliente.\n\n  Se o servi\u00e7o aparecer marcado para elimina\u00e7\u00e3o mas ainda existir, reinicie o sistema.",
    "Prima Enter para regressar ao menu principal...", "  Obrigado por usar. Adeus.",
    "  [!] N\u00e3o est\u00e1 a executar como administrador. A tentar relan\u00e7ar com privil\u00e9gios elevados...",
    '  [X] Falha ao elevar privil\u00e9gios (o aviso UAC pode ter sido cancelado).\n      A continuar com privil\u00e9gios reduzidos: as op\u00e7\u00f5es [3] [4] podem falhar.\n      Clique com o bot\u00e3o direito e escolha "Executar como administrador" para todas as fun\u00e7\u00f5es.',
    "Selecionar idioma")

# 8 pt-BR
add("ptBR", "Ferramenta de cliente da sala de aula eletr\u00f4nica", "Autor",
    "Fechar cliente  monitorar e encerrar o processo continuamente",
    "Desbloquear cliente  encerrar o processo uma vez",
    "Parar driver de filtragem web  sc stop tdnetfilter",
    "Desinstalar driver TDFileFilter  sc stop + sc delete",
    "Mudar idioma", "Sair", "Digite um n\u00famero e pressione Enter:",
    '  [!] Op\u00e7\u00e3o inv\u00e1lida "{V}".',
    BAR+"\n  [1] Fechar cliente - monitorar e encerrar o processo continuamente\n"+BAR+"\n\n  O professor ver\u00e1 o cliente como \"desconectado\". Pressione Ctrl+C para parar este modo.",
    BAR+"\n  [2] Desbloquear cliente - encerrar o processo uma vez\n"+BAR,
    "    - Processo {V} n\u00e3o encontrado", "    [OK] Processo {V} encerrado",
    '  Conclu\u00eddo. O professor ver\u00e1 o cliente como "desconectado".',
    BAR+"\n  [3] Parar driver de filtragem web (tdnetfilter)\n"+BAR+"\n\n  Status: execute \"sc query tdnetfilter\" para verificar o servi\u00e7o",
    BAR+"\n  [4] Desinstalar driver TDFileFilter\n"+BAR+"\n\n  Nota: a parada pode falhar se o driver estiver em uso pelo cliente.\n\n  Se o servi\u00e7o aparecer marcado para exclus\u00e3o mas ainda existir, reinicie o sistema.",
    "Pressione Enter para voltar ao menu principal...", "  Obrigado por usar. At\u00e9 logo.",
    "  [!] N\u00e3o est\u00e1 executando como administrador. Tentando relan\u00e7ar com privil\u00e9gios elevados...",
    '  [X] Falha ao elevar privil\u00e9gios (o aviso UAC pode ter sido cancelado).\n      Continuando com privil\u00e9gios reduzidos: as op\u00e7\u00f5es [3] [4] podem falhar.\n      Clique com o bot\u00e3o direito e escolha "Executar como administrador" para todos os recursos.',
    "Selecionar idioma")

# 9 fr-FR
add("frFR", "Outil client de classe \u00e9lectronique", "Auteur",
    "Arr\u00eater le client  surveiller et terminer le processus en continu",
    "D\u00e9bloquer le client  terminer le processus une fois",
    "Arr\u00eater le pilote de filtrage Web  sc stop tdnetfilter",
    "D\u00e9sinstaller le pilote TDFileFilter  sc stop + sc delete",
    "Changer de langue", "Quitter", "Saisissez un num\u00e9ro et appuyez sur Entr\u00e9e :",
    '  [!] Option invalide "{V}".',
    BAR+"\n  [1] Arr\u00eater le client - surveiller et terminer le processus en continu\n"+BAR+"\n\n  L'enseignant verra le client comme \u00ab d\u00e9connect\u00e9 \u00bb. Appuyez sur Ctrl+C pour arr\u00eater ce mode.",
    BAR+"\n  [2] D\u00e9bloquer le client - terminer le processus une fois\n"+BAR,
    "    - Processus {V} introuvable", "    [OK] Processus {V} termin\u00e9",
    '  Termin\u00e9. L\'enseignant verra le client comme \u00ab d\u00e9connect\u00e9 \u00bb.',
    BAR+"\n  [3] Arr\u00eater le pilote de filtrage Web (tdnetfilter)\n"+BAR+"\n\n  \u00c9tat : ex\u00e9cutez \"sc query tdnetfilter\" pour consulter le service",
    BAR+"\n  [4] D\u00e9sinstaller le pilote TDFileFilter\n"+BAR+"\n\n  Remarque : l'arr\u00eat peut \u00e9chouer si le pilote est utilis\u00e9 par le client.\n\n  Si le service est marqu\u00e9 pour suppression mais persiste, red\u00e9marrez le syst\u00e8me.",
    "Appuyez sur Entr\u00e9e pour revenir au menu principal...", "  Merci de votre utilisation. Au revoir.",
    "  [!] Non ex\u00e9cut\u00e9 en tant qu'administrateur. Tentative de relancement avec \u00e9l\u00e9vation de privil\u00e8ges...",
    '  [X] \u00c9chec de l\u2019\u00e9l\u00e9vation (l\u2019invite UAC a peut-\u00eatre \u00e9t\u00e9 annul\u00e9e).\n      Poursuite avec des privil\u00e8ges r\u00e9duits : les options [3] [4] peuvent \u00e9chouer.\n      Faites un clic droit et choisissez "Ex\u00e9cuter en tant qu\u2019administrateur" pour toutes les fonctions.',
    "Choisir la langue")

# 10 fr-CA
add("frCA", "Outil client de classe \u00e9lectronique", "Auteur",
    "Arr\u00eater le client  surveiller et terminer le processus en continu",
    "D\u00e9bloquer le client  terminer le processus une fois",
    "Arr\u00eater le pilote de filtrage Web  sc stop tdnetfilter",
    "D\u00e9sinstaller le pilote TDFileFilter  sc stop + sc delete",
    "Changer de langue", "Quitter", "Saisissez un num\u00e9ro et appuyez sur Entr\u00e9e :",
    '  [!] Option invalide "{V}".',
    BAR+"\n  [1] Arr\u00eater le client - surveiller et terminer le processus en continu\n"+BAR+"\n\n  L'enseignant verra le client comme \u00ab d\u00e9connect\u00e9 \u00bb. Appuyez sur Ctrl+C pour arr\u00eater ce mode.",
    BAR+"\n  [2] D\u00e9bloquer le client - terminer le processus une fois\n"+BAR,
    "    - Processus {V} introuvable", "    [OK] Processus {V} termin\u00e9",
    '  Termin\u00e9. L\'enseignant verra le client comme \u00ab d\u00e9connect\u00e9 \u00bb.',
    BAR+"\n  [3] Arr\u00eater le pilote de filtrage Web (tdnetfilter)\n"+BAR+"\n\n  \u00c9tat : ex\u00e9cutez \"sc query tdnetfilter\" pour consulter le service",
    BAR+"\n  [4] D\u00e9sinstaller le pilote TDFileFilter\n"+BAR+"\n\n  Remarque : l'arr\u00eat peut \u00e9chouer si le pilote est utilis\u00e9 par le client.\n\n  Si le service est marqu\u00e9 pour suppression mais persiste, red\u00e9marrez le syst\u00e8me.",
    "Appuyez sur Entr\u00e9e pour revenir au menu principal...", "  Merci de votre utilisation. Au revoir.",
    "  [!] Non ex\u00e9cut\u00e9 en tant qu'administrateur. Tentative de relancement avec \u00e9l\u00e9vation de privil\u00e8ges...",
    '  [X] \u00c9chec de l\u2019\u00e9l\u00e9vation (l\u2019invite UAC a peut-\u00eatre \u00e9t\u00e9 annul\u00e9e).\n      Poursuite avec des privil\u00e8ges r\u00e9duits : les options [3] [4] peuvent \u00e9chouer.\n      Faites un clic droit et choisissez "Ex\u00e9cuter en tant qu\u2019administrateur" pour toutes les fonctions.',
    "Choisir la langue")

# 11 de-DE
add("deDE", "Client-Werkzeug f\u00fcr den elektronischen Klassenraum", "Autor",
    "Client schlie\u00dfen  Prozess fortlaufend \u00fcberwachen und beenden",
    "Client entsperren  Prozess einmalig beenden",
    "Web-Filtertreiber stoppen  sc stop tdnetfilter",
    "TDFileFilter-Treiber deinstallieren  sc stop + sc delete",
    "Sprache \u00e4ndern", "Beenden", "Nummer eingeben und Enter dr\u00fccken:",
    '  [!] Ung\u00fcltige Option "{V}".',
    BAR+"\n  [1] Client schlie\u00dfen - Prozess fortlaufend \u00fcberwachen und beenden\n"+BAR+"\n\n  Der Lehrer sieht den Client als \u201egetrennt\u201c. Dr\u00fccken Sie Strg+C, um diesen Modus zu beenden.",
    BAR+"\n  [2] Client entsperren - Prozess einmalig beenden\n"+BAR,
    "    - Prozess {V} nicht gefunden", "    [OK] Prozess {V} beendet",
    '  Fertig. Der Lehrer sieht den Client als \u201egetrennt\u201c.',
    BAR+"\n  [3] Web-Filtertreiber stoppen (tdnetfilter)\n"+BAR+"\n\n  Status: \"sc query tdnetfilter\" ausf\u00fchren, um den Dienst zu pr\u00fcfen",
    BAR+"\n  [4] TDFileFilter-Treiber deinstallieren\n"+BAR+"\n\n  Hinweis: Das Stoppen kann fehlschlagen, wenn der Treiber vom Client verwendet wird.\n\n  Wenn der Dienst als zu l\u00f6schen markiert ist aber weiter besteht, starten Sie das System neu.",
    "Enter dr\u00fccken, um zum Hauptmen\u00fc zur\u00fcczukehren...", "  Vielen Dank f\u00fcr die Nutzung. Auf Wiedersehen.",
    "  [!] Nicht als Administrator ausgef\u00fchrt. Neustart mit erhöhten Rechten wird versucht...",
    '  [X] Rechteerh\u00f6hung fehlgeschlagen (die UAC-Abfrage wurde m\u00f6glicherweise abgebrochen).\n      Mit reduzierten Rechten fortfahren: Option [3] [4] kann fehlschlagen.\n      Klicken Sie mit der rechten Maustaste und w\u00e4hlen Sie "Als Administrator ausf\u00fchren".',
    "Sprache ausw\u00e4hlen")

# 12 de-CH (ss statt ß)
add("deCH", "Client-Werkzeug f\u00fcr das elektronische Klassenzimmer", "Autor",
    "Client schliessen  Prozess fortlaufend \u00fcberwachen und beenden",
    "Client entsperren  Prozess einmalig beenden",
    "Web-Filtertreiber stoppen  sc stop tdnetfilter",
    "TDFileFilter-Treiber deinstallieren  sc stop + sc delete",
    "Sprache \u00e4ndern", "Beenden", "Nummer eingeben und Enter dr\u00fccken:",
    '  [!] Ung\u00fcltige Option "{V}".',
    BAR+"\n  [1] Client schliessen - Prozess fortlaufend \u00fcberwachen und beenden\n"+BAR+"\n\n  Der Lehrer sieht den Client als \u201egetrennt\u201c. Dr\u00fccken Sie Strg+C, um diesen Modus zu beenden.",
    BAR+"\n  [2] Client entsperren - Prozess einmalig beenden\n"+BAR,
    "    - Prozess {V} nicht gefunden", "    [OK] Prozess {V} beendet",
    '  Fertig. Der Lehrer sieht den Client als \u201egetrennt\u201c.',
    BAR+"\n  [3] Web-Filtertreiber stoppen (tdnetfilter)\n"+BAR+"\n\n  Status: \"sc query tdnetfilter\" ausf\u00fchren, um den Dienst zu pr\u00fcfen",
    BAR+"\n  [4] TDFileFilter-Treiber deinstallieren\n"+BAR+"\n\n  Hinweis: Das Stoppen kann fehlschlagen, wenn der Treiber vom Client verwendet wird.\n\n  Wenn der Dienst als zu l\u00f6schen markiert ist aber weiter besteht, starten Sie das System neu.",
    "Enter dr\u00fccken, um zum Hauptmen\u00fc zur\u00fcczukehren...", "  Vielen Dank f\u00fcr die Nutzung. Auf Wiedersehen.",
    "  [!] Nicht als Administrator ausgef\u00fchrt. Neustart mit erh\u00f6hten Rechten wird versucht...",
    '  [X] Rechteerh\u00f6hung fehlgeschlagen (die UAC-Abfrage wurde m\u00f6glicherweise abgebrochen).\n      Mit reduzierten Rechten fortfahren: Option [3] [4] kann fehlschlagen.\n      Klicken Sie mit der rechten Maustaste und w\u00e4hlen Sie "Als Administrator ausf\u00fchren".',
    "Sprache ausw\u00e4hlen")

# 13 ja-JP
add("jaJP", "\u96fb\u5b50\u6559\u5ba4 \u751f\u5f92\u7aef\u672b\u7ba1\u7406\u30c4\u30fc\u30eb", "\u4f5c\u8005",
    "\u751f\u5f92\u7aef\u672b\u3092\u9589\u3058\u308b  \u76e3\u8996\u3057\u306a\u304c\u3089\u30d7\u30ed\u30bb\u30b9\u3092\u7d42\u4e86",
    "\u89e3\u9664  \u751f\u5f92\u7aef\u672b\u30d7\u30ed\u30bb\u30b9\u30921\u5ea6\u3060\u3051\u7d42\u4e86",
    "Web\u30d5\u30a3\u30eb\u30bf\u30b9\u99c6\u52d5\u3092\u505c\u6b62  sc stop tdnetfilter",
    "TDFileFilter\u99c6\u52d5\u3092\u30a2\u30f3\u30a4\u30f3\u30b9\u30c8\u30fc\u30eb  sc stop + sc delete",
    "\u8a00\u8a9e\u3092\u5909\u66f4", "\u7d42\u4e86", "\u756a\u53f7\u3092\u5165\u529b\u3057\u3066Enter\uff1a",
    '  [!] \u7121\u52b9\u306a\u9078\u629e "{V}"\u3002',
    BAR+"\n  [1] \u751f\u5f92\u7aef\u672b\u3092\u9589\u3058\u308b - \u76e3\u8996\u3057\u306a\u304c\u3089\u30d7\u30ed\u30bb\u30b9\u3092\u7d42\u4e86\n"+BAR+"\n\n  \u6559\u5e2b\u7aef\u672b\u306b\u306f\u300c\u5207\u65ad\u300d\u3068\u8868\u793a\u3055\u308c\u307e\u3059\u3002Ctrl+C \u3067\u3053\u306e\u30e2\u30fc\u30c9\u3092\u4e2d\u65ad\u3067\u304d\u307e\u3059\u3002",
    BAR+"\n  [2] \u89e3\u9664 - \u751f\u5f92\u7aef\u672b\u30d7\u30ed\u30bb\u30b9\u30921\u5ea6\u3060\u3051\u7d42\u4e86\n"+BAR,
    "    - \u30d7\u30ed\u30bb\u30b9 {V} \u304c\u898b\u3064\u304b\u308a\u307e\u305b\u3093", "    [OK] \u30d7\u30ed\u30bb\u30b9 {V} \u3092\u7d42\u4e86\u3057\u307e\u3057\u305f",
    '  \u5b8c\u4e86\u3002\u6559\u5e2b\u7aef\u672b\u306b\u306f\u300c\u5207\u65ad\u300d\u3068\u8868\u793a\u3055\u308c\u307e\u3059\u3002',
    BAR+"\n  [3] Web\u30d5\u30a3\u30eb\u30bf\u30b9\u99c6\u52d5\u3092\u505c\u6b62 (tdnetfilter)\n"+BAR+"\n\n  \u72b6\u614b\uff1a\"sc query tdnetfilter\" \u3067\u30b5\u30fc\u30d3\u30b9\u306e\u72b6\u614b\u3092\u78ba\u8a8d\u3067\u304d\u307e\u3059",
    BAR+"\n  [4] TDFileFilter\u99c6\u52d5\u3092\u30a2\u30f3\u30a4\u30f3\u30b9\u30c8\u30fc\u30eb\n"+BAR+"\n\n  \u6ce8\u610f\uff1a\u99c6\u52d5\u304c\u751f\u5f92\u7aef\u672b\u306b\u4f7f\u7528\u4e2d\u306e\u5834\u5408\u3001\u505c\u6b62\u306b\u5931\u6557\u3059\u308b\u3053\u3068\u304c\u3042\u308a\u307e\u3059\u3002\n\n  \u30b5\u30fc\u30d3\u30b9\u304c\u524a\u9664\u5be6\u884c\u4e2d\u3068\u8868\u793a\u3055\u308c\u3066\u3082\u6b8b\u5b58\u3059\u308b\u5834\u5408\u306f\u3001\u30b7\u30b9\u30c6\u30e0\u3092\u518d\u8d77\u52d5\u3057\u3066\u304f\u3060\u3055\u3044\u3002",
    "Enter\u3092\u62bc\u3057\u3066\u30e1\u30a4\u30f3\u30e1\u30cb\u30e5\u30fc\u306b\u623b\u308b...", "  \u3054\u5229\u7528\u3042\u308a\u304c\u3068\u3046\u3054\u3056\u3044\u307e\u3057\u305f\u3002\u3055\u3088\u3046\u306a\u3089\u3002",
    "  [!] \u7ba1\u7406\u8005\u6a29\u9650\u3067\u306f\u3042\u308a\u307e\u305b\u3093\u3002\u7ba1\u7406\u8005\u3068\u3057\u3066\u518d\u8d77\u52d5\u3092\u8a18\u8a72\u3057\u3066\u3044\u307e\u3059...",
    '  [X] \u6a29\u9650\u63d0\u53c3\u306b\u5931\u6557\u3057\u307e\u3057\u305f\uff08UAC\u306e\u78ba\u8a8d\u304c\u30ad\u30e3\u30f3\u30bb\u30eb\u3055\u308c\u305f\u53ef\u80fd\u6027\u304c\u3042\u308a\u307e\u3059\uff09\u3002\n      \u6a29\u9650\u3092\u964d\u4f4e\u3057\u3066\u7d99\u7a4d\u3057\u307e\u3059\uff1a\u9078\u629e [3] [4] \u306f\u5931\u6557\u3059\u308b\u3053\u3068\u304c\u3042\u308a\u307e\u3059\u3002\n      \u3053\u306e\u30d5\u30a1\u30a4\u30eb\u3092\u53f3\u30af\u30ea\u30c3\u30af\u3057\u3066\u300c\u7ba1\u7406\u8005\u3068\u3057\u3066\u5b9f\u884c\u300d\u3092\u9078\u3093\u3067\u304f\u3060\u3055\u3044\u3002',
    "\u8a00\u8a9e\u3092\u9078\u629e")

# 14 ru-RU
add("ruRU", "\u0421\u0440\u0435\u0434\u0441\u0442\u0432\u043e \u0443\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f \u043a\u043b\u0438\u0435\u043d\u0442\u043e\u043c \u042d\u043b\u0435\u043a\u0442\u0440\u043e\u043d\u043d\u043e\u0433\u043e \u043a\u043b\u0430\u0441\u0441\u0430", "\u0410\u0432\u0442\u043e\u0440",
    "\u0417\u0430\u043a\u0440\u044b\u0442\u044c \u043a\u043b\u0438\u0435\u043d\u0442\u0430  \u043f\u043e\u0441\u0442\u043e\u044f\u043d\u043d\u043e \u0441\u043b\u0435\u0434\u0438\u0442\u044c \u0438 \u0437\u0430\u0432\u0435\u0440\u0448\u0430\u0442\u044c \u043f\u0440\u043e\u0446\u0435\u0441\u0441",
    "\u0420\u0430\u0437\u0431\u043b\u043e\u043a\u0438\u0440\u043e\u0432\u0430\u0442\u044c  \u0437\u0430\u0432\u0435\u0440\u0448\u0438\u0442\u044c \u043f\u0440\u043e\u0446\u0435\u0441\u0441 \u043e\u0434\u0438\u043d \u0440\u0430\u0437",
    "\u041e\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c \u0434\u0440\u0430\u0439\u0432\u0435\u0440 \u0432\u0435\u0431-\u0444\u0438\u043b\u044c\u0442\u0440\u0430  sc stop tdnetfilter",
    "\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0434\u0440\u0430\u0439\u0432\u0435\u0440 TDFileFilter  sc stop + sc delete",
    "\u0421\u043c\u0435\u043d\u0438\u0442\u044c \u044f\u0437\u044b\u043a", "\u0412\u044b\u0445\u043e\u0434", "\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u043e\u043c\u0435\u0440 \u0438 \u043d\u0430\u0436\u043c\u0438\u0442\u0435 Enter:",
    '  [!] \u041d\u0435\u0432\u0435\u0440\u043d\u044b\u0439 \u0432\u044b\u0431\u043e\u0440 "{V}".',
    BAR+"\n  [1] \u0417\u0430\u043a\u0440\u044b\u0442\u044c \u043a\u043b\u0438\u0435\u043d\u0442\u0430 - \u043f\u043e\u0441\u0442\u043e\u044f\u043d\u043d\u043e \u0441\u043b\u0435\u0434\u0438\u0442\u044c \u0438 \u0437\u0430\u0432\u0435\u0440\u0448\u0430\u0442\u044c \u043f\u0440\u043e\u0446\u0435\u0441\u0441\n"+BAR+"\n\n  \u0423\u0447\u0438\u0442\u0435\u043b\u044c \u0443\u0432\u0438\u0434\u0438\u0442 \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u043a\u0430\u043a \u00ab\u043e\u0442\u043a\u043b\u044e\u0447\u0451\u043d\u043d\u044b\u0439\u00bb. \u041d\u0430\u0436\u043c\u0438\u0442\u0435 Ctrl+C \u0434\u043b\u044f \u043e\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0438 \u0440\u0435\u0436\u0438\u043c\u0430.",
    BAR+"\n  [2] \u0420\u0430\u0437\u0431\u043b\u043e\u043a\u0438\u0440\u043e\u0432\u0430\u0442\u044c - \u0437\u0430\u0432\u0435\u0440\u0448\u0438\u0442\u044c \u043f\u0440\u043e\u0446\u0435\u0441\u0441 \u043e\u0434\u0438\u043d \u0440\u0430\u0437\n"+BAR,
    "    - \u041f\u0440\u043e\u0446\u0435\u0441\u0441 {V} \u043d\u0435 \u043d\u0430\u0439\u0434\u0435\u043d", "    [OK] \u041f\u0440\u043e\u0446\u0435\u0441\u0441 {V} \u0437\u0430\u0432\u0435\u0440\u0448\u0451\u043d",
    '  \u0413\u043e\u0442\u043e\u0432\u043e. \u0423\u0447\u0438\u0442\u0435\u043b\u044c \u0443\u0432\u0438\u0434\u0438\u0442 \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u043a\u0430\u043a \u00ab\u043e\u0442\u043a\u043b\u044e\u0447\u0451\u043d\u043d\u044b\u0439\u00bb.',
    BAR+"\n  [3] \u041e\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c \u0434\u0440\u0430\u0439\u0432\u0435\u0440 \u0432\u0435\u0431-\u0444\u0438\u043b\u044c\u0442\u0440\u0430 (tdnetfilter)\n"+BAR+"\n\n  \u0421\u0442\u0430\u0442\u0443\u0441: \u0432\u044b\u043f\u043e\u043b\u043d\u0438\u0442\u0435 \"sc query tdnetfilter\" \u0434\u043b\u044f \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0438 \u0441\u043b\u0443\u0436\u0431\u044b",
    BAR+"\n  [4] \u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0434\u0440\u0430\u0439\u0432\u0435\u0440 TDFileFilter\n"+BAR+"\n\n  \u0412\u043d\u0438\u043c\u0430\u043d\u0438\u0435: \u043e\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0430 \u043c\u043e\u0436\u0435\u0442 \u043d\u0435 \u0443\u0434\u0430\u0442\u044c\u0441\u044f, \u0435\u0441\u043b\u0438 \u0434\u0440\u0430\u0439\u0432\u0435\u0440 \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u0443\u0435\u0442\u0441\u044f \u043a\u043b\u0438\u0435\u043d\u0442\u043e\u043c.\n\n  \u0415\u0441\u043b\u0438 \u0441\u043b\u0443\u0436\u0431\u0430 \u043f\u043e\u043c\u0435\u0447\u0435\u043d\u0430 \u043d\u0430 \u0443\u0434\u0430\u043b\u0435\u043d\u0438\u0435, \u043d\u043e \u0441\u0443\u0449\u0435\u0441\u0442\u0432\u0443\u0435\u0442, \u043f\u0435\u0440\u0435\u0437\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u0435 \u0441\u0438\u0441\u0442\u0435\u043c\u0443.",
    "\u041d\u0430\u0436\u043c\u0438\u0442\u0435 Enter \u0434\u043b\u044f \u0432\u043e\u0437\u0432\u0440\u0430\u0442\u0430 \u0432 \u0433\u043b\u0430\u0432\u043d\u043e\u0435 \u043c\u0435\u043d\u044e...", "  \u0421\u043f\u0430\u0441\u0438\u0431\u043e \u0437\u0430 \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u043d\u0438\u0435. \u0414\u043e \u0441\u0432\u0438\u0434\u0430\u043d\u0438\u044f.",
    "  [!] \u0417\u0430\u043f\u0443\u0449\u0435\u043d\u043e \u043d\u0435 \u043e\u0442 \u0438\u043c\u0435\u043d\u0438 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u043e\u0440\u0430. \u041f\u043e\u043f\u044b\u0442\u043a\u0430 \u043f\u0435\u0440\u0435\u0437\u0430\u043f\u0443\u0441\u043a\u0430 \u0441 \u043f\u043e\u0432\u044b\u0448\u0435\u043d\u043d\u044b\u043c\u0438 \u043f\u0440\u0430\u0432\u0430\u043c\u0438...",
    '  [X] \u041f\u043e\u0432\u044b\u0448\u0435\u043d\u0438\u0435 \u043f\u0440\u0430\u0432 \u043d\u0435 \u0443\u0434\u0430\u043b\u043e\u0441\u044c (\u0437\u0430\u043f\u0440\u043e\u0441 UAC \u043c\u043e\u0436\u0435\u0442 \u0431\u044b\u0442\u044c \u043e\u0442\u043c\u0435\u043d\u0451\u043d).\n      \u041f\u0440\u043e\u0434\u043e\u043b\u0436\u0430\u0435\u043c \u0441 \u043e\u0433\u0440\u0430\u043d\u0438\u0447\u0435\u043d\u043d\u044b\u043c\u0438 \u043f\u0440\u0430\u0432\u0430\u043c\u0438: \u043f\u0443\u043d\u043a\u0442\u044b [3] [4] \u043c\u043e\u0433\u0443\u0442 \u043d\u0435 \u0440\u0430\u0431\u043e\u0442\u0430\u0442\u044c.\n      \u0429\u0435\u043b\u043a\u043d\u0438\u0442\u0435 \u043f\u0440\u0430\u0432\u043e\u0439 \u043a\u043d\u043e\u043f\u043a\u043e\u0439 \u0438 \u0432\u044b\u0431\u0435\u0440\u0438\u0442\u0435 "\u0417\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u044c \u043e\u0442 \u0438\u043c\u0435\u043d\u0438 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u043e\u0440\u0430".',
    "\u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u044f\u0437\u044b\u043a")

# 15 ar-SA (RTL)
add("arSA", "أداة إدارة عميل الفصل الإلكتروني", "المؤلف",
    "إغلاق العميل  مراقبة وإنهاء العملية باستمرار",
    "فك القفل  إنهاء العملية مرة واحدة",
    "إيقاف برنامج تشغيل تصفية الويب  sc stop tdnetfilter",
    "إلغاء تثبيت برنامج TDFileFilter  sc stop + sc delete",
    "تغيير اللغة", "خروج", "أدخل رقمًا ثم اضغط Enter:",
    '  [!] خيار غير صالح "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] إغلاق العميل - مراقبة وإنهاء العملية باستمرار\n"+BAR+"\n\n  سيظهر المعلم العميل كـ \"غير متصل\". اضغط Ctrl+C لإيقاف هذا الوضع.",
    BAR+"\n  [2] فك القفل - إنهاء العملية مرة واحدة\n"+BAR,
    "    - لم يتم العثور على العملية {V}", "    [OK] تم إنهاء العملية {V}",
    '  تم. سيظهر المعلم العميل كـ "غير متصل".',
    BAR+"\n  [3] إيقاف برنامج تشغيل تصفية الويب (tdnetfilter)\n"+BAR+"\n\n  الحالة: شغّل \"sc query tdnetfilter\" للتحقق من الخدمة",
    BAR+"\n  [4] إلغاء تثبيت برنامج TDFileFilter\n"+BAR+"\n\n  ملاحظة: قد يفشل الإيقاف إذا كان برنامج التشغيل قيد الاستخدام من قبل العميل.\n\n  إذا ظهرت الخدمة مُعلّمة للحذف لكنها لا تزال موجودة، أعد تشغيل النظام.",
    "اضغط Enter للعودة إلى القائمة الرئيسية...", "  شكرًا للاستخدام. إلى اللقاء.",
    "  [!] لا يعمل كمسؤول. محاولة إعادة التشغيل بصلاحيات مرتفعة...",
    '  [X] فشل رفع الصلاحيات (ربما تم إلغاء مطالبة UAC).\n      المتابعة بصلاحيات مخفضة: قد يفشل الخياران [3] [4].\n      انقر بالزر الأيمن واختر "تشغيل كمسؤول" للحصول على كل الميزات.',
    "اختر اللغة")

# 16 id-ID
add("idID", "Alat Manajemen Klien Kelas Elektronik", "Penulis",
    "Tutup klien  pantau dan hentikan proses secara terus-menerus",
    "Buka kunci  hentikan proses satu kali",
    "Hentikan driver filter web  sc stop tdnetfilter",
    "Copot driver TDFileFilter  sc stop + sc delete",
    "Ganti bahasa", "Keluar", "Masukkan nomor lalu tekan Enter:",
    '  [!] Pilihan tidak valid "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Tutup klien - pantau dan hentikan proses secara terus-menerus\n"+BAR+"\n\n  Guru akan melihat klien sebagai \"terputus\". Tekan Ctrl+C untuk menghentikan mode ini.",
    BAR+"\n  [2] Buka kunci - hentikan proses satu kali\n"+BAR,
    "    - Proses {V} tidak ditemukan", "    [OK] Proses {V} dihentikan",
    '  Selesai. Guru akan melihat klien sebagai "terputus".',
    BAR+"\n  [3] Hentikan driver filter web (tdnetfilter)\n"+BAR+"\n\n  Status: jalankan \"sc query tdnetfilter\" untuk memeriksa layanan",
    BAR+"\n  [4] Copot driver TDFileFilter\n"+BAR+"\n\n  Catatan: penghentian dapat gagal jika driver sedang digunakan oleh klien.\n\n  Jika layanan ditandai untuk dihapus tetapi masih ada, restart sistem untuk menghapusnya.",
    "Tekan Enter untuk kembali ke menu utama...", "  Terima kasih telah menggunakan. Sampai jumpa.",
    "  [!] Tidak berjalan sebagai administrator. Mencoba menjalankan ulang dengan hak akses lebih tinggi...",
    '  [X] Peningkatan hak akses gagal (mungkin permintaan UAC dibatalkan).\n      Melanjutkan dengan hak terbatas: opsi [3] [4] mungkin gagal.\n      Klik kanan file ini dan pilih "Jalankan sebagai administrator" untuk fitur lengkap.',
    "Pilih Bahasa")

# 17 ms-MY
add("msMY", "Alat Pengurusan Klien Kelas Elektronik", "Penulis",
    "Tutup klien  pantau dan tamatkan proses secara berterusan",
    "Buka kunci  tamatkan proses satu kali",
    "Hentikan pemacu penapis web  sc stop tdnetfilter",
    "Nyahpasang pemacu TDFileFilter  sc stop + sc delete",
    "Tukar bahasa", "Keluar", "Masukkan nombor lalu tekan Enter:",
    '  [!] Pilihan tidak sah "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Tutup klien - pantau dan tamatkan proses secara berterusan\n"+BAR+"\n\n  Guru akan melihat klien sebagai \"terputus\". Tekan Ctrl+C untuk menghentikan mod ini.",
    BAR+"\n  [2] Buka kunci - tamatkan proses satu kali\n"+BAR,
    "    - Proses {V} tidak ditemui", "    [OK] Proses {V} ditamatkan",
    '  Selesai. Guru akan melihat klien sebagai "terputus".',
    BAR+"\n  [3] Hentikan pemacu penapis web (tdnetfilter)\n"+BAR+"\n\n  Status: jalankan \"sc query tdnetfilter\" untuk menyemak perkhidmatan",
    BAR+"\n  [4] Nyahpasang pemacu TDFileFilter\n"+BAR+"\n\n  Nota: penghentian mungkin gagal jika pemacu sedang digunakan oleh klien.\n\n  Jika perkhidmatan ditandakan untuk dipadam tetapi masih ada, but semula sistem.",
    "Tekan Enter untuk kembali ke menu utama...", "  Terima kasih menggunakan. Jumpa lagi.",
    "  [!] Tidak berjalan sebagai pentadbir. Cubaan menjalankan semula dengan hak lebih tinggi...",
    '  [X] Peningkatan hak gagal (mungkin gesaan UAC dibatalkan).\n      Meneruskan dengan hak terhad: pilihan [3] [4] mungkin gagal.\n      Klik kanan fail ini dan pilih "Jalankan sebagai pentadbir" untuk ciri penuh.',
    "Pilih Bahasa")

# 18 ko-KR
add("koKR", "전자 교실 학생 단말 관리 도구", "작성자",
    "학생 단말 닫기  프로세스를 계속 감시하고 종료",
    "해제  프로세스를 한 번만 종료",
    "웹 필터 드라이버 중지  sc stop tdnetfilter",
    "TDFileFilter 드라이버 제거  sc stop + sc delete",
    "언어 변경", "종료", "번호를 입력하고 Enter:",
    '  [!] 잘못된 선택 "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] 학생 단말 닫기 - 프로세스를 계속 감시하고 종료\n"+BAR+"\n\n  교사 단말에는 \"연결 끊김\"으로 표시됩니다. Ctrl+C로 이 모드를 중단할 수 있습니다.",
    BAR+"\n  [2] 해제 - 프로세스를 한 번만 종료\n"+BAR,
    "    - 프로세스 {V}을(를) 찾을 수 없습니다", "    [OK] 프로세스 {V}을(를) 종료했습니다",
    '  완료. 교사 단말에는 "연결 끊김"으로 표시됩니다.',
    BAR+"\n  [3] 웹 필터 드라이버 중지 (tdnetfilter)\n"+BAR+"\n\n  상태: \"sc query tdnetfilter\"로 서비스 상태를 확인할 수 있습니다",
    BAR+"\n  [4] TDFileFilter 드라이버 제거\n"+BAR+"\n\n  참고: 드라이버가 학생 단말에서 사용 중이면 중지가 실패할 수 있습니다.\n\n  서비스가 삭제 표시되었지만 여전히 존재하면 시스템을 다시 시작하세요.",
    "Enter를 눌러 주 메뉴로 돌아가기...", "  이용해 주셔서 감사합니다. 안녕히 가세요.",
    "  [!] 관리자 권한이 아닙니다. 관리자 권한으로 다시 실행을 시도합니다...",
    '  [X] 권한 상승 실패 (UAC 메시지가 취소되었을 수 있습니다).\n      제한된 권한으로 계속합니다: [3] [4] 항목이 실패할 수 있습니다.\n      이 파일을 마우스 오른쪽 클릭하고 "관리자 권한으로 실행"을 선택하세요.',
    "언어 선택")

# 19 it-IT
add("itIT", "Strumento di gestione client dell'aula elettronica", "Autore",
    "Chiudi client  monitora e termina il processo continuamente",
    "Sblocca  termina il processo una volta",
    "Ferma il driver di filtraggio web  sc stop tdnetfilter",
    "Disinstalla il driver TDFileFilter  sc stop + sc delete",
    "Cambia lingua", "Esci", "Inserisci un numero e premi Invio:",
    '  [!] Opzione non valida "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Chiudi client - monitora e termina il processo continuamente\n"+BAR+"\n\n  L'insegnante vedrà il client come \"disconnesso\". Premi Ctrl+C per interrompere questa modalità.",
    BAR+"\n  [2] Sblocca - termina il processo una volta\n"+BAR,
    "    - Processo {V} non trovato", "    [OK] Processo {V} terminato",
    "  Fatto. L'insegnante vedrà il client come \"disconnesso\".",
    BAR+"\n  [3] Ferma il driver di filtraggio web (tdnetfilter)\n"+BAR+"\n\n  Stato: esegui \"sc query tdnetfilter\" per controllare il servizio",
    BAR+"\n  [4] Disinstalla il driver TDFileFilter\n"+BAR+"\n\n  Nota: l'arresto può fallire se il driver è in uso da parte del client.\n\n  Se il servizio risulta contrassegnato per l'eliminazione ma esiste ancora, riavvia il sistema.",
    "Premi Invio per tornare al menu principale...", "  Grazie per l'utilizzo. Arrivederci.",
    "  [!] Non in esecuzione come amministratore. Tentativo di riavvio con privilegi elevati...",
    '  [X] Elevazione dei privilegi non riuscita (il prompt UAC potrebbe essere stato annullato).\n      Continuazione con privilegi ridotti: le opzioni [3] [4] possono fallire.\n      Fai clic destro su questo file e scegli "Esegui come amministratore" per tutte le funzioni.',
    "Seleziona lingua")

# 20 nl-NL
add("nlNL", "Clientbeheerder voor elektronisch klaslokaal", "Auteur",
    "Client sluiten  proces voortdurend bewaken en beëindigen",
    "Ontgrendelen  proces eenmalig beëindigen",
    "Webfilterstuurprogramma stoppen  sc stop tdnetfilter",
    "TDFileFilter-stuurprogramma verwijderen  sc stop + sc delete",
    "Taal wijzigen", "Afsluiten", "Voer een nummer in en druk op Enter:",
    '  [!] Ongeldige keuze "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Client sluiten - proces voortdurend bewaken en beëindigen\n"+BAR+"\n\n  De docent ziet de client als \"verbroken\". Druk op Ctrl+C om deze modus te stoppen.",
    BAR+"\n  [2] Ontgrendelen - proces eenmalig beëindigen\n"+BAR,
    "    - Proces {V} niet gevonden", "    [OK] Proces {V} beëindigd",
    '  Gereed. De docent ziet de client als "verbroken".',
    BAR+"\n  [3] Webfilterstuurprogramma stoppen (tdnetfilter)\n"+BAR+"\n\n  Status: voer \"sc query tdnetfilter\" uit om de service te controleren",
    BAR+"\n  [4] TDFileFilter-stuurprogramma verwijderen\n"+BAR+"\n\n  Let op: stoppen kan mislukken als het stuurprogramma door de client wordt gebruikt.\n\n  Als de service als verwijderd gemarkeerd is maar nog bestaat, start het systeem opnieuw op.",
    "Druk op Enter om terug te keren naar het hoofdmenu...", "  Bedankt voor het gebruik. Tot ziens.",
    "  [!] Niet actief als beheerder. Opnieuw starten met verhoogde rechten proberen...",
    '  [X] Rechtenverhoging mislukt (de UAC-prompt is mogelijk geannuleerd).\n      Doorgaan met beperkte rechten: optie [3] [4] kan mislukken.\n      Klik met de rechtermuisknop en kies "Als beheerder uitvoeren" voor alle functies.',
    "Taal selecteren")

# 21 nl-BE (Vlaams)
add("nlBE", "Clientbeheerder voor elektronisch klaslokaal", "Auteur",
    "Client sluiten  proces voortdurend bewaken en beëindigen",
    "Ontgrendelen  proces eenmalig beëindigen",
    "Webfilterstuurprogramma stoppen  sc stop tdnetfilter",
    "TDFileFilter-stuurprogramma verwijderen  sc stop + sc delete",
    "Taal wijzigen", "Afsluiten", "Geef een nummer in en druk op Enter:",
    '  [!] Ongeldige keuze "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Client sluiten - proces voortdurend bewaken en beëindigen\n"+BAR+"\n\n  De leerkracht ziet de client als \"verbroken\". Druk op Ctrl+C om deze modus te stoppen.",
    BAR+"\n  [2] Ontgrendelen - proces eenmalig beëindigen\n"+BAR,
    "    - Proces {V} niet gevonden", "    [OK] Proces {V} beëindigd",
    '  Klaar. De leerkracht ziet de client als "verbroken".',
    BAR+"\n  [3] Webfilterstuurprogramma stoppen (tdnetfilter)\n"+BAR+"\n\n  Status: voer \"sc query tdnetfilter\" uit om de dienst te controleren",
    BAR+"\n  [4] TDFileFilter-stuurprogramma verwijderen\n"+BAR+"\n\n  Let op: stoppen kan mislukken als het stuurprogramma door de client wordt gebruikt.\n\n  Als de dienst als verwijderd gemarkeerd is maar nog bestaat, start het systeem opnieuw op.",
    "Druk op Enter om terug te keren naar het hoofdmenu...", "  Bedankt voor het gebruik. Tot ziens.",
    "  [!] Niet actief als beheerder. Opnieuw starten met verhoogde rechten proberen...",
    '  [X] Rechtenverhoging mislukt (de UAC-prompt is mogelijk geannuleerd).\n      Doorgaan met beperkte rechten: optie [3] [4] kan mislukken.\n      Klik met de rechtermuisknop en kies "Als beheerder uitvoeren" voor alle functies.',
    "Taal selecteren")

# 22 vi-VN
add("viVN", "Công cụ quản lý client lớp học điện tử", "Tác giả",
    "Đóng client  theo dõi và kết thúc tiến trình liên tục",
    "Mở khóa  kết thúc tiến trình một lần",
    "Dừng trình điều khiển lọc web  sc stop tdnetfilter",
    "Gỡ cài đặt trình điều khiển TDFileFilter  sc stop + sc delete",
    "Đổi ngôn ngữ", "Thoát", "Nhập số rồi nhấn Enter:",
    '  [!] Tùy chọn không hợp lệ "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Đóng client - theo dõi và kết thúc tiến trình liên tục\n"+BAR+"\n\n  Giáo viên sẽ thấy client là \"đã ngắt kết nối\". Nhấn Ctrl+C để dừng chế độ này.",
    BAR+"\n  [2] Mở khóa - kết thúc tiến trình một lần\n"+BAR,
    "    - Không tìm thấy tiến trình {V}", "    [OK] Đã kết thúc tiến trình {V}",
    '  Xong. Giáo viên sẽ thấy client là "đã ngắt kết nối".',
    BAR+"\n  [3] Dừng trình điều khiển lọc web (tdnetfilter)\n"+BAR+"\n\n  Trạng thái: chạy \"sc query tdnetfilter\" để kiểm tra dịch vụ",
    BAR+"\n  [4] Gỡ cài đặt trình điều khiển TDFileFilter\n"+BAR+"\n\n  Lưu ý: việc dừng có thể thất bại nếu trình điều khiển đang được client sử dụng.\n\n  Nếu dịch vụ được đánh dấu xóa nhưng vẫn còn, hãy khởi động lại hệ thống.",
    "Nhấn Enter để quay lại menu chính...", "  Cảm ơn bạn đã sử dụng. Tạm biệt.",
    "  [!] Không chạy với tư cách quản trị viên. Đang thử chạy lại với quyền cao hơn...",
    '  [X] Nâng quyền thất bại (có thể đã hủy lời nhắc UAC).\n      Tiếp tục với quyền hạn chế: tùy chọn [3] [4] có thể thất bại.\n      Nhấp chuột phải vào tệp này và chọn "Chạy với tư cách quản trị viên".',
    "Chọn ngôn ngữ")

# 23 pl-PL
add("plPL", "Narzędzie zarządzania klientem elektronicznej klasy", "Autor",
    "Zamknij klienta  monitoruj i kończ proces ciągle",
    "Odblokuj  zakończ proces jednorazowo",
    "Zatrzymaj sterownik filtrowania WWW  sc stop tdnetfilter",
    "Odinstaluj sterownik TDFileFilter  sc stop + sc delete",
    "Zmień język", "Wyjście", "Wpisz numer i naciśnij Enter:",
    '  [!] Nieprawidłowa opcja "{V".'.replace("{V", "{V}"),
    BAR+"\n  [1] Zamknij klienta - monitoruj i kończ proces ciągle\n"+BAR+"\n\n  Nauczyciel zobaczy klienta jako \"odłączony\". Naciśnij Ctrl+C, aby zatrzymać ten tryb.",
    BAR+"\n  [2] Odblokuj - zakończ proces jednorazowo\n"+BAR,
    "    - Nie znaleziono procesu {V}", "    [OK] Zakończono proces {V}",
    '  Gotowe. Nauczyciel zobaczy klienta jako "odłączony".',
    BAR+"\n  [3] Zatrzymaj sterownik filtrowania WWW (tdnetfilter)\n"+BAR+"\n\n  Status: uruchom \"sc query tdnetfilter\", aby sprawdzić usługę",
    BAR+"\n  [4] Odinstaluj sterownik TDFileFilter\n"+BAR+"\n\n  Uwaga: zatrzymanie może się nie udać, jeśli sterownik jest używany przez klienta.\n\n  Jeśli usługa jest oznaczona do usunięcia, ale nadal istnieje, zrestartuj system.",
    "Naciśnij Enter, aby wrócić do menu głównego...", "  Dziękujemy za używanie. Do widzenia.",
    "  [!] Nie działa jako administrator. Próba ponownego uruchomienia z podwyższonymi uprawnieniami...",
    '  [X] Podniesienie uprawnień nie udało się (monit UAC mógł zostać anulowany).\n      Kontynuowanie z ograniczonymi uprawnieniami: opcje [3] [4] mogą zawieść.\n      Kliknij prawym przyciskiem i wybierz "Uruchom jako administrator".',
    "Wybierz język")
