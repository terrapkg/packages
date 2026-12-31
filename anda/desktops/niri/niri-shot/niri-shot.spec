Name:                   niri-shot
Version:                0.2.0
Release:                2%{?dist}
Summary:                Screenshot tool for Niri Wayland compositor with annotation support
SourceLicense:          MIT
License:                %{sourcelicense} AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MPL-2.0 AND (Unlicense OR MIT)
URL:                    https://github.com/otaviosoaresp/niri-shot
Source0:                %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:            terra_cargo
BuildRequires:          cargo-rpm-macros
BuildRequires:          cargo4rpm
BuildRequires:          pkgconfig(cairo)
BuildRequires:          pkgconfig(cairo-gobject)
BuildRequires:          pkgconfig(glib-2.0)
BuildRequires:          pkgconfig(graphene-gobject-1.0)
BuildRequires:          pkgconfig(gtk4)
BuildRequires:          pkgconfig(pango)
Requires:               slurp
Requires:               grim
Packager:               Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/niri-shot

%changelog
* Thu Dec 03 2026 Owen Zimmerman <owen@fyralabs.com> - 0.2.0-1
- Initial commit
