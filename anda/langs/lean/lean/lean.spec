# Upstream prefers compilation with clang
%bcond clang 1

%if %{with clang}
%global toolchain clang
%endif

# Prefer offline build
%bcond offline 1
%global mimalloc_ver 3.4.5

# Upstream only supports UNIX Makefiles
%global _cmake_generator 'Unix Makefiles'

%bcond ctest 1

%if %{without offline}
%undefine _missing_build_ids_terminate_build
%endif

Name:           lean
Summary:        Lean 4 programming language and theorem prover
Version:        4.36.0
Release:        1%{?dist}
License:        (Apache-2.0 WITH LLVM-exception) AND NCSA AND LGPL-2.1-or-later AND BSD-3-Clause AND HPND AND ISC AND CMU-Mach AND Inner-Net-2.0 AND SunPro AND LGPL-3.0-or-later AND MIT AND Apache-2.0
Source0:        https://github.com/leanprover/lean4/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://github.com/microsoft/mimalloc/archive/v%{mimalloc_ver}/mimalloc-%{mimalloc_ver}.tar.gz
Packager:       Owen Zimmerman <owen@fyralabs.com>

BuildSystem:    cmake
BuildOption:    -DUSE_GMP=OFF
%if %{with offline}
BuildOption:    -DLEANTAR=%{_bindir}/leantar
BuildOption:    -DINSTALL_LEANTAR=OFF
BuildOption:    -DCADICAL=%{_bindir}/cadical
BuildOption:    -DINSTALL_CADICAL=OFF
BuildOption:    -DCADICAL_LIB=%{_libdir}/libcadical.a
BuildOption:    -DCADICAL_INCLUDE_DIR=%{_includedir}
BuildOption:    -DFETCHCONTENT_FULLY_DISCONNECTED=ON
%endif
BuildOption(check): --test-dir %{__cmake_builddir}/stage1
BuildOption(check): --output-on-failure %{?_smp_mflags}
BuildOption(check): --exclude-regex "^(lint\.py|elab/file_not_found\.lean|elab/openssl\.lean)$"
BuildRequires:  cmake
BuildRequires:  cmake-rpm-macros
BuildRequires:  cmake(libuv)
BuildRequires:  pkgconfig(openssl) >= 3
%if %{with ctest}
BuildRequires:  git-core
BuildRequires:  perl-interpreter
BuildRequires:  python3
%endif
%if %{with offline}
BuildRequires:  leangz
BuildRequires:  cadical2-devel
BuildRequires:  cadical2-static
%endif
%if %{with clang}
BuildRequires: clang
%else
BuildRequires: gcc
BuildRequires: gcc-c++
%endif

Provides:      lean4
Provides:      bundled(mimalloc) = %{mimalloc_ver}

%if %{with offline}
Requires:      leangz
Requires:      (cadical or cadical2)
%endif

%package devel
%pkg_devel_files

%description
%{summary}.

%if %{with offline}
%prep -a
mkdir -p %{__cmake_builddir}/mimalloc/src
tar -xf %{SOURCE1} -C %{__cmake_builddir}/mimalloc/src
mv %{__cmake_builddir}/mimalloc/src/mimalloc-%{mimalloc_ver} \
   %{__cmake_builddir}/mimalloc/src/mimalloc
%endif

%install -a
DESTDIR=%{buildroot} %{__cmake} --install %{__cmake_builddir}/stage1 --prefix %{_prefix}

# Wrong directory. Properly installed with %%license.
rm -rf %{buildroot}/usr/LICENSE
rm -rf %{buildroot}/usr/LICENSES

%check -p
%if %{with offline}
%{__ln_s} %{_bindir}/leantar %{__cmake_builddir}/stage1/bin/leantar
%endif

%files
%doc README.md RELEASES.md
%license LICENSE LICENSES
%if %{without offline}
%{_bindir}/cadical
%{_bindir}/leantar
%endif
%{_bindir}/lean
%{_bindir}/leanc
%{_bindir}/leanchecker
%{_bindir}/leanexport
%{_bindir}/leanir
%{_bindir}/leanmake
%{_bindir}/lake
%{_usrsrc}/lean/
%{_prefix}/lib/lean/
%{_datadir}/lean/
%{_includedir}/lean/

%changelog
* Tue Dec 08 2026 Owen Zimmerman <owen@fyralabs.com> - 4.36.0-1
- Initial commit
