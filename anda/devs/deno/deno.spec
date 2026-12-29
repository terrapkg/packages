%undefine __brp_mangle_shebangs
%bcond check 1
%global appid land.deno.deno
%global appstream_component runtime
%global crate deno

%global debug_level 1
%undefine _debugsource_packages

Name:           deno
Version:        2.9.10
Release:        2%{?dist}
Summary:        Deno executable

SourceLicense:  MIT
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-DFS-2016) AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 AND ISC) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR BSL-1.0 OR MIT) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND BSD-3-Clause AND (BSD-3-Clause OR MIT) AND BSL-1.0 AND CC0-1.0 AND ISC AND (ISC AND (Apache-2.0 OR ISC)) AND (ISC AND (Apache-2.0 OR ISC) AND OpenSSL) AND MIT AND (MIT AND BSD-3-Clause) AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND MPL-2.0+ AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/deno
Source:         %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/denoland/deno/refs/tags/v%version/LICENSE.md
Source2:        gcc-wrapper.sh
Source3:        land.deno.deno.metainfo.xml

BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  protobuf-compiler
BuildRequires:  llvm19-devel
BuildRequires:  python3
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  cargo4rpm
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(wayland-client)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Provides the deno executable.

%pkg_completion -Bfzn %crate

%prep -a
cp %{S:1} .
cp %{S:2} gcc

%global __cc %_builddir/%buildsubdir/gcc

%install -a
mkdir -p %buildroot{%bash_completions_dir,%elvish_completions_dir,%fish_completions_dir,%zsh_completions_dir}
target/rpm/deno completions bash > %buildroot%bash_completions_dir/deno
target/rpm/deno completions fish > %buildroot%fish_completions_dir/deno.fish
target/rpm/deno completions zsh > %buildroot%zsh_completions_dir/_deno
pushd %{buildroot}%{_bindir}
./deno x --install-alias denox
popd
%terra_appstream -o %{SOURCE3}

%files
%license LICENSE.md LICENSE.dependencies
%doc README.md
%{_metainfodir}/%{appid}.metainfo.xml
%{_bindir}/deno
%{_bindir}/denox

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2.9.10-2
- Switch to terra_cargo BuildSystem
