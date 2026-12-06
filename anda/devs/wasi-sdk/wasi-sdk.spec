%global submodule_src_llvm_project 895aa2c896ada719451be2e3673c83da8ddf1141
%global submodule_src_wasi_libc    2e6fb9d8ee0cdf9e431fbcabe8af3115de000a13

%global sysrootdir      %{_datadir}/wasi-sysroot

%global debug_package   %{nil}
%undefine _package_note_flags
%global _package_note_status 0
%global build_cflags   %{nil}
%global build_cxxflags %{nil}
%global build_ldflags  %{nil}
%global _cmake_generator 'Unix Makefiles'

Name:           wasi-sdk
Version:        34
Release:        1%{?dist}
Summary:        WASI sysroot and compiler-rt builtins for the system Clang
SourceLicense:  Apache-2.0 WITH LLVM-exception AND (Apache-2.0 WITH LLVM-exception OR NCSA) AND (Apache-2.0 WITH LLVM-exception OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MIT AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0
License:        (Apache-2.0 WITH LLVM-exception OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MIT AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0
URL:            https://github.com/WebAssembly/wasi-sdk
Source0:        %{url}/archive/refs/tags/wasi-sdk-%{version}.tar.gz
Source1:        https://github.com/llvm/llvm-project/archive/%{submodule_src_llvm_project}.tar.gz
Source2:        https://github.com/WebAssembly/wasi-libc/archive/%{submodule_src_wasi_libc}.tar.gz

BuildArch:      noarch

BuildRequires:  clang
BuildRequires:  clang-resource-filesystem
BuildRequires:  cmake >= 3.26
BuildRequires:  git-core
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  make
BuildRequires:  python3

Requires:       clang
Requires:       lld
Requires:       clang-resource-filesystem(major) = %{clang_major_version}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
wasi-sdk provides a WASI sysroot (wasi-libc, libc++ and libc++abi) and the
wasm32 compiler-rt builtins, built for the system Clang. The builtins are
installed into Clang's resource directory so the system toolchain can target
WebAssembly out of the box, and the sysroot is installed to %{sysrootdir}.

%prep
%autosetup -n wasi-sdk-wasi-sdk-%{version}
%submodule_setup src/llvm-project
%submodule_setup src/wasi-libc
git -C src/llvm-project apply "$PWD"/src/llvm-*.patch

cat > version.py <<'PY'
import sys
if sys.argv[1:2] == ["dump"]:
    print("%{version}.0")
    print("wasi-libc: %{submodule_src_wasi_libc}")
    print("llvm: %{submodule_src_llvm_project}")
else:
    print("%{version}.0")
PY

%conf
%cmake -G "Unix Makefiles" -B build -S . \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -DCMAKE_AR=%{_bindir}/llvm-ar \
    -DCMAKE_NM=%{_bindir}/llvm-nm \
    -DCMAKE_RANLIB=%{_bindir}/llvm-ranlib \
    -DCMAKE_C_COMPILER_WORKS=ON \
    -DCMAKE_CXX_COMPILER_WORKS=ON \
    -DWASI_SDK_TARGETS="wasm32-wasi;wasm32-wasip1;wasm32-wasip1-threads" \
    -DWASI_SDK_LTO=OFF \
    -DWASI_SDK_INSTALL_TO_CLANG_RESOURCE_DIR=ON

%build
%make_build -C build

%install
DESTDIR=%{buildroot} cmake --install build

test -f %{buildroot}%{clang_resource_dir}/lib/wasm32-unknown-wasip1/libclang_rt.builtins.a
test -f %{buildroot}%{clang_resource_dir}/lib/wasm32-unknown-wasi/libclang_rt.builtins.a
test -f %{buildroot}%{sysrootdir}/lib/wasm32-wasi/libc.a

%check
cp -a %{clang_resource_dir} resource-dir
cp -a %{buildroot}%{clang_resource_dir}/lib/. resource-dir/lib/
cat > hello.cpp <<'EOF2'
#include <cstdio>
#include <string>
int main() { std::string s = "hello"; std::puts(s.c_str()); }
EOF2
for target in wasm32-wasi wasm32-wasip1; do
    clang++ --target=$target --sysroot=%{buildroot}%{sysrootdir} \
        -resource-dir=$PWD/resource-dir \
        -fno-exceptions -o hello-$target.wasm hello.cpp
done

%files
%license src/wasi-libc/LICENSE* src/llvm-project/libcxx/LICENSE.TXT
%doc README.md
%{sysrootdir}/
%{clang_resource_dir}/lib/wasm32-unknown-wasi*/

%changelog
* Sun Nov 29 2026 Cypress Reed <cypress@fyralabs.com> - 34-1
- Initial package
