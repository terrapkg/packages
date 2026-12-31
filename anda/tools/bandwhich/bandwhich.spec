%global crate bandwhich

Name:           bandwhich
Version:        0.23.1
Release:        2%?dist
Summary:        Display current network utilization by process, connection and remote IP/hostname

SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND MIT AND Zlib
URL:            https://crates.io/crates/bandwhich
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Display current network utilization by process,
connection and remote IP/hostname.

%files
%license LICENSE.md LICENSE.dependencies
%doc CHANGELOG.md CODE_OF_CONDUCT.md CONTRIBUTING.md INSTALL.md README.md
%{_bindir}/bandwhich

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 0.23.1-2
- Switch to terra_cargo BuildSystem
