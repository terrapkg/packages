Name:           uiua
Version:        0.19.1
Release:        1%{?dist}
Summary:        A tacit array programming language
SourceLicense:  MIT
License:        %{sourcelicense}
URL:            https://www.uiua.org/
Source:         https://github.com/uiua-lang/uiua/archive/refs/tags/%{version}.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  cargo4rpm
BuildRequires:  clang-libs
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(wayland-client)
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C
# Broken lock file, hopefully remove next version
cargo update --workspace
%cargo_prep_online

%files
%doc readme.md
%license license LICENSE.dependencies
%{_bindir}/uiua

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com> - 1.19.1-1
- Initial commit
