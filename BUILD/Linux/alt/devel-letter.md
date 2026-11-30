# Письмо в devel@altlinux.org

Тема:

```
Пакеты для Sisyphus: ewlog и три недостающих компонента Lazarus (synapse, uniqueinstance, lazmapviewer)
```

Текст:

```
Здравствуйте.

Хочу предложить в Sisyphus четыре новых пакета. Всё уже собрано и проверено
в контейнере alt:sisyphus, спеки лежат в открытом репозитории. Ищу
мейнтейнера-поручителя либо подсказку, как правильно оформить заявку.

Спрос есть: в трекере ewlog висит открытый issue #23 с просьбой собрать
пакет именно для Sisyphus — https://github.com/ew8bak/ewlog/issues/23 ,
двое разных пользователей.

1) ewlog — журнал радиолюбителя на SQLite, Lazarus/LCL, GPL-2.0
   https://ewlog.app/ , https://github.com/ew8bak/ewlog
   В Sisyphus отсутствует. Аналог cqrlog уже есть, ewlog дополняет его:
   интерфейс в стиле UR5EQF_Log, ADIF, eQSL/LoTW, DX-кластер, WSJT-X/JTDX,
   управление трансивером через hamlib (rigctld).

   Важно: пакет в первую очередь для пользователей, которые просят сборки
   под Linux, поэтому аккуратная упаковка в дистрибутив имеет смысл.

2) lazarus-synapse — Synapse (laz_synapse), GPL-2.0
   https://github.com/geby/synapse

3) lazarus-uniqueinstance — TUniqueInstance, LGPL-2.0
   https://github.com/Alexey-T/UniqueInstance

4) lazmapviewer — карты для LCL, LGPL-2.0 с linking exception
   Источник — Lazarus CCR SVN, не GitHub:
   https://svn.code.sf.net/p/lazarus-ccr/svn/components/lazmapviewer
   Последний коммит каталога r9985 (март 2026, автор wp_xxyyzz).

Про пункты 2 и 3 стоит сказать отдельно: до Lazarus 4.0 synapse и
uniqueinstance лежали в components/ исходников Lazarus, в 4.8 их там больше
нет — они переехали в Online Package Manager. В Sisyphus lazarus 4.8, а этих
компонентов нет, из-за чего не собирается не только ewlog: под удар любые
Lazarus-приложения, использующие Synapse или TUniqueInstance. Возможно,
правильнее добавить их в lazarus-additional, а не заводить отдельные пакеты —
это на усмотрение мейнтейнера lazarus.

Что уже проверено (контейнер alt:sisyphus, fpc 3.2.3-alt4, lazarus 4.8-alt2):

  * все четыре RPM собираются rpmbuild -bb без --nodeps, BuildRequires
    резолвятся из Sisyphus;
  * ewlog-1.5.1-alt1.x86_64.rpm = 6.0M, установлен и запущен под Xvfb:
    программа создаёт ~/EWLog, except.err пуст;
  * бинарь требует glibc >= 2.34, зависимость от gtk2 (как весь Lazarus
    в Sisyphus);
  * сборка идёт с изолированным --pcp, то есть в hasher без домашнего
    каталога сборщика проблем не будет.

Спеки и .gear/rules:
  https://github.com/EzikMarconi/ewlog/tree/master/BUILD/Linux/alt

С кодом тоже есть что предложить: при установке из дистрибутива переводы
лежат в /usr/share/ewlog/locale, а программа искала их только в
~/EWLog/locale. Готов отдельный PR — ветка feat/locale-system-dir: функция
LocaleDir() берёт домашний каталог, если он есть, иначе системный.

Подскажите, пожалуйста, как двигаться дальше: заливать в sisyphus_incoming,
заводить задачу в Bugzilla или сразу искать поручителя для получения
доступа к git.alt? Готов доделать appstream metainfo и починить замечания
repocop/rpmlint, если это требуется для приёма.

С уважением,
Михаил Генин
```

## Заметки перед отправкой

- Отправлять в `devel@altlinux.org` (подписка: `devel-subscribe@altlinux.org`).
- Альтернатива — Bugzilla `bugzilla.altlinux.org`, продукт `Sisyphus`,
  с приложенным gear-репозиторием: там заявка не теряется в переписке.
- Ссылку на ветку заменить на gear-репозиторий, если получится залить.
