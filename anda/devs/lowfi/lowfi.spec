%global crate lowfi

Name:           lowfi
Version:        2.0.7
Release:        3%{?dist}
Summary:        Extremely simple lofi player

SourceLicense:  MIT
License:        (Apache-2.0 OR MIT) AND BSD-3-Clause AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND ISC AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/lowfi
Source:         %{terra_crates_source}

Packager:       sadlerm <lerm@chromebooks.lol>, Owen Zimmerman <owen@fyralabs.com>

BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cmake
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(openssl)

%description
%{summary}.

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/lowfi

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2.0.7-2
- Switch to terra_cargo BuildSystem
