# Заявка в Bugzilla ALT: новый пакет

Проверенный путь: в Bugzilla есть специальный продукт для новых пакетов.

```
https://bugzilla.altlinux.org/enter_bug.cgi?product=New%2Fproposed%20packages
```

Поля:

| Поле | Значение |
|---|---|
| Product | **New/proposed packages** |
| Component | **Обычный репозиторий** |
| Version | Sisyphus |
| Summary | `ewlog: новый пакет (журнал радиолюбителя) + недостающие компоненты Lazarus` |
| Type | enhancement |

## Description

```
Предлагаю в Sisyphus пакет ewlog — журнал радиолюбителя на SQLite,
Lazarus/LCL, GPL-2.0. Аналог cqrlog уже есть, ewlog дополняет его:
интерфейс в стиле UR5EQF_Log, ADIF, eQSL/LoTW, DX-кластер, WSJT-X/JTDX,
управление трансивером через hamlib (rigctld).

Спрос есть: в трекере проекта открыт issue #23 с просьбой собрать пакет
именно для Sisyphus, двое разных пользователей:
https://github.com/ew8bak/ewlog/issues/23

Вместе с ним нужны три компонента Lazarus, которых в Sisyphus сейчас нет:

  - lazarus-synapse    - Synapse (laz_synapse), GPL-2.0,
                         https://github.com/geby/synapse
  - lazarus-uniqueinstance - TUniqueInstance, LGPL-2.0,
                         https://github.com/Alexey-T/UniqueInstance
  - lazmapviewer       - карты для LCL, LGPL-2.0 с linking exception,
                         источник - Lazarus CCR SVN (не GitHub):
                         https://svn.code.sf.net/p/lazarus-ccr/svn/components/lazmapviewer
                         последний коммит каталога r9985

Про synapse и uniqueinstance отдельно: до Lazarus 4.0 они лежали в
components/ исходников Lazarus, в 4.8 их там больше нет - переехали в OPM.
Без них не собирается не только ewlog, но и любое Lazarus-приложение,
использующее Synapse или TUniqueInstance. Возможно, правильнее добавить
их в подпакет lazarus-additional, а не заводить отдельные пакеты - на
усмотрение мейнтейнера lazarus.

Всё уже собрано и проверено в контейнере alt:sisyphus
(fpc 3.2.3-alt4, lazarus 4.8-alt2):

  - четыре RPM собираются rpmbuild -bb без --nodeps, BuildRequires
    резолвятся из Sisyphus;
  - ewlog-1.5.1-alt1.x86_64.rpm = 6.0M, установлен и запущен под Xvfb:
    программа создаёт ~/EWLog, except.err пуст;
  - бинарь требует glibc >= 2.34, зависит от gtk2 (как весь Lazarus);
  - сборка идёт с изолированным --pcp, в hasher проблем не будет.

Спеки, .gear/rules и README с порядком сборки:
https://github.com/EzikMarconi/ewlog/tree/master/BUILD/Linux/alt

Патч к коду (поиск переводов в /usr/share/ewlog/locale) отправлен
апстриму отдельным PR; до его приёма патч лежит в пакете.

Готов доделать appstream metainfo и починить замечания repocop/rpmlint.
Нужен мейнтейнер-поручитель либо подсказка, как залить в git.alt.
```

## Приложить

- `ewlog.spec`, `ewlog-1.5.1-system-locale-dir.patch`;
- спеки трёх компонентов;
- `README.md` из `BUILD/Linux/alt/`.

Вложения в Bugzilla — обычные файлы, заворачивать в архив не обязательно.

## Почему не devel@

`devel@lists.altlinux.org` — модерируемая рассылка: согласно правилам,
модератор подписывает туда только членов ALT Linux Team и кандидатов с
адресом `@altlinux.org`. Письмо со стороны туда просто не пройдёт, ждать
ответа бессмысленно.
