# Гайд по инструментам: Reverse Engineering

---

## 1. Первичный триаж бинаря (`file`, `strings`, `ltrace`, `strace`)

- **Что это:** стандартные Linux-утилиты, которые за 30 секунд показывают, с чем мы имеем дело.
- **Когда применять:** в первую минуту на любой файл без расширения или `.exe`/`.elf`.
- **Живой пример:**
  ```bash
  # 1. Определить архитектуру и тип файла (ELF 64-bit, UPX packed, .NET, Python?)
  file ./task

  # 2. Поискать читаемые строки (подсказки, формат флага, сообщения об ошибке)
  strings -n 6 ./task | grep -iE "flag|ctf|pass|wrong|correct"

  # 3. Посмотреть вызовы библиотечных функций (например, strcmp) при запуске с тестовым вводом
  echo "test123" | ltrace ./task

  # 4. Посмотреть системные вызовы (какие файлы открывает программа)
  strace -e trace=openat,read ./task
  ```
- **Что скопировать в ИИ:** вывод `file` и интересные фрагменты из `strings`/`ltrace`.

---

## 2. Ghidra — как быстро получить C-псевдокод для DeepSeek/Qwen

- **Что это:** бесплатный декомпилятор, переводящий машинный код в читаемый C-подобный псевдокод.
- **Когда применять:** `strings` и `ltrace` не дали ответ, логика скрыта внутри алгоритма проверки.
- **Живой пример по шагам:**
  1. Запусти Ghidra → `File → New Project` → перетащи бинарный файл в окно проекта → двойной клик → `Analyze` (оставь настройки по умолчанию, нажми `Analyze`).
  2. Слева в `Symbol Tree` раскрой `Functions` и найди `main` (или открой `Search → For Strings`, найди `"Wrong"` / `"Correct"` и перейди по XREF-ссылке на функцию, которая использует эту строку).
  3. Справа откроется окно **Decompile** с C-псевдокодом.
  4. Выдели текст функции `main` и связанных с ней функций проверки (`Ctrl+A` → `Ctrl+C`).
- **Что скопировать в ИИ:** скопированный C-псевдокод в промпт №1 из [prompts/03-reverse.md](../prompts/03-reverse.md).

---

## 3. Распаковка Python (`.exe` / `.pyc`) и .NET / Android

- **Что это:** специализированные декомпиляторы для языков высокого уровня (часто дают почти 100% исходный код).
- **Когда применять:** `file` или `strings` показали `PyInstaller`, `Python`, `.NET assembly` или вам дали `.apk`.
- **Живые примеры:**
  ```bash
  # Python PyInstaller (.exe -> .pyc -> исходник)
  python pyinstxtractor.py task.exe
  # Внутри task.exe_extracted ищи главный файл <name>.pyc и декомпилируй через pycdc / uncompyle6:
  pycdc task.exe_extracted/main.pyc > main_decompiled.py
  ```
  - **C# / .NET:** открой `.exe`/`.dll` в **ILSpy** или **AvaloniaILSpy** → сразу увидишь чистый C#-код.
  - **Android (`.apk`):** открой `.apk` в **jadx-gui** → `Text Search` (`Ctrl+Shift+F`) по слову `flag{` или `check`.
- **Что скопировать в ИИ:** восстановленный Python/C#/Java код в промпт №4 из [prompts/03-reverse.md](../prompts/03-reverse.md).

---

## 4. Деобфускация JS (`de4js` — `https://de4js.bloggerbyte.net/`)

- **Что это:** онлайн-деобфускатор JavaScript (JSFuck, Obfuscator.io, Packer, Eval).
- **Когда применять:** скрипт выглядит как нечитаемая каша из `eval(function(p,a,c,k,e,d)...)` или массивов `_0x4f2a`.
- **Живой пример:**
  1. Вставь JS в окно `de4js` → выбери метод или `Eval` / `Auto Decode`.
  2. Нажми `Unpack` / `Format`.
- **Что скопировать в ИИ:** уже очищенный JS-код в **Qwen** через промпт №5 из [prompts/01-web.md](../prompts/01-web.md).
