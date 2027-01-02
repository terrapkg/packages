%global crate git-biance

Name:           git-biance
Version:        0.1.2
Release:        2%?dist
Summary:        Visualize code contributions in a GitHub-style graph

License:        GPL-3.0-or-later
URL:            https://crates.io/crates/git-biance
Source:         %{terra_crates_source}

Packager:       xiaoshihou <xiaoshihou@tutamail.com>
BuildRequires:  cargo-rpm-macros
BuildRequires:  terra-cargo-rpm-macros

%description
biance（鞭策，biān cè，spur）is a small rust
program that shows and visualizes code contributions
in a git repository.

%prep
%autosetup -n %{crate}-%{version} -p1
%cargo_prep_online

%build
%cargo_build
%{cargo_license_summary_online}
%{cargo_license_online} > LICENSE.dependencies

%install
%terra_cargo_install

%files
%license LICENSE LICENSE.dependencies
%doc README.md README-zh.md
%{_bindir}/%{crate}

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.1.2-2
- Clean up spec
