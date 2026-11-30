# Письмо в рассылку sisyphus@ (открытая)

Правильный адрес для обсуждения пакетов — не `devel@`, а `sisyphus@`:
эта рассылка открыта, подписаться может любой.

## Шаг 1. Подписаться

```
https://lists.altlinux.org/mailman/listinfo/sisyphus
```

Заполнить e-mail и пароль, подтвердить письмо. Подписка нужна, чтобы
письмо прошло: рассылка отсекает неподписанных.

Как вариант — письмо на `sisyphus-request@lists.altlinux.org` с темой
`subscribe` и телом `subscribe <пароль> <пароль>`.

Замечание из правил community@: адреса на mail.ru/list.ru/bk.ru
фильтруются жёстко, письма от не-подписчиков Mailman часто режет.
Если почта на Gmail — письмо может уйти в спам из-за DMARC; лучше писать
с того же адреса, на который подписан, и не пересылать через форвардеры.

## Шаг 2. Отправить письмо

Адрес: **sisyphus@lists.altlinux.org**

Тема:

```
ewlog: пакет для Sisyphus + недостающие компоненты Lazarus
```

Текст (plain text, без HTML, без вложений — только ссылки):

```
Здравствуйте.

Предлагаю в Sisyphus журнал радиолюбителя ewlog (SQLite, Lazarus/LCL,
GPL-2.0, https://ewlog.app/). Спеки уже готовы и проверены сборкой в
alt:sisyphus, но нужен мейнтейнер-поручитель: аккаунта в ALT Team у меня
нет.

Вместе с ewlog нужны три компонента Lazarus, которых в Sisyphus нет:
lazmapviewer (Lazarus CCR SVN), lazarus-synapse и lazarus-uniqueinstance.
Последние два до Lazarus 4.0 были в components/ самого Lazarus, сейчас
переехали в OPM — то есть проблема шире, чем один пакет.

Что проверено (fpc 3.2.3-alt4, lazarus 4.8-alt2):
  - четыре RPM собираются rpmbuild -bb без --nodeps;
  - ewlog-1.5.1-alt1.x86_64.rpm = 6.0M, ставится и запускается под Xvfb,
    программа создаёт ~/EWLog, except.err пуст;
  - glibc >= 2.34, gtk2;
  - сборка идёт с изолированным --pcp, в hasher проблем не будет.

Спеки и .gear/rules:
https://github.com/EzikMarconi/ewlog/tree/master/BUILD/Linux/alt

Спрос есть: https://github.com/ew8bak/ewlog/issues/23 — просят собрать
пакет именно для Sisyphus, двое пользователей.

Подскажите, пожалуйста, как двигаться: заявка в Bugzilla
(New/proposed packages) — это достаточный путь, или лучше сразу искать
поручителя? Готов доделать appstream metainfo и починить замечания
repocop/rpmlint.

С уважением,
Михаил Генин
```

## Куда ещё можно постучаться

- **Bugzilla** — `New/proposed packages` / `Обычный репозиторий`, см.
  `bugzilla-new-package.md`. Формальный путь, работающий без подписки.
- **forum.altlinux.org** — раздел про разработку и пакеты; там же можно
  найти мейнтейнера, который согласится посмотреть.
- **community@lists.altlinux.org** — общая рассылка, правилами прямо
  отослана к `sisyphus@` по вопросам пакетов.
- **Team Accounts** в Bugzilla — если захочешь аккаунт мейнтейнера;
  процедура описана на https://www.altlinux.org/Team/Join
