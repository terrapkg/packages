%bcond check 1

%global crate dysk

Name:           dysk
Version:        3.8.2
Release:        2%{?dist}
Summary:        Give information on mounted filesystems

SourceLicense:  MIT
License:        (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND MIT AND (MIT OR Apache-2.0) AND (Unlicense OR MIT)
URL:            https://crates.io/crates/dysk
Source:         %{terra_crates_source}
Packager:       madonuko <mado@fyralabs.com>, Owen Zimmerman <owen@fyralabs.com>
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros

%description
%{summary}.

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_bindir}/dysk

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 3.8.2-2
- Switch to terra_cargo BuildSystem

* Thu Mar 05 2026 madonuko <mado@fyralabs.com> - 3.6.0-1
- Initial package.
