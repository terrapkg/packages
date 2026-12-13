Name:           foundation
Version:        1.4.14
Release:        1%{?dist}
Summary:        Compiled programming language where services, routes, and contracts are declared and checked in source

License:        Apache-2.0 OR MIT
URL:            http://lang.foundation/
Source:         https://github.com/mirkobrombin/foundation-lang/archive/refs/tags/v%{version}.tar.gz

BuildSystem:    cmake
BuildOption:    -DLLVM_DIR=%{_libdir}/llvm21/lib64/cmake/llvm
BuildOption:    -DFOUNDATION_SELFHOST_CLANG=%{_libdir}/llvm21/bin/clang
BuildOption:    -DFOUNDATION_WASM_CLANG=%{_libdir}/llvm21/bin/clang
BuildOption:    -DCMAKE_INSTALL_PREFIX=%{_libdir}/%{name}
BuildRequires:  cmake
BuildRequires:  cmake-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  llvm21-devel
BuildRequires:  clang21

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Compiled programming language where services, routes, and contracts
are declared and checked in source instead of split
across framework metadata and generated wiring.

%install -a
mkdir -p %{buildroot}%{_bindir}
for bin in fnsh foundation-ls foundation-mcp foundationc foundationc-selfhost; do
    %{__ln_s}r %{buildroot}%{_libdir}/%{name}/bin/$bin %{buildroot}%{_bindir}/$bin
done

%files
%doc README.md
%license LICENSE-APACHE LICENSE-MIT
%{_bindir}/fnsh
%{_bindir}/foundation-ls
%{_bindir}/foundation-mcp
%{_bindir}/foundationc
%{_bindir}/foundationc-selfhost
%{_libdir}/foundation/

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com> - 1.4.6-1
- Initial commit
