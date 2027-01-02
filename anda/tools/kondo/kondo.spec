%global crate kondo

Name:           kondo
Version:        0.9
Release:        1%{?dist}
Summary:        Filesystem cleaning tool for projects

SourceLicense:  MIT
License:        MIT AND (Apache-2.0 OR MIT) AND (Unlicense OR MIT)
URL:            https://crates.io/crates/kondo
Source0:        %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/tbillington/kondo/master/LICENSE
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros

%description
Filesystem cleaning tool that recursively searches directories for known
project structures and determines how much space you could save by deleting the
unnecessary files.

%install -a
install -Dm644 %{SOURCE1} %{buildroot}/%{_datadir}/licenses/kondo/LICENSE

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/kondo

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.9.0-2
- Switch to terra_cargo BuildSystem
