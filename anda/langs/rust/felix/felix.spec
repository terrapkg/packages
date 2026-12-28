%global crate felix
%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

Name:           felix
Version:        2.16.1
Release:        2%?dist
Summary:        Tui file manager with vim-like key mapping

License:        MIT
URL:            https://crates.io/crates/felix
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  pkgconfig(libgit2)
BuildRequires:   pkgconfig(libzstd)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Tui file manager with vim-like key mapping.

%files
%license LICENSE
%doc CHANGELOG.md
%doc README.md
%{_bindir}/fx

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2.16.1-2
- Switch to terra_cargo BuildSystem
