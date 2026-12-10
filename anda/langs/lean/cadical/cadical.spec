Name:       cadical
Version:    rel.3.1.0
Release:    1%{?dist}
Summary:    CaDiCaL SAT Solver

License:	MIT
URL:		https://github.com/arminbiere/cadical
Source0:	%{url}/archive/refs/tags/rel-%{version}.tar.gz

BuildRequires:	make
BuildRequires:	gcc
BuildRequires:	gcc-c++

Provides:	CaDiCaL

Packager:	Owen Zimmerman <owen@fyralabs.com>

%description
The goal of the development of CaDiCaL was to obtain a CDCL solver,
which is easy to understand and change, while at the same time not being
much slower than other state-of-the-art CDCL solvers.

%prep
%autosetup -C

%package devel
%pkg_devel_files

%package static
%pkg_static_files

%conf
export CC="%{__cc}"
export CXX="%{__cxx}"
export CFLAGS="%{build_cflags} -fPIC -fvisibility=hidden"
export CXXFLAGS="%{build_cxxflags} -fPIC -fvisibility=hidden %{build_ldflags}"
./configure

%build
%make_build

%install
install -Dm755 build/cadical 		%{buildroot}%{_bindir}/cadical
install -Dm644 build/libcadical.a 	%{buildroot}%{_libdir}/libcadical.a
install -Dm644 src/cadical.hpp 		%{buildroot}%{_includedir}/cadical.hpp
install -Dm644 src/ccadical.h 		%{buildroot}%{_includedir}/ccadical.h

%files
%license LICENSE
%doc README.md
%{_bindir}/cadical

%changelog
* Wed Dec 09 2026 Owen Zimmerman <owen@fyralabs.com> - 3.1.0-1
- Initial commit
