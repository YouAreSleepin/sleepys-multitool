import os, time, threading, shutil, string, secrets, random
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import ctypes
import keyboard

# Глобальная переменная для запоминания языка до Изнанки
last_normal_lang = "Русский"

# ---------- СЛОВАРИ ПЕРЕВОДОВ ----------
LANGUAGES = {
    "Русский": {
        "title": "Sleepy's Multitool", "theme": "Цвета:", "lang": "Язык:", "f8": "(F8 = Автоклик)",
        "tab_click": "Кликер", "tab_timer": "Таймер", "tab_ren": "Файлы", "tab_mon": "Монитор", 
        "tab_pwd": "Пароли", "tab_note": "Заметки", "tab_launch": "Запуск", "tab_stopwatch": "Секундомер", "tab_fun": "Приколы",
        "interval": "Интервал (сек):", "start": "▶ Старт", "stop": "⏹ Стоп", "status_stop": "🔴 Стоп", "status_click": "🟢 Кликаю...",
        "min": "Минут:", "prefix": "Префикс (например photo):", "rename": "Выбрать папку и переименовать",
        "pwd_lbl": "Пароль (16 символов):", "gen_pwd": "🎲 Сгенерить + скопировать",
        "save": "💾 Сохранить", "open": "📂 Открыть", "calc": "Калькулятор", "notepad": "Блокнот", "explorer": "Проводник", "paint": "Paint",
        "err_interval": "Интервал должен быть числом", "err_min": "Введи минуты числом", "time_up": "Время вышло!", "renamed": "Переименовано: {} файлов",
        "sw_start": "Старт", "sw_stop": "Стоп", "sw_reset": "Сброс", "sw_time": "00:00.00",
        "fun_nick": "Сгенерить ник", "fun_hack": "Взломать Пентагон", "fun_dab": "Даб", "fun_convert": "Конвертер валют",
        "hack_msg": "Подключение к серверам Пентагона...\nОбход файервола... 100%\nДоступ получен! (Шутка 😉)",
        "err_fun_num": "Введи число в поле для конвертации", "done": "Готово",
        "cur_base": "RUB"
    },
    "English": {
        "title": "Sleepy's Multitool", "theme": "Colors:", "lang": "Language:", "f8": "(F8 = Autoclick)",
        "tab_click": "Clicker", "tab_timer": "Timer", "tab_ren": "Files", "tab_mon": "Monitor", 
        "tab_pwd": "Passwords", "tab_note": "Notes", "tab_launch": "Launch", "tab_stopwatch": "Stopwatch", "tab_fun": "Fun",
        "interval": "Interval (sec):", "start": "▶ Start", "stop": "⏹ Stop", "status_stop": "🔴 Stop", "status_click": "🟢 Clicking...",
        "min": "Minutes:", "prefix": "Prefix (e.g. photo):", "rename": "Select folder and rename",
        "pwd_lbl": "Password (16 chars):", "gen_pwd": "🎲 Generate + copy",
        "save": "💾 Save", "open": "📂 Open", "calc": "Calculator", "notepad": "Notepad", "explorer": "Explorer", "paint": "Paint",
        "err_interval": "Interval must be a number", "err_min": "Enter minutes as number", "time_up": "Time's up!", "renamed": "Renamed: {} files",
        "sw_start": "Start", "sw_stop": "Stop", "sw_reset": "Reset", "sw_time": "00:00.00",
        "fun_nick": "Generate Nick", "fun_hack": "Hack Pentagon", "fun_dab": "Dab", "fun_convert": "Currency Converter",
        "hack_msg": "Connecting to Pentagon servers...\nBypassing firewall... 100%\nAccess granted! (Just kidding 😉)",
        "err_fun_num": "Enter a number in the convert field", "done": "Done",
        "cur_base": "USD"
    },
    "Español": {
        "title": "Sleepy's Multitool", "theme": "Colores:", "lang": "Idioma:", "f8": "(F8 = Autoclic)",
        "tab_click": "Clic", "tab_timer": "Temporizador", "tab_ren": "Archivos", "tab_mon": "Monitor", 
        "tab_pwd": "Contraseñas", "tab_note": "Notas", "tab_launch": "Lanzar", "tab_stopwatch": "Cronómetro", "tab_fun": "Diversión",
        "interval": "Intervalo (seg):", "start": "▶ Iniciar", "stop": "⏹ Detener", "status_stop": "🔴 Detener", "status_click": "🟢 Haciendo clic...",
        "min": "Minutos:", "prefix": "Prefijo (ej. foto):", "rename": "Seleccionar carpeta y renombrar",
        "pwd_lbl": "Contraseña (16 caracteres):", "gen_pwd": "🎲 Generar + copiar",
        "save": "💾 Guardar", "open": "📂 Abrir", "calc": "Calculadora", "notepad": "Bloc de notas", "explorer": "Explorador", "paint": "Paint",
        "err_interval": "El intervalo debe ser un número", "err_min": "Ingresa minutos como número", "time_up": "¡Tiempo terminado!", "renamed": "Renombrados: {} archivos",
        "sw_start": "Iniciar", "sw_stop": "Detener", "sw_reset": "Reiniciar", "sw_time": "00:00.00",
        "fun_nick": "Generar Nick", "fun_hack": "Hackear Pentágono", "fun_dab": "Dab", "fun_convert": "Convertidor de Moneda",
        "hack_msg": "Conectando a los servidores del Pentágono...\nEvadiendo el cortafuegos... 100%\n¡Acceso concedido! (Es broma 😉)",
        "err_fun_num": "Ingresa un número en el campo", "done": "Hecho",
        "cur_base": "EUR"
    },
    "Deutsch": {
        "title": "Sleepy's Multitool", "theme": "Farben:", "lang": "Sprache:", "f8": "(F8 = Autoklick)",
        "tab_click": "Klicker", "tab_timer": "Timer", "tab_ren": "Dateien", "tab_mon": "Monitor", 
        "tab_pwd": "Passwörter", "tab_note": "Notizen", "tab_launch": "Starten", "tab_stopwatch": "Stoppuhr", "tab_fun": "Spaß",
        "interval": "Intervall (sek):", "start": "▶ Start", "stop": "⏹ Stopp", "status_stop": "🔴 Stopp", "status_click": "🟢 Klicke...",
        "min": "Minuten:", "prefix": "Präfix (z.B. foto):", "rename": "Ordner wählen und umbenennen",
        "pwd_lbl": "Passwort (16 Zeichen):", "gen_pwd": "🎲 Generieren + kopieren",
        "save": "💾 Speichern", "open": "📂 Öffnen", "calc": "Rechner", "notepad": "Notizblock", "explorer": "Explorer", "paint": "Paint",
        "err_interval": "Intervall muss eine Zahl sein", "err_min": "Minuten als Zahl eingeben", "time_up": "Zeit abgelaufen!", "renamed": "Umbenannt: {} Dateien",
        "sw_start": "Start", "sw_stop": "Stopp", "sw_reset": "Zurücksetzen", "sw_time": "00:00.00",
        "fun_nick": "Nick generieren", "fun_hack": "Pentagon hacken", "fun_dab": "Dab", "fun_convert": "Währungsrechner",
        "hack_msg": "Verbindung zu Pentagon-Servern...\nFirewall umgehen... 100%\nZugriff gewährt! (Nur ein Witz 😉)",
        "err_fun_num": "Gib eine Zahl in das Feld ein", "done": "Fertig",
        "cur_base": "EUR"
    },
    "Français": {
        "title": "Sleepy's Multitool", "theme": "Couleurs:", "lang": "Langue:", "f8": "(F8 = Auto-clic)",
        "tab_click": "Cliqueur", "tab_timer": "Minuteur", "tab_ren": "Fichiers", "tab_mon": "Moniteur", 
        "tab_pwd": "Mots de passe", "tab_note": "Notes", "tab_launch": "Lancer", "tab_stopwatch": "Chronomètre", "tab_fun": "Fun",
        "interval": "Intervalle (sec):", "start": "▶ Démarrer", "stop": "⏹ Arrêter", "status_stop": "🔴 Arrêt", "status_click": "🟢 Clic...",
        "min": "Minutes:", "prefix": "Préfixe (ex. photo):", "rename": "Sélectionner dossier et renommer",
        "pwd_lbl": "Mot de passe (16 car):", "gen_pwd": "🎲 Générer + copier",
        "save": "💾 Sauvegarder", "open": "📂 Ouvrir", "calc": "Calculatrice", "notepad": "Bloc-notes", "explorer": "Explorateur", "paint": "Paint",
        "err_interval": "L'intervalle doit être un nombre", "err_min": "Entrez les minutes en nombre", "time_up": "Temps écoulé!", "renamed": "Renommés: {} fichiers",
        "sw_start": "Démarrer", "sw_stop": "Arrêter", "sw_reset": "Réinitialiser", "sw_time": "00:00.00",
        "fun_nick": "Générer un pseudo", "fun_hack": "Hacker le Pentagone", "fun_dab": "Dab", "fun_convert": "Convertisseur de devises",
        "hack_msg": "Connexion aux serveurs du Pentagone...\nContournement du pare-feu... 100%\nAccès accordé! (Je plaisante 😉)",
        "err_fun_num": "Entrez un nombre dans le champ", "done": "Terminé",
        "cur_base": "EUR"
    },
    "Українська": {
        "title": "Sleepy's Multitool", "theme": "Кольори:", "lang": "Мова:", "f8": "(F8 = Автоклік)",
        "tab_click": "Клікер", "tab_timer": "Таймер", "tab_ren": "Файли", "tab_mon": "Монітор", 
        "tab_pwd": "Паролі", "tab_note": "Нотатки", "tab_launch": "Запуск", "tab_stopwatch": "Секундомір", "tab_fun": "Приколи",
        "interval": "Інтервал (сек):", "start": "▶ Старт", "stop": "⏹ Стоп", "status_stop": "🔴 Стоп", "status_click": "🟢 Клікаю...",
        "min": "Хвилин:", "prefix": "Префікс (напр. photo):", "rename": "Вибрати папку і перейменувати",
        "pwd_lbl": "Пароль (16 символів):", "gen_pwd": "🎲 Згенерувати + скопіювати",
        "save": "💾 Зберегти", "open": "📂 Відкрити", "calc": "Калькулятор", "notepad": "Блокнот", "explorer": "Провідник", "paint": "Paint",
        "err_interval": "Інтервал має бути числом", "err_min": "Введи хвилини числом", "time_up": "Час вийшов!", "renamed": "Перейменовано: {} файлів",
        "sw_start": "Старт", "sw_stop": "Стоп", "sw_reset": "Скидання", "sw_time": "00:00.00",
        "fun_nick": "Згенерувати нік", "fun_hack": "Зламати Пентагон", "fun_dab": "Даб", "fun_convert": "Конвертер валют",
        "hack_msg": "Підключення до серверів Пентагону...\nОбхід брандмауера... 100%\nДоступ отримано! (Жарт 😉)",
        "err_fun_num": "Введи число в поле для конвертації", "done": "Готово",
        "cur_base": "UAH"
    },
    "The Upside Down": {
        "title": "lootlitiM s'ypeelS", "theme": ":sroloC", "lang": ":egaugnaL", "f8": ")kcilcotuA = 8F(",
        "tab_click": "rekcilC", "tab_timer": "remiT", "tab_ren": "seliF", "tab_mon": "rotinoM", 
        "tab_pwd": "sdrawssaP", "tab_note": "setoN", "tab_launch": "hcnuaL", "tab_stopwatch": "hctawpotS", "tab_fun": "nuF",
        "interval": ": )ces( lavretnI", "start": "tratS ◀", "stop": "potS ⏹", "status_stop": "potS 🔴", "status_click": "...gnikcilC 🟢",
        "min": ":setuM", "prefix": ": )otohp .g.e( xiferP", "rename": "emaner dna redlof tceleS",
        "pwd_lbl": ": )srahc 61( drowssaP", "gen_pwd": "ypoc + etareneG 🎲",
        "save": "evaS 💾", "open": "nepO 📂", "calc": "rotaluclaC", "notepad": "padetoN", "explorer": "rerolpxE", "paint": "tniaP",
        "err_interval": "rebmun a eb tsum lavretnI", "err_min": "rebmun a sa setunim retnE", "time_up": "!pu s'emiT", "renamed": "selif {} :demaneR",
        "sw_start": "tratS", "sw_stop": "potS", "sw_reset": "teseR", "sw_time": "00:00.00",
        "fun_nick": "kciN etareneG", "fun_hack": "nogatneP kcaH", "fun_dab": "baD", "fun_convert": "retrevnoC ycnernuC",
        "hack_msg": "...srevres nogatneP ot noitcennoC\n...llawerif gnidypaB %001\n)!gnidnik tsuJ( !detnarg sseccA",
        "err_fun_num": "dleif eht ni rebmun a retnE", "done": "enoD",
        "cur_base": "UPSIDE" # Заглушка
    }
}

