%bcond clang 1

%if %{with clang}
%global toolchain clang
%endif

%global _cmake_generator 'Unix Makefiles'
%global __cmake_builddir redhat-linux-build/stage1

%undefine _missing_build_ids_terminate_build

Name:           lean
Summary:        Lean 4 programming language and theorem prover
Version:        4.36.0
Release:        1%{?dist}
License:        (Apache-2.0 WITH LLVM-exception) AND NCSA AND LGPL-2.1-or-later AND BSD-3-Clause AND HPND AND ISC AND CMU-Mach AND Inner-Net-2.0 AND SunPro AND LGPL-3.0-or-later AND MIT AND Apache-2.0
Source0:        https://github.com/leanprover/lean4/archive/v%{version}/%{name}-%{version}.tar.gz
Packager:       Owen Zimmerman <owen@fyralabs.com>

BuildSystem:    cmake
BuildOption:    -DUSE_GMP=OFF
BuildRequires:  cmake
BuildRequires:  cmake-rpm-macros
BuildRequires:  cmake(libuv)
BuildRequires:  pkgconfig(openssl) >= 3
%if %{with clang}
BuildRequires: clang
%else
BuildRequires: gcc
BuildRequires: gcc-c++
%endif

Provides:       lean4

%description
%{summary}.

%package devel
%pkg_devel_files

%build -a
%{__cmake} --build %{__cmake_builddir} --target stage2 %{?_smp_mflags}

%install
DESTDIR=%{buildroot} %{__cmake} --install %{__cmake_builddir}/stage2 --prefix %{_prefix}
rm -rf %{buildroot}/usr/LICENSE
rm -rf %{buildroot}/usr/LICENSES

%files
%doc README.md RELEASES.md
%license LICENSE LICENSES
%{_bindir}/lean
%{_bindir}/cadical
%{_bindir}/lake
%{_bindir}/leanc
%{_bindir}/leanchecker
%{_bindir}/leanexport
%{_bindir}/leanir
%{_bindir}/leanmake
%{_bindir}/leantar
%{_usrsrc}/lean/
%{_prefix}/lib/lean/
%{_datadir}/lean/

%changelog
* Tue Dec 08 2026 Owen Zimmerman <owen@fyralabs.com> - 4.36.0-1
- Initial commit
