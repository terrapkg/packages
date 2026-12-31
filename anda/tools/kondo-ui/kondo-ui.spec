%global crate kondo-ui

Name:           kondo-ui
Version:        0.8.0
Release:        2%{?dist}
Summary:        Filesystem cleaning tool that recursively searches directories
SourceLicense:  MIT
License:        Apache-2.0 AND BSD-3-Clause AND MIT AND MPL-2.0 AND Unicode-DFS-2016 AND (Apache-2.0 OR MIT) AND (Unlicense OR MIT)
URL:            https://crates.io/crates/kondo-ui
Source0:        %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/tbillington/kondo/master/LICENSE
BuildSystem:    terra_cargo
BuildRequires:  pkgconfig(glib-2.0) pkgconfig(cairo) pkgconfig(cairo-gobject) pkgconfig(gdk-pixbuf-2.0) >= 2.30 pkgconfig(pango) >= 1.36 pkgconfig(atk) >= 2.14
BuildRequires:  pkgconfig(gdk-3.0) >= 3.22
BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo4rpm

%description
Filesystem cleaning tool that recursively searches directories for known
project structures and allows you to clean them of unnecessary files like build
artifacts.

%install -a
cp %{S:1} LICENSE

%files
%license LICENSE LICENSE.dependencies
%{_bindir}/kondo-ui

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.8.0-2
- Switch to terra_cargo BuildSystem