# ---------- АВТОКЛИКЕР ----------
clicking = threading.Event()

def click_loop(interval):
    while clicking.is_set():
        ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
        ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)
        time.sleep(interval)

def toggle_clicker(event=None):
    if clicking.is_set(): stop_click()
    else: start_click()

def start_click(event=None):
    lang = LANGUAGES[lang_var.get()]
    try:
        interval = float(entry_interval.get())
        if interval < 0.01:
            interval = 0.01
            entry_interval.delete(0, tk.END)
            entry_interval.insert(0, "0.01")
    except ValueError:
        if event is None: messagebox.showerror("Error", lang["err_interval"])
        return
    clicking.set()
    threading.Thread(target=click_loop, args=(interval,), daemon=True).start()
    root.after(0, lambda: label_click.config(text=lang["status_click"], foreground=THEMES[theme_var.get()]["btn"]))
    root.after(0, lambda: root.title(f"{lang['title']} [{lang['tab_click']}]"))

def stop_click(event=None):
    lang = LANGUAGES[lang_var.get()]
    clicking.clear()
    root.after(0, lambda: label_click.config(text=lang["status_stop"], foreground="#f44336"))
    root.after(0, lambda: root.title(lang["title"]))

keyboard.on_press_key("F8", toggle_clicker)

# ---------- ТАЙМЕР ----------
timer_job = None

