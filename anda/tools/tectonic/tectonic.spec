%bcond_with check

%global crate tectonic

%global _pkg_extra_ldflags -fPIE

Name:           tectonic
Version:        0.17.0
Release:        2%{?dist}
Summary:        Modernized, complete, embeddable TeX/LaTeX engine
SourceLicense:  MIT
License:        Apache-2.0 AND BSD-3-Clause AND CC0-1.0 AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR ISC) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (Unlicense OR MIT)
URL:            https://crates.io/crates/tectonic
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cmake
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(fontconfig) g++ libicu-devel freetype-devel openssl-devel graphite2-devel cargo4rpm pkgconfig(libcurl)
Obsoletes:      rust-tectonic-devel < %{evr}
Obsoletes:      rust-tectonic+default-devel < %{evr}
Obsoletes:      rust-tectonic+external-harfbuzz-devel < %{evr}
Obsoletes:      rust-tectonic+geturl-curl-devel < %{evr}
Obsoletes:      rust-tectonic+geturl-reqwest-devel < %{evr}
Obsoletes:      rust-tectonic+native-tls-vendored-devel < %{evr}
Obsoletes:      rust-tectonic+profile-devel < %{evr}
Obsoletes:      rust-tectonic+serde-devel < %{evr}
Obsoletes:      rust-tectonic+serialization-devel < %{evr}
Obsoletes:      rust-tectonic+tectonic_docmodel-devel < %{evr}
Obsoletes:      rust-tectonic+toml-devel < %{evr}

%description
Modernized, complete, embeddable TeX/LaTeX engine. Tectonic is forked from the
XeTeX extension to the classic “Web2C” implementation of TeX and uses the
TeXLive distribution of support files.

%files
%license LICENSE LICENSE.dependencies
%doc CARGO_README.md CHANGELOG.md CODE_OF_CONDUCT.md CONTRIBUTING.md README.md
%{_bindir}/tectonic

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 0.17.0-2
- Switch to terra_cargo BuildSystem
