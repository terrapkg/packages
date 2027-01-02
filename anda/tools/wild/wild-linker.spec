%global crate wild-linker

Name:           rust-wild-linker
Version:        0.11.0
Release:        2%{?dist}
Summary:        Very fast linker for Linux

SourceLicense:  MIT OR Apache-2.0
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR NCSA) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/wild-linker
Source:         %{terra_crates_source}
Source1:        https://github.com/davidlattimore/wild/archive/refs/tags/%version.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(libzstd)

%description
A very fast linker for Linux.

%prep -a
tar xf %{S:1}
cp wild-%version/LICENSE-* .

%files
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies
%doc README.md
%{_bindir}/wild

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 0.11.0-2
- Switch to terra_cargo BuildSystem