def start_timer():
    global timer_job
    lang = LANGUAGES[lang_var.get()]
    if timer_job: root.after_cancel(timer_job)
    raw_val = entry_min.get().replace("...", "").strip()
    try:
        total_mins = int(raw_val)
        if total_mins < 0: total_mins = 0
        if total_mins > 999:
            total_mins = 999
            entry_min.delete(0, tk.END)
            entry_min.insert(0, "999...")
        else:
            entry_min.delete(0, tk.END)
            entry_min.insert(0, str(total_mins))
    except ValueError:
        messagebox.showerror("Error", lang["err_min"])
        return
    tick(total_mins * 60)

def tick(remaining):
    global timer_job
    lang = LANGUAGES[lang_var.get()]
    if remaining < 0:
        label_timer.config(text="00:00")
        root.bell()
        messagebox.showinfo("Timer", lang["time_up"])
        timer_job = None
        return
    m, s = divmod(remaining, 60)
    if m > 99: label_timer.config(text=f"{m:03d}:{s:02d}")
    else: label_timer.config(text=f"{m:02d}:{s:02d}")
    timer_job = root.after(1000, tick, remaining - 1)

def stop_timer():
    global timer_job
    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None
        label_timer.config(text="00:00")

# ---------- СЕКУНДОМЕР ----------
sw_running = False
sw_start_time = 0
sw_elapsed = 0

