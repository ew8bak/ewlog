%define _unpackaged_files_terminate_build 1

Name: lazarus-synapse
Version: 40
Release: alt1
Summary: Synapse TCP/IP library for Delphi and Free Pascal (Lazarus package)

License: GPL-2.0
Group: Development/Other
Url: https://www.ararat.cz/synapse/
VCS: https://github.com/geby/synapse

# Snapshot of the Release.40 tag, stored in this gear repository:
#   git archive --prefix=lazarus-synapse-40/ Release.40 | tar czf lazarus-synapse-40.tar.gz
Source: %name-%version.tar.gz

BuildRequires: lazarus-gtk
BuildRequires: fpc >= 3.2.2
BuildRequires: fpc-src
BuildRequires: fpc-utils

%description
Synapse is a synchronous TCP/IP library for Delphi, C++ Builder, Kylix and
Free Pascal. It provides blocking sockets with a large set of protocols:
HTTP/HTTPS, FTP, SMTP, POP3, NNTP, LDAP, SNMP, ping, etc.

This package installs the sources and the laz_synapse design-time package for
Lazarus. It is required by the syWebSocket package, which is a part of EWLog
and is not shipped by the Lazarus build in ALT.

%description -l ru_RU.UTF8
Synapse — синхронная библиотека TCP/IP для Delphi, C++ Builder, Kylix и
Free Pascal. Предоставляет блокирующие сокеты с большим набором протоколов:
HTTP/HTTPS, FTP, SMTP, POP3, NNTP, LDAP, SNMP, ping и другие.

Пакет устанавливает исходные тексты и design-time пакет laz_synapse для
Lazarus. Требуется пакетом syWebSocket, который входит в состав EWLog и не
поставляется сборкой Lazarus в ALT.

%prep
%setup -q -n %name-%version

%build
export LC_ALL=C.UTF-8
export PCP=%_builddir/lazbuild-pcp
mkdir -p "$PCP"
lazbuild --pcp="$PCP" --add-package-link laz_synapse.lpk
lazbuild --pcp="$PCP" laz_synapse.lpk
rm -rf lib

%install
install -d %buildroot%_libdir/lazarus/components/synapse
install -pm0644 *.pas *.inc *.lpk %buildroot%_libdir/lazarus/components/synapse/

%files
%doc README.md
%_libdir/lazarus/components/synapse

%changelog
* Mon Nov 30 2026 Mikhail Genin <kosmopoisk@gmail.com> 40-alt1
- Initial build for Sisyphus.
