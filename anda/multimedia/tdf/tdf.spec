%global submodule_ratatui       6a0b8ddf76ed9ecd88578766f5c90e8938bf0c43
%global submodule_ratatui_image 9564ae6466188defc546bb2739de951ebd79aa6c

Name:           tdf
Version:        0.5.0
Release:        3%{?dist}
Summary:        A tui-based PDF viewer
URL:            https://github.com/itsjunetime/tdf
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Source1:        https://github.com/itsjunetime/ratatui/archive/%{submodule_ratatui}.tar.gz
Source2:        https://github.com/itsjunetime/ratatui-image/archive/%{submodule_ratatui_image}.tar.gz
SourceLicense:  AGPL-3.0-or-later
License:        %{sourcelicense} AND
BuildSystem:    terra_cargo
BuildRequires:  cargo4rpm
BuildRequires:  cargo-rpm-macros
BuildRequires:  fontconfig-devel
BuildRequires:  mupdf
BuildRequires:  glib2
BuildRequires:  libgcc
BuildRequires:  clang
BuildRequires:  python3

Packager:       Its-J <jonah@fyralabs.com>

%description
A terminal-based PDF viewer.
Designed to be performant, very responsive,
and work well with even very large PDFs. Built with ratatui.

%prep
%autosetup -C
%submodule_setup ratatui
%submodule_setup ratatui-image
%cargo_prep_online
pushd ratatui-image
%cargo_prep_online
popd
pushd ratatui
%cargo_prep_online
popd

%files
%doc README.md
%license LICENSE
%license LICENSE.dependencies
%{_bindir}/tdf

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com>
- Switch to BuildSystem
- Use SPDX license identifier
- Switch to submodule setup
- Add dependency licenses

* Tue Apr 14 2026 Its-J <jonah@fyralabs.com>
- Add email to my previous contributor attributions

* Wed Oct 22 2025 Its-J <jonah@fyralabs.com>
- Initial Commit