def sw_update():
    if sw_running:
        elapsed = time.time() - sw_start_time + sw_elapsed
        m = int(elapsed // 60)
        s = int(elapsed % 60)
        ms = int((elapsed * 100) % 100)
        label_sw.config(text=f"{m:02d}:{s:02d}.{ms:02d}")
        root.after(30, sw_update)

def sw_toggle():
    global sw_running, sw_start_time, sw_elapsed
    lang = LANGUAGES[lang_var.get()]
    if sw_running:
        sw_running = False
        sw_elapsed = time.time() - sw_start_time + sw_elapsed
        btn_sw_start.config(text=lang["sw_start"])
    else:
        sw_running = True
        sw_start_time = time.time()
        btn_sw_start.config(text=lang["sw_stop"])
        sw_update()

def sw_reset():
    global sw_running, sw_elapsed
    lang = LANGUAGES[lang_var.get()]
    sw_running = False
    sw_elapsed = 0
    label_sw.config(text=lang["sw_time"])
    btn_sw_start.config(text=lang["sw_start"])

# ---------- ПЕРЕИМЕНОВЩИК ----------
def rename_files():
    folder = filedialog.askdirectory()
    if not folder: return
    lang = LANGUAGES[lang_var.get()]
    prefix = entry_prefix.get().strip() or "file"
    files = [f for f in sorted(os.listdir(folder)) if os.path.isfile(os.path.join(folder, f))]
    for i, f in enumerate(files, 1):
        ext = os.path.splitext(f)[1]
        os.rename(os.path.join(folder, f), os.path.join(folder, f"{prefix}_{i:03d}{ext}"))
    messagebox.showinfo(lang["done"], lang["renamed"].format(len(files)))

# ---------- МОНИТОР ----------
class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]

