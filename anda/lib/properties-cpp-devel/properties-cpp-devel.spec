%global forgeurl https://gitlab.com/ubports/development/core/lib-cpp/properties-cpp
%global tag 0.0.4
%forgemeta
%define debug_package %{nil}

Name:           properties-cpp-devel
Version:        0.0.4
Release:        1%{?dist}
Summary:        A very simple convenience library for handling properties and signals in C++11

License:        LGPL-3.0
URL:            https://gitlab.com/ubports/development/core/lib-cpp/properties-cpp
Source0:        %{url}/-/archive/%version/properties-cpp-%version.tar.gz

BuildRequires: cmake
BuildRequires: pkgconfig
BuildRequires: g++
BuildRequires: gcc
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: doxygen
BuildRequires: cmake-extras
BuildRequires: fdupes

%description
A very simple convenience library for handling properties and signals in C++11.

%package doc
Summary: Documentation files for properties-cpp
BuildArch: noarch

%description doc
This package contains documentation files for properties-cpp-devel.

%prep
%autosetup -n properties-cpp-%version

%build
%cmake

%cmake_build

%install
%cmake_install
%fdupes %buildroot%_docdir/%name/html/

%files
%doc README.md
%license COPYING
%{_libdir}/pkgconfig/properties-cpp.pc
%{_includedir}/core/*.h

%files doc
%dir %{_docdir}/properties-cpp
%dir %{_docdir}/properties-cpp/html
%{_docdir}/properties-cpp/html/*.html
%{_docdir}/properties-cpp/html/*.map
%{_docdir}/properties-cpp/html/*.css
%{_docdir}/properties-cpp/html/*.cmapx
%{_docdir}/properties-cpp/html/*.png
%{_docdir}/properties-cpp/html/*.js
%{_docdir}/properties-cpp/html/*.md5
%{_docdir}/properties-cpp/html/*.svg

%changelog
%autochangelog
