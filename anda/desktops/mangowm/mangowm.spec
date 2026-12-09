%global mangowc_ver 0.12.5-1

Name:           mangowm
Version:        0.19.13
Release:        1%{?dist}
Summary:        A modern, lightweight, high-performance Wayland compositor built on dwl
License:        GPL-3.0-or-later AND MIT AND X11 AND CC0-1.0
Packager:       Olivia <git@olivia.sh>
URL:            https://github.com/mangowm/mango
Source:         %{url}/archive/%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wlroots-0.19)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libcjson)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  scenefx-devel

Conflicts:      mangowc < %{mangowc_ver}
Obsoletes:      mangowc < %{mangowc_ver}
Provides:       mangowc = %{mangowc_ver}

%description
MangoWM is a modern, lightweight, high-performance Wayland compositor built on
dwl — crafted for speed, flexibility, and a customizable desktop experience.

%prep
%autosetup -n mango-%{version}

%conf
%meson

%build
%meson_build

%install
%meson_install

%files
%doc README.md
%license LICENSE
%{_bindir}/mango
%{_bindir}/mangonag
%{_bindir}/mmsg
%{_sysconfdir}/mango/config.conf
%{_sysconfdir}/mango/config.toml
%{_datadir}/wayland-sessions/mango.desktop
%{_datadir}/xdg-desktop-portal/mango-portals.conf
%{_mandir}/man1/mmsg.1.*
%{_mandir}/man1/mangonag.1.*
%{_userunitdir}/mango-session.target

%changelog
* Fri Oct 09 2026 Owen Zimmerman <owen@fyralabs.com> - 0.18.0-1 
- Update for 0.18.0, use %%conf

* Sun Jul 19 2026 Olivia <git@olivia.sh> - 0.15.4-2
- Update packager

* Wed Mar 04 2026 Olivia <git@olivia.sh> - 0.12.5-1
- Rename to mangowm

* Wed Nov 12 2025 Olivia <git@olivia.sh>
- Package mangowc