def update_monitor():
    mem = MEMORYSTATUSEX()
    mem.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem))
    used_gb = (mem.ullTotalPhys - mem.ullAvailPhys) / (1024**3)
    total_gb = mem.ullTotalPhys / (1024**3)
    label_ram.config(text=f"RAM: {used_gb:.1f} / {total_gb:.1f} GB  ({mem.dwMemoryLoad}%)", foreground=THEMES[theme_var.get()]["fg"])
    total, used, _ = shutil.disk_usage("C:\\")
    label_disk.config(text=f"Disk C: {used/(1024**3):.0f} / {total/(1024**3):.0f} GB")
    root.after(1000, update_monitor)

# ---------- ПАРОЛИ И ЗАМЕТКИ ----------
def gen_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    pwd = "".join(secrets.choice(chars) for _ in range(16))
    entry_pwd.delete(0, tk.END)
    entry_pwd.insert(0, pwd)
    root.clipboard_clear()
    root.clipboard_append(pwd)

def save_note():
    path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt")])
    if path:
        with open(path, "w", encoding="utf-8") as f: f.write(text_note.get("1.0", tk.END))

def load_note():
    path = filedialog.askopenfilename(filetypes=[("Text", "*.txt")])
    if path:
        with open(path, "r", encoding="utf-8") as f:
            text_note.delete("1.0", tk.END)
            text_note.insert("1.0", f.read())

def launch(cmd):
    try: os.startfile(cmd)
    except Exception as e: messagebox.showerror("Error", str(e))

# ---------- ПРИКОЛЫ ----------
def gen_nick():
    prefixes = ["1x_", "z_", "vx_", "_", "ttv_", "ez_", "qt_", "y_", "not_", "its_", "x_"]
    names = ["kry", "zen", "vox", "nyx", "zix", "luv", "slp", "fade", "ez", "kek", "pyro", "void", "sly"]
    suffixes = ["_uwu", "1", "69", "777", "_pro", "_gg", "xd", "0", "2k", "tty", "off", "uwu", "_tv"]

    nick = random.choice(prefixes) + random.choice(names) + random.choice(suffixes)
    while "__" in nick:
        nick = nick.replace("__", "_")
        
    entry_fun.delete(0, tk.END)
    entry_fun.insert(0, nick)
    root.clipboard_clear()
    root.clipboard_append(nick)

def hack_pentagon():
    lang = LANGUAGES[lang_var.get()]
    messagebox.showinfo(lang["fun_hack"], lang["hack_msg"])

def fun_dab():
    dabs = ["(⌐■_■)", "ᕕ( ᐛ )ᕗ", "┬─┬ノ( º _ ºノ)", "( ͡° ͜ʖ ͡°)", "(╯°□°)╯︵ ┻━┻"]
    entry_fun.delete(0, tk.END)
    entry_fun.insert(0, random.choice(dabs))

def convert_currency():
    lang = LANGUAGES[lang_var.get()]
    base = lang["cur_base"]
    
    # Логика Изнанки: берем валюту предыдущего языка
    if base == "UPSIDE":
        base = LANGUAGES[last_normal_lang]["cur_base"]
        reverse = True # Переворачиваем текст в конце
    else:
        reverse = False
        
    try:
        val = float(entry_fun.get())
        
        if base == "RUB":
            usd = val / 95.0
            eur = val / 105.0
            res = f"{val} RUB = {usd:.2f} USD = {eur:.2f} EUR"
        elif base == "USD":
            rub = val * 95.0
            eur = val * 0.92
            res = f"{val} USD = {rub:.2f} RUB = {eur:.2f} EUR"
        elif base == "EUR":
            rub = val * 105.0
            usd = val * 1.08
            res = f"{val} EUR = {rub:.2f} RUB = {usd:.2f} USD"
        elif base == "UAH":
            usd = val / 39.0
            eur = val / 42.0
            res = f"{val} UAH = {usd:.2f} USD = {eur:.2f} EUR"
        else:
            res = f"{val} = ???"

        if reverse:
            res = res[::-1] # Переворачиваем строку задом наперед для Изнанки!

        entry_fun.delete(0, tk.END)
        entry_fun.insert(0, res)
    except ValueError:
        messagebox.showerror("Error", lang["err_fun_num"])

