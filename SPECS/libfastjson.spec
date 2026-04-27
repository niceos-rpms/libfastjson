Name:           libfastjson
Version:        1.2304.0
Release:        1%{?dist}
Summary:        Library for working with JSON
Summary(ru):    Библиотека для работы с JSON
License:        MIT
URL:            https://github.com/rsyslog/libfastjson

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        %{name}-%{version}.tar.gz

BuildRequires:  libtool

%description
libfastjson is a fast and lightweight JSON parsing library intended for high-performance
processing of JSON data. It provides a small API suitable for applications that need
efficient JSON handling.

%description -l ru
libfastjson — быстрая и лёгкая библиотека для парсинга JSON, ориентированная на
высокопроизводительную обработку JSON-данных. Подходит для приложений, которым
нужна эффективная работа с форматом JSON.

%package        devel
Summary:        Development files for the libfastjson library
Summary(ru):    Файлы разработки для библиотеки libfastjson
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel subpackage contains header files and development symlinks required
to build applications that use %{name}.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и ссылки для разработки, необходимые
для сборки приложений, использующих %{name}.

%prep
%setup -q

%build
sh autogen.sh
%configure --enable-shared --disable-static
%make_build

%install
make DESTDIR=%{buildroot} install
find %{buildroot} -name '*.la' -delete -print

%check
make check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root,-)
%{_libdir}/libfastjson.so.*

%files devel
%defattr(-,root,root,-)
%{_includedir}/libfastjson
%{_libdir}/libfastjson.so
%{_libdir}/pkgconfig/libfastjson.pc

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2304.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
