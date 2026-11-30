# Пакеты EWLog для ALT Linux (Sisyphus)

Каталог содержит заготовки gear-репозиториев для четырёх пакетов. Каждый
подкаталог — это отдельный репозиторий для `git.altlinux.org`; при заливке
он становится `<буква>/<имя>.git` (например `gears/e/ewlog.git`).

## Порядок сборки

Зависимости идут снизу вверх, собирать нужно в этом порядке:

| № | Пакет | Что это | Есть в Sisyphus? |
|---|-------|---------|------------------|
| 1 | `lazarus-synapse` | Synapse (`laz_synapse`) | нет |
| 2 | `lazarus-uniqueinstance` | `TUniqueInstance` | нет |
| 3 | `lazmapviewer` | карты для LCL | нет |
| 4 | `ewlog` | сама программа | нет |

`fpc`, `fpc-src`, `fpc-utils`, `lazarus-gtk`, `lazarus-additional` (Indy,
Virtual-TreeView) в Sisyphus уже есть — их пакетировать не нужно.

Почему появились пакеты 1–2: до Lazarus 4.0 `synapse` и `uniqueinstance`
лежали в `components/` исходников Lazarus, в 4.8 их там больше нет — они
переехали в Online Package Manager. ALT их не упаковал, а EWLog без них не
собирается.

## Проверка сборки в контейнере

```bash
docker run -it --name ewlog-alt alt:sisyphus bash
apt-get update
apt-get install -y rpm-build rpm-build-python3 fpc fpc-src fpc-utils \
    lazarus-gtk lazarus-additional libsqlite3-devel libgtk+2-devel git
```

Дальше для каждого пакета: положить спек и `*.tar.gz` в `~/rpmbuild/SOURCES`,
затем

```bash
rpmbuild -bb --nodeps --define '_topdir '$HOME'/rpmbuild' ~/rpmbuild/SPECS/<name>.spec
```

Два подводных камня ALT:

* `rpmbuild` **не запускается от root** — политика сайта запрещает. Нужен
  обычный пользователь (`useradd -m builder`, далее `docker exec -u builder`).
* каталог сборки по умолчанию — `~/RPM`, а не `~/rpmbuild`; проще явно
  передать `--define '_topdir $HOME/rpmbuild'`.

Снапшоты исходников (создаются один раз, кладутся в gear-репозиторий):

```bash
# lazmapviewer — SVN Lazarus CCR
svn export https://svn.code.sf.net/p/lazarus-ccr/svn/components/lazmapviewer@9985 lazmapviewer-svn9985
tar czf lazmapviewer-svn9985.tar.gz lazmapviewer-svn9985

# synapse — тег Release.40
git archive --prefix=lazarus-synapse-40/ Release.40 | tar czf lazarus-synapse-40.tar.gz

# uniqueinstance
git archive --prefix=lazarus-uniqueinstance-2017.01/ HEAD \
    | tar czf lazarus-uniqueinstance-2017.01.tar.gz

# ewlog — формируется автоматически из git по .gear/rules
```

## Что уже проверено

Сборка EWLog из исходников в `alt:sisyphus` проходит: бинарь 62 МБ
(14 МБ после `strip`), требует `glibc >= 2.34`, запускается под `xvfb-run`
без ошибок (`except.err` пуст). Сборка с изолированным `--pcp` (как в
hasher) тоже проходит — это то, что делает `%build` в `ewlog.spec`.

Собраны реальные RPM (сборка от непривилегированного пользователя,
`rpmbuild -bb`):

```
lazarus-synapse-40-alt1.x86_64.rpm
lazarus-uniqueinstance-2017.01-alt1.x86_64.rpm
lazmapviewer-0.1-alt1.svn9985.x86_64.rpm
ewlog-1.5.1-alt1.x86_64.rpm          6.0M
```

Пакет `ewlog` установлен и запущен под Xvfb: программа создала `~/EWLog`,
подхватила переводы из `/usr/share/ewlog/locale` (fallback-патч работает,
в домашний каталог ничего не копируется), `except.err` пуст, окно живёт до
таймаута.

## Что осталось сделать перед заливкой

0. **PR автору EWLog** — в трекере открыт issue #23 с просьбой собрать
   пакет под Sisyphus (https://github.com/ew8bak/ewlog/issues/23).
   Изменение кода лежит отдельной ветвью `feat/locale-system-dir` (коммит
   `1661a94`), текст PR — `pr-locale-system-dir.md`, комментарий к issue —
   `issue-23-comment.md`. После приёма PR патч из пакета убирается.
   текст комментария — `issue-23-comment.md`. Отдельно стоит предложить
   апстриму fallback-поиск переводов в системном каталоге: это нужно не
   только ALT, а любому дистрибутиву.
1. **Заявка на пакет** — без аккаунта на `git.alt` пакеты в Sisyphus не
   попадут. Рабочие каналы (проверено):
   * Bugzilla, продукт `New/proposed packages`, компонент
     `Обычный репозиторий` — формальный путь для новых пакетов,
     шаблон в `bugzilla-new-package.md`;
   * рассылка `sisyphus@lists.altlinux.org` — открытая, подписка через
     `lists.altlinux.org/mailman/listinfo/sisyphus`, текст в
     `mail-sisyphus.md`;
   * `devel@` **не подходит**: по правилам туда подписывают только членов
     ALT Team и кандидатов с адресом `@altlinux.org`.
2. Проверить, что `rpmbuild -bb` проходит без `--nodeps` после установки
   трёх вспомогательных RPM (проверено: проходит, все BuildRequires
   резолвятся из Sisyphus).
3. Добавить AppStream metainfo (`%_datadir/metainfo/*.appdata.xml`) —
   `repocop` в Sisyphus на это ругается, но не блокирует сборку.
4. Прогнать `rpmlint` / `repocop` локально, если доступен.
5. Решить, нужен ли `lazarus-qt5`-вариант сборки (`--ws=qt5`); сейчас
   пакет собирается под gtk2, как и остальной Lazarus в Sisyphus.