# ================== ТЕМЫ ==================
THEMES = {
    "black and white": {"bg": "#000000", "fg": "#ffffff", "accent": "#222222", "btn": "#ffffff", "text_bg": "#111111", "text_fg": "#ffffff"},
    "corncolor":       {"bg": "#000000", "fg": "#ffffff", "accent": "#222222", "btn": "#ff9000", "text_bg": "#111111", "text_fg": "#ffffff"},
    "native dark":     {"bg": "#1e1e1e", "fg": "#d4d4d4", "accent": "#2d2d2d", "btn": "#007acc", "text_bg": "#252526", "text_fg": "#d4d4d4"},
    "native light":    {"bg": "#f3f3f3", "fg": "#000000", "accent": "#e5e5e5", "btn": "#005fb8", "text_bg": "#ffffff", "text_fg": "#000000"},
    "redux dark":      {"bg": "#212121", "fg": "#eeeeee", "accent": "#424242", "btn": "#bb86fc", "text_bg": "#121212", "text_fg": "#eeeeee"},
    "matrix":          {"bg": "#000000", "fg": "#00ff41", "accent": "#003b00", "btn": "#008f11", "text_bg": "#001100", "text_fg": "#00ff41"},
    "vscode":          {"bg": "#1e1e1e", "fg": "#cccccc", "accent": "#333333", "btn": "#007acc", "text_bg": "#252526", "text_fg": "#cccccc"},
    "white and black": {"bg": "#ffffff", "fg": "#000000", "accent": "#e0e0e0", "btn": "#000000", "text_bg": "#f5f5f5", "text_fg": "#000000"},
    "Synthwave":       {"bg": "#2b213a", "fg": "#f92aad", "accent": "#36f9f6", "btn": "#ff7edb", "text_bg": "#1a1423", "text_fg": "#ff7edb"},
}

def apply_theme(event=None):
    t = THEMES[theme_var.get()]
    root.configure(bg=t["bg"])
    style.configure(".", background=t["bg"], foreground=t["fg"])
    style.configure("TNotebook", background=t["bg"])
    style.configure("TNotebook.Tab", background=t["accent"], foreground=t["bg"], padding=[15, 5])
    style.map("TNotebook.Tab", background=[("selected", t["btn"])], foreground=[("selected", t["bg"])])
    style.configure("TFrame", background=t["bg"])
    style.configure("TLabel", background=t["bg"], foreground=t["fg"])
    style.configure("TButton", background=t["accent"], foreground=t["bg"], borderwidth=0, focuscolor=t["bg"])
    style.map("TButton", background=[("active", t["btn"])])
    style.configure("TEntry", fieldbackground=t["accent"], foreground=t["bg"], borderwidth=0)
    text_note.configure(bg=t["text_bg"], fg=t["text_fg"], insertbackground=t["fg"])

# ================== СМЕНА ЯЗЫКА ==================
def apply_language(event=None):
    global last_normal_lang
    current_lang = lang_var.get()
    
    # Если выбран не Изнанка, запоминаем этот язык
    if current_lang != "The Upside Down":
        last_normal_lang = current_lang
        
    lang = LANGUAGES[current_lang]
    root.title(lang["title"])
    lbl_theme.config(text=lang["theme"])
    lbl_lang.config(text=lang["lang"])
    lbl_f8.config(text=lang["f8"])
    
    nb.tab(0, text=lang["tab_click"])
    nb.tab(1, text=lang["tab_timer"])
    nb.tab(2, text=lang["tab_stopwatch"])
    nb.tab(3, text=lang["tab_ren"])
    nb.tab(4, text=lang["tab_mon"])
    nb.tab(5, text=lang["tab_pwd"])
    nb.tab(6, text=lang["tab_note"])
    nb.tab(7, text=lang["tab_launch"])
    nb.tab(8, text=lang["tab_fun"])
    
    lbl_interval.config(text=lang["interval"])
    btn_start.config(text=lang["start"])
    btn_stop.config(text=lang["stop"])
    if not clicking.is_set(): label_click.config(text=lang["status_stop"])
    
    lbl_min.config(text=lang["min"])
    lbl_prefix.config(text=lang["prefix"])
    btn_rename.config(text=lang["rename"])
    lbl_pwd.config(text=lang["pwd_lbl"])
    btn_gen_pwd.config(text=lang["gen_pwd"])
    btn_save.config(text=lang["save"])
    btn_open.config(text=lang["open"])
    
    btn_calc.config(text=lang["calc"])
    btn_notepad.config(text=lang["notepad"])
    btn_explorer.config(text=lang["explorer"])
    btn_paint.config(text=lang["paint"])
    
    btn_sw_reset.config(text=lang["sw_reset"])
    if not sw_running:
        btn_sw_start.config(text=lang["sw_start"])
        if sw_elapsed == 0: label_sw.config(text=lang["sw_time"])
        
    btn_fun_nick.config(text=lang["fun_nick"])
    btn_fun_hack.config(text=lang["fun_hack"])
    btn_fun_dab.config(text=lang["fun_dab"])
    btn_fun_convert.config(text=lang["fun_convert"])

