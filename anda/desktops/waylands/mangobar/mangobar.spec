Name:           mangobar
Version:        0.2.3
Release:        1%{?dist}
Summary:        A Wayland status bar for mangowm
URL:            https://github.com/mangowm/mangobar
Source0:        %{url}/archive/%{version}/mangobar-%{version}.tar.gz
License:        GPL-3.0-only

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  python3
BuildRequires:  cjson-devel
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  fcft-devel
BuildRequires:  tllist-devel
BuildRequires:  pixman-devel
BuildRequires:  cairo-devel
BuildRequires:  pango-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  systemd-devel
BuildRequires:  gdk-pixbuf2-devel
BuildRequires:  libxkbcommon-devel

Suggests:       mangowm
Packager:       Its-J <jonah@fyralabs.com>

%description
A Wayland status bar for mangowm, built on wlr-layer-shell, with a
StatusNotifierItem system tray and CSS-based styling.

%prep
%autosetup -n mangobar-%{version}

%conf
%meson

%build
%meson_build

%install
%meson_install

%files
%{_bindir}/mangobar
%license LICENSE
%doc README.md config.jsonc style.css.example

%changelog
* Tue Dec 01 2026 Sander van Rossem <sander@maxserv.com> - 0.2.3-1
- Move to new upstream repository mangowm/mangobar
- Switch from nightly commits to tagged releases

* Sat May 23 2026 Its-J <jonah@fyralabs.com>
- Package mangobar
