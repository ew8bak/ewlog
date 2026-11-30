%define _unpackaged_files_terminate_build 1

Name: lazarus-uniqueinstance
Version: 2017.01
Release: alt1
Summary: Lazarus package to ensure that only one instance of an application runs

License: LGPL-2.0
Group: Development/Other
Url: https://github.com/Alexey-T/UniqueInstance
VCS: https://github.com/Alexey-T/UniqueInstance

# Snapshot of the repository, stored in this gear repository:
#   git archive --prefix=lazarus-uniqueinstance-2017.01/ HEAD \
#       | tar czf lazarus-uniqueinstance-2017.01.tar.gz
Source: %name-%version.tar.gz

BuildRequires: lazarus-gtk
BuildRequires: fpc >= 3.2.2
BuildRequires: fpc-src
BuildRequires: fpc-utils

%description
TUniqueInstance is a non-visual LCL component which ensures that only one
instance of an application is running at a time. The second instance can be
activated, or it can just refuse to start.

This component was a part of the Lazarus sources until version 4.0 and is now
distributed separately through the Online Package Manager. EWLog uses it to
forbid a second copy of the journal.

%description -l ru_RU.UTF8
TUniqueInstance — невизуальный компонент LCL, который обеспечивает запуск
только одного экземпляра приложения. Второй экземпляр может быть
активирован либо просто отказаться от запуска.

До версии 4.0 компонент входил в состав исходников Lazarus, сейчас
распространяется отдельно через Online Package Manager. EWLog использует его,
чтобы запретить запуск второй копии журнала.

%prep
%setup -q -n %name-%version

%build
export LC_ALL=C.UTF-8
export PCP=%_builddir/lazbuild-pcp
mkdir -p "$PCP"
lazbuild --pcp="$PCP" --add-package-link uniqueinstance/uniqueinstance_package.lpk
lazbuild --pcp="$PCP" uniqueinstance/uniqueinstance_package.lpk
rm -rf uniqueinstance/lib

%install
install -d %buildroot%_libdir/lazarus/components/uniqueinstance
install -pm0644 uniqueinstance/*.pas uniqueinstance/*.lpk \
    uniqueinstance/*.ico uniqueinstance/*.png uniqueinstance/*.lrs \
    %buildroot%_libdir/lazarus/components/uniqueinstance/

%files
%doc readme.txt
%_libdir/lazarus/components/uniqueinstance

%changelog
* Mon Nov 30 2026 Mikhail Genin <kosmopoisk@gmail.com> 2017.01-alt1
- Initial build for Sisyphus.