# ================== ОКНО ==================
root = tk.Tk()
root.geometry("750x680")
try:
    root.iconbitmap("icon.ico")
except:
    pass # Если файла нет, программа не вылетит с ошибкой 

style = ttk.Style()
style.theme_use("clam")

top_frame = ttk.Frame(root)
top_frame.pack(fill="x", padx=10, pady=5)

lbl_theme = ttk.Label(top_frame, text="Цвета:")
lbl_theme.pack(side="left", padx=5)
theme_var = tk.StringVar(value="native dark")
theme_box = ttk.Combobox(top_frame, textvariable=theme_var, values=list(THEMES.keys()), state="readonly", width=15)
theme_box.pack(side="left", padx=5)
theme_box.bind("<<ComboboxSelected>>", apply_theme)

lbl_lang = ttk.Label(top_frame, text="Язык:")
lbl_lang.pack(side="left", padx=15)
lang_var = tk.StringVar(value="Русский")
lang_box = ttk.Combobox(top_frame, textvariable=lang_var, values=list(LANGUAGES.keys()), state="readonly", width=15)
lang_box.pack(side="left", padx=5)
lang_box.bind("<<ComboboxSelected>>", apply_language)

lbl_f8 = ttk.Label(top_frame, text="(F8 = Автоклик)", font=("Segoe UI", 9, "italic"))
lbl_f8.pack(side="right", padx=10)

nb = ttk.Notebook(root)
nb.pack(fill="both", expand=True, padx=10, pady=5)

# --- Кликер ---
tab_click = ttk.Frame(nb); nb.add(tab_click, text="Кликер")
lbl_interval = ttk.Label(tab_click, text="Интервал (сек):", font=("Segoe UI", 12)); lbl_interval.pack(pady=20)
entry_interval = ttk.Entry(tab_click, width=10, font=("Segoe UI", 12), justify="center")
entry_interval.insert(0, "0.1"); entry_interval.pack()
frame_click_btns = ttk.Frame(tab_click); frame_click_btns.pack(pady=15)
btn_start = ttk.Button(frame_click_btns, text="▶ Старт", command=start_click); btn_start.pack(side="left", padx=15)
btn_stop = ttk.Button(frame_click_btns, text="⏹ Стоп", command=stop_click); btn_stop.pack(side="left", padx=15)
label_click = ttk.Label(tab_click, text="🔴 Стоп", font=("Segoe UI", 14, "bold")); label_click.pack(pady=15, expand=True)

# --- Таймер ---
tab_timer = ttk.Frame(nb); nb.add(tab_timer, text="Таймер")
lbl_min = ttk.Label(tab_timer, text="Минут:", font=("Segoe UI", 12)); lbl_min.pack(pady=20)
entry_min = ttk.Entry(tab_timer, width=15, font=("Segoe UI", 12), justify="center")
entry_min.insert(0, "5"); entry_min.pack()
frame_timer_btns = ttk.Frame(tab_timer); frame_timer_btns.pack(pady=15)
ttk.Button(frame_timer_btns, text="Старт", command=start_timer).pack(side="left", padx=15)
ttk.Button(frame_timer_btns, text="Стоп", command=stop_timer).pack(side="left", padx=15)
label_timer = ttk.Label(tab_timer, text="00:00", font=("Consolas", 46, "bold")); label_timer.pack(pady=15, expand=True)

# --- Секундомер ---
tab_sw = ttk.Frame(nb); nb.add(tab_sw, text="Секундомер")
label_sw = ttk.Label(tab_sw, text="00:00.00", font=("Consolas", 54, "bold")); label_sw.pack(pady=30, expand=True)
frame_sw_btns = ttk.Frame(tab_sw); frame_sw_btns.pack(pady=20)
btn_sw_start = ttk.Button(frame_sw_btns, text="Старт", command=sw_toggle); btn_sw_start.pack(side="left", padx=10)
btn_sw_reset = ttk.Button(frame_sw_btns, text="Сброс", command=sw_reset); btn_sw_reset.pack(side="left", padx=10)

