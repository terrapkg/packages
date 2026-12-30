%global crate game-2048

Name:           game-2048
Version:        0.5.1
Release:        2%{?dist}
Summary:        Cli implementation of the popular 2048 game written in rust

SourceLicense:  MIT
License:        MIT
URL:            https://crates.io/crates/game-2048
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
Provides:       2048-rs
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%install -a
install -Dm755 %{buildroot}/%{_bindir}/game-2048 %{buildroot}/%{_bindir}/2048-rs
rm %{buildroot}/%{_bindir}/game-2048

%files
%license LICENSE LICENSE/dependencies
%doc README.md
%{_bindir}/2048-rs

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.5.1-2
- Switch to terra_cargo BuildSystem
