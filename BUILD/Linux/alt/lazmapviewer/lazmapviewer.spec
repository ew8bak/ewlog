%define _unpackaged_files_terminate_build 1

Name: lazmapviewer
Version: 0.1
Release: alt1.svn9985
Summary: Map viewer component for Lazarus (TMapViewer / LazMapViewer)

License: LGPL-2.0
Group: Development/Other
Url: https://wiki.freepascal.org/LazMapViewer
VCS: https://svn.code.sf.net/p/lazarus-ccr/svn/components/lazmapviewer

# Snapshot of the Lazarus CCR SVN (r9985), stored in this gear repository:
#   svn export https://svn.code.sf.net/p/lazarus-ccr/svn/components/lazmapviewer@9985
#   tar czf lazmapviewer-svn9985.tar.gz lazmapviewer-svn9985
Source: %name-svn9985.tar.gz

BuildRequires: lazarus-gtk
BuildRequires: fpc >= 3.2.2
BuildRequires: fpc-src
BuildRequires: fpc-utils

%description
LazMapViewer is a Lazarus component library for displaying maps (OpenStreetMap,
OpenTopoMap and other tile providers), markers, tracks and great-circle paths
inside an LCL application. It provides the lazmapviewerpkg package requiring
only the LCL; optional drawing engines based on BGRABitmap and RGBGraphics are
shipped as separate packages.

The upstream of the component is the Lazarus Code Central Repository (CCR),
not GitHub.

%description -l ru_RU.UTF8
LazMapViewer — библиотека компонентов Lazarus для показа карт (OpenStreetMap,
OpenTopoMap и другие источники тайлов), маркеров, треков и ортодромий в
приложениях на LCL. Основной пакет lazmapviewerpkg требует только LCL;
движки отрисовки на базе BGRABitmap и RGBGraphics поставляются отдельными
пакетами.

Разработка компонента ведётся в Lazarus Code Central Repository (CCR), а не
на GitHub.

%prep
%setup -q -n %name-svn9985
rm -rf examples unittests

%build
export LC_ALL=C.UTF-8
export PCP=%_builddir/lazbuild-pcp
mkdir -p "$PCP"
lazbuild --pcp="$PCP" --add-package-link lazmapviewerpkg.lpk
lazbuild --pcp="$PCP" lazmapviewerpkg.lpk
rm -rf lib

%install
install -d %buildroot%_libdir/lazarus/components/lazmapviewer
cp -a . %buildroot%_libdir/lazarus/components/lazmapviewer/

%files
%_libdir/lazarus/components/lazmapviewer

%changelog
* Mon Nov 30 2026 Mikhail Genin <kosmopoisk@gmail.com> 0.1-alt1.svn9985
- Initial build for Sisyphus, snapshot of CCR SVN r9985.