# --- Файлы ---
tab_ren = ttk.Frame(nb); nb.add(tab_ren, text="Файлы")
lbl_prefix = ttk.Label(tab_ren, text="Префикс (например photo):", font=("Segoe UI", 12)); lbl_prefix.pack(pady=20)
entry_prefix = ttk.Entry(tab_ren, width=25, font=("Segoe UI", 12), justify="center")
entry_prefix.insert(0, "file"); entry_prefix.pack()
btn_rename = ttk.Button(tab_ren, text="Выбрать папку и переименовать", command=rename_files)
btn_rename.pack(pady=20, expand=True)

# --- Монитор ---
tab_mon = ttk.Frame(nb); nb.add(tab_mon, text="Монитор")
label_ram = ttk.Label(tab_mon, text="RAM: ...", font=("Segoe UI", 18)); label_ram.pack(pady=30, expand=True)
label_disk = ttk.Label(tab_mon, text="Диск C: ...", font=("Segoe UI", 18)); label_disk.pack(pady=30, expand=True)
update_monitor()

# --- Пароли ---
tab_pwd = ttk.Frame(nb); nb.add(tab_pwd, text="Пароли")
lbl_pwd = ttk.Label(tab_pwd, text="Пароль (16 символов):", font=("Segoe UI", 12)); lbl_pwd.pack(pady=20)
entry_pwd = ttk.Entry(tab_pwd, width=35, font=("Consolas", 16), justify="center"); entry_pwd.pack(pady=10)
btn_gen_pwd = ttk.Button(tab_pwd, text="🎲 Сгенерить + скопировать", command=gen_password); btn_gen_pwd.pack(pady=20, expand=True)

# --- Заметки ---
tab_note = ttk.Frame(nb); nb.add(tab_note, text="Заметки")
text_note = tk.Text(tab_note, font=("Segoe UI", 12), borderwidth=0, wrap="word")
text_note.pack(fill="both", expand=True, padx=15, pady=15) 
frm_note = ttk.Frame(tab_note); frm_note.pack(pady=10)
btn_save = ttk.Button(frm_note, text="💾 Сохранить", command=save_note); btn_save.pack(side="left", padx=15)
btn_open = ttk.Button(frm_note, text="📂 Открыть", command=load_note); btn_open.pack(side="left", padx=15)

# --- Запуск ---
tab_launch = ttk.Frame(nb); nb.add(tab_launch, text="Запуск")
frm_launch = ttk.Frame(tab_launch); frm_launch.pack(expand=True) 
btn_calc = ttk.Button(frm_launch, text="Калькулятор", width=30, command=lambda: launch("calc.exe")); btn_calc.pack(pady=8)
btn_notepad = ttk.Button(frm_launch, text="Блокнот", width=30, command=lambda: launch("notepad.exe")); btn_notepad.pack(pady=8)
btn_explorer = ttk.Button(frm_launch, text="Проводник", width=30, command=lambda: launch("explorer.exe")); btn_explorer.pack(pady=8)
btn_paint = ttk.Button(frm_launch, text="Paint", width=30, command=lambda: launch("mspaint.exe")); btn_paint.pack(pady=8)

# --- Приколы ---
tab_fun = ttk.Frame(nb); nb.add(tab_fun, text="Приколы")
entry_fun = ttk.Entry(tab_fun, width=45, font=("Consolas", 12), justify="center"); entry_fun.pack(pady=20)
frm_fun = ttk.Frame(tab_fun); frm_fun.pack(expand=True)
btn_fun_nick = ttk.Button(frm_fun, text="Сгенерить ник", width=30, command=gen_nick); btn_fun_nick.pack(pady=8)
btn_fun_hack = ttk.Button(frm_fun, text="Взломать Пентагон", width=30, command=hack_pentagon); btn_fun_hack.pack(pady=8)
btn_fun_dab = ttk.Button(frm_fun, text="Даб", width=30, command=fun_dab); btn_fun_dab.pack(pady=8)
btn_fun_convert = ttk.Button(frm_fun, text="Конвертер валют", width=30, command=convert_currency); btn_fun_convert.pack(pady=8)

apply_theme() 
apply_language()
root.mainloop()