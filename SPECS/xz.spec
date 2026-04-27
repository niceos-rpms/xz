%bcond_with 32bit

Name:           xz
Version:        5.8.2
Release:        1%{?dist}

Summary:        Data compression utilities for XZ and LZMA formats
Summary(ru):    Сжатие данных и утилиты для работы с форматами xz и lzma

License:        Public Domain AND 0BSD AND LGPL-2.1-or-later AND GPL-2.0-or-later AND GPL-3.0-or-later
URL:            https://tukaani.org/xz

Source0:        https://tukaani.org/xz/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       %{name}-libs = %{version}-%{release}

%description
XZ Utils is a set of tools for compressing and decompressing data in the .xz and
legacy .lzma formats. It includes xz, unxz, xzcat, lzma, unlzma, and lzcat, and
supports multithreaded compression and decompression for improved performance on
large files.

%description -l ru
XZ Utils — набор утилит для сжатия и распаковки данных в формате .xz и устаревшем
формате .lzma. Включает программы xz, unxz, xzcat, lzma, unlzma и lzcat, а также
поддерживает многопоточное сжатие и распаковку, что ускоряет работу с большими
объёмами данных.

%package devel
Summary:        Development files for %{name} (liblzma)
Summary(ru):    Файлы разработки для %{name} (liblzma)
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This package contains header files and pkg-config metadata needed to develop
applications that use liblzma.

%description -l ru -n %{name}-devel
Этот подпакет содержит заголовочные файлы и данные pkg-config, необходимые для
разработки приложений, использующих liblzma.

%package libs
Summary:        Shared libraries for %{name} (liblzma)
Summary(ru):    Разделяемые библиотеки для %{name} (liblzma)

%description -n %{name}-libs
This package contains the shared liblzma library required by applications that
use XZ / LZMA compression.

%description -l ru -n %{name}-libs
Этот подпакет содержит разделяемую библиотеку liblzma, необходимую приложениям,
использующим сжатие XZ / LZMA.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir build64
pushd build64
%configure64 \
    --docdir=%{_docdir}/%{name}-%{version} \
    --disable-static \
    --disable-silent-rules
%make_build
popd

%if %{with 32bit}
mkdir build32
pushd build32
CC="gcc -m32" ../configure \
    --host=i686-pc-linux-gnu \
    --prefix=/usr \
    --libdir=/usr/lib32 \
    --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%if 0%{?with_check}
# RU: Блок тестов управляется внешним флагом сборки (with_check); семантика сохранена.
# EN: The test block is controlled by an external build flag (with_check); semantics preserved.
%check
make %{?_smp_mflags} check
%endif

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/lzcat
%{_bindir}/lzcmp
%{_bindir}/lzdiff
%{_bindir}/lzegrep
%{_bindir}/lzfgrep
%{_bindir}/lzgrep
%{_bindir}/lzless
%{_bindir}/lzma
%{_bindir}/lzmadec
%{_bindir}/lzmainfo
%{_bindir}/lzmore
%{_bindir}/unlzma
%{_bindir}/unxz
%{_bindir}/xz
%{_bindir}/xzcat
%{_bindir}/xzcmp
%{_bindir}/xzdec
%{_bindir}/xzdiff
%{_bindir}/xzegrep
%{_bindir}/xzfgrep
%{_bindir}/xzgrep
%{_bindir}/xzless
%{_bindir}/xzmore
%{_mandir}/man1/*
%exclude %{_mandir}/*/man1/*
%{_datadir}/locale/*/LC_MESSAGES/*

%files devel
%defattr(-,root,root)
%{_includedir}/lzma.h
%{_includedir}/lzma/*.h
%{_libdir}/liblzma.so
%{_libdir}/pkgconfig/liblzma.pc
%{_docdir}/%{name}-%{version}/*

%files libs
%defattr(-,root,root)
%{_libdir}/liblzma.so.*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 5.8.2-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
