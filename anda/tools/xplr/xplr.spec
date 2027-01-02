%undefine __brp_mangle_shebangs

%global crate xplr

Name:           xplr
Version:        1.2.2
Release:        2%{?dist}
Summary:        Hackable, minimal, fast TUI file explorer

SourceLicense:  MIT
License:        Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND GPL-3.0-only AND MIT AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0) AND MPL-2.0 AND (Unlicense OR MIT) AND Zlib
URL:            https://crates.io/crates/xplr
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
A hackable, minimal, fast TUI file explorer.

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/xplr

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 1.2.2-2
- Switch to terra_cargo BuildSystem
