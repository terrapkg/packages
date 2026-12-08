%global debug_package   %{nil}

%global commit          62bb04560bd8a073049259c130533ac8d3126607
%global shortcommit     %(c=%{commit}; echo ${c:0:7})
%global commitdate      20261207

%global ver 1.0.0

Name:   	xdg-desktop-portal-umbriel-nightly
Version:	%{ver}^%{commitdate}git.%{shortcommit}
Release:	1%{?dist}
Summary:    An xdg-desktop-portal backend for the Umbriel compositor

License:	MIT
URL:		https://github.com/noctalia-dev/xdg-desktop-portal-umbriel
Source0:	%{url}/archive/%{commit}/xdg-desktop-portal-umbriel-%{commit}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(sdbus-c++) >= 2.0
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.39
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pango) >= 1.50
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  stb_image_resize2-devel
BuildRequires:  systemd-rpm-macros

BuildSystem:    meson
BuildOption(prep):  -n xdg-desktop-portal-umbriel-%{commit}
BuildOption:    --buildtype=release
BuildOption:    -Dtests=false

Requires:       xdg-desktop-portal

Conflicts:      xdg-desktop-portal-umbriel

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
%{summary}.

%post
%systemd_user_post xdg-desktop-portal-umbriel.service

%preun
%systemd_user_preun xdg-desktop-portal-umbriel.service

%postun
%systemd_user_postun xdg-desktop-portal-umbriel.service

%files
%doc README.md
%license LICENSE
%{_bindir}/umbriel-global-shortcuts-editor
%{_userunitdir}/xdg-desktop-portal-umbriel.service
%{_libexecdir}/umbriel-share-picker
%{_libexecdir}/xdg-desktop-portal-umbriel
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.umbriel.service
%{_datadir}/xdg-desktop-portal/portals/umbriel.portal
%{_datadir}/xdg-desktop-portal/umbriel-portals.conf
%{_datadir}/xdg-desktop-portal-umbriel/

%changelog
* Tue Dec 08 2026 Cypress Reed <cypress@fyralabs.com>
- Sync packaging with the stable package

* Mon Aug 24 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
