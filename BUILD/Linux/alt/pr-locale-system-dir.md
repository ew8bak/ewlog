# PR в ew8bak/ewlog: поиск переводов в системном каталоге

Ветка: `feat/locale-system-dir` (отведена от `d57dae7`, без упаковки —
только изменение кода).
Коммит: `1661a94`.

Заголовок PR:

```
Look for translations in <prefix>/share/ewlog/locale
```

Текст:

```
When EWLog is installed from a distribution package, translation files are
placed in /usr/share/ewlog/locale, but the program only looks in
$HOME/EWLog/locale and silently falls back to English until the user opens
the menu and downloads the language again.

This adds a small LocaleDir() helper in InitDB_dm:

  * if $HOME/EWLog/locale exists, it is used — portable builds behave
    exactly as before;
  * otherwise <prefix>/share/ewlog/locale is tried, computed from the
    executable path and followed by /usr/share/ewlog/locale as a fallback.

Only the reading paths are changed (menu language selection, language list,
startup SetDefaultLang). The language downloader keeps writing to the
user's directory, so nothing changes for users who install translations
themselves.

Testing (ALT Linux Sisyphus, fpc 3.2.3, lazarus 4.8, gtk2):
  * project builds without warnings;
  * SetDefaultLang('ru', LocaleDir) returns 'ru', i.e. ewlog.ru.po is
    found and loaded from /usr/share/ewlog/locale;
  * no 'locale' directory is created in $HOME/EWLog after start;
  * the packaged program starts, except.err stays empty.

Fixes the distro case for Debian, Fedora and ALT alike.
```

## Как отправить

```bash
git push origin feat/locale-system-dir
# затем на GitHub: Compare & pull request -> base: ew8bak/ewlog master
```

В теле PR сослаться на issue: `Refs #23`.

## Что останется в пакете

Патч `ewlog-1.5.1-system-locale-dir.patch` в `BUILD/Linux/alt/ewlog/` — это
ровно тот же diff. После того как PR примут в апстрим, патч из пакета
удаляется (и `Patch0` из спеки), больше ничего менять не нужно.
