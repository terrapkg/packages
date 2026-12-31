%global crate koji

# differentiate from fedora koji
%global diffname git-%{crate}
%global altdiffname cococonscious-%{crate}

Name:           %{diffname}
Version:        3.4.0
Release:        2%?dist
Summary:        Interactive CLI for creating conventional commits
SourceLicense:  MIT
License:        (Apache-2.0 OR MIT) AND BSD-3-Clause AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND BSD-3-Clause AND CC0-1.0 AND ISC AND MIT AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT)
URL:            https://crates.io/crates/koji
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libgit2)
BuildRequires:  pkgconfig(libssh2)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%install -a
mv %{buildroot}%{_bindir}/%{crate} %{buildroot}%{_bindir}/%{diffname}

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md README.md
%{_bindir}/%{diffname}

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 3.4.0-2
- Switch to terra_cargo BuildSystem
