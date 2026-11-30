%define _unpackaged_files_terminate_build 1

Name: ewlog
Version: 1.5.1
Release: alt1
Summary: Amateur radio logging program with SQLite database

License: GPL-2.0
Group: Communications
Url: https://ewlog.app/
VCS: https://github.com/ew8bak/ewlog

Source: %name-%version.tar

# Look for translations in <prefix>/share/ewlog/locale, not only in $HOME/EWLog
Patch0: %name-%version-system-locale-dir.patch

ExclusiveArch: x86_64

BuildRequires(pre): rpm-build-python3
BuildRequires: fpc >= 3.2.2
BuildRequires: fpc-src
BuildRequires: fpc-utils
BuildRequires: lazarus-gtk
BuildRequires: lazarus-additional
BuildRequires: lazmapviewer
BuildRequires: lazarus-synapse
BuildRequires: lazarus-uniqueinstance
BuildRequires: libsqlite3-devel
BuildRequires: libgtk+2-devel
BuildRequires: desktop-file-utils

# cthreads needs libpthread.so.0, which lives in glibc-pthread and is not
# guaranteed in a minimal install; without it the program dies in cthreads
Requires: glibc-pthread
# libsqlite3.so.0 comes from the automatic library dependency
Requires: hamlib

%description
EWLog is a cross-platform logging program for the radio amateur with an
SQLite database. Interface is made in the likeness of UR5EQF_Log.

Main features:
  - logging and additional logs;
  - import/export ADIF;
  - export to eQSLcc, HRDLog, Clublog, QRZ.COM, HAMQTH, Cloudlog;
  - import from LoTW and eQSLcc;
  - DX cluster, WSJT-X / JTDX / Fldigi integration;
  - transceiver control via hamlib (rigctld);
  - callbook data from QRZ.COM, QRZ.RU, HAMQTH.

%description -l ru_RU.UTF8
EWLog — кроссплатформенная программа для ведения радиолюбительского
журнала на базе базы данных SQLite. Интерфейс выполнен по образцу UR5EQF_Log.

Основные возможности: ведение журнала и дополнительных журналов, импорт и
экспорт ADIF, экспорт в eQSLcc/HRDLog/Clublog/QRZ.COM/HAMQTH/Cloudlog,
импорт из LoTW и eQSLcc, DX-кластер, работа с WSJT-X/JTDX/Fldigi, управление
трансивером через hamlib, заполнение данных из QRZ.COM/QRZ.RU/HAMQTH.

%prep
%setup -q
%patch0 -p1
%build
export LC_ALL=C.UTF-8
# lazbuild must not touch the build user's home directory
export PCP=%_builddir/lazbuild-pcp
mkdir -p "$PCP"

# syWebSocket comes with the project sources
lazbuild --pcp="$PCP" --add-package-link sywebsocket/sywebsocket.lpk

# Register the Lazarus packages this project requires. ALT ships them as
# files under %_libdir/lazarus/components but does not pre-register them
# in lazbuild's configuration, so register by name.
for pkg in indylaz virtualtreeview_package lazreport printer4lazarus \
           sqldblaz sdflaz dbflaz memdslaz datetimectrls \
           lazmapviewerpkg laz_synapse uniqueinstance_package; do
    lpk=$(find %_libdir/lazarus/components -name "$pkg.lpk" \
              -not -path '*LazTemplates*' | head -1)
    if [ -n "$lpk" ]; then
        lazbuild --pcp="$PCP" --add-package-link "$lpk"
    else
        echo "warning: package $pkg not found" >&2
    fi
done

lazbuild --pcp="$PCP" -B source/EWLog.lpi

%install
install -Dpm0755 source/EW8BAK_Log %buildroot%_bindir/ewlog

install -d %buildroot%_datadir/ewlog/locale
install -pm0644 DataBases/callbook.db DataBases/serviceLOG.db \
    %buildroot%_datadir/ewlog/
install -pm0644 locale/ewlog.ru.po locale/ewlog.en.po \
    %buildroot%_datadir/ewlog/locale/

install -Dpm0644 BUILD/Linux/deb/usr/share/applications/ewlog.desktop \
    %buildroot%_desktopdir/ewlog.desktop

for size in 16 32 48 128 256; do
    install -Dpm0644 ico/ew${size}.png \
        %buildroot%_iconsdir/hicolor/${size}x${size}/apps/ewlog.png
done

%files
%doc README.md changelog.txt LICENSE
%_bindir/ewlog
%_datadir/ewlog
%_desktopdir/ewlog.desktop
%_iconsdir/hicolor/*/apps/ewlog.png

%changelog
* Mon Nov 30 2026 Mikhail Genin <kosmopoisk@gmail.com> 1.5.1-alt1
- Initial build for Sisyphus.
