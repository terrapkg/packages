%global appid com.jaoushingan.WaydroidHelper
%define debug_package %{nil}
%global __provides_exclude_from ^%{_libdir}/waydroid-helper/.*$
%global __requires_exclude ^(libcasilda-1[.]0[.]so[.]1($|[(])|libwaydroid-helper-manette-0[.]2[.]so[.]0($|[(])|typelib[(](Casilda|Manette|Shumate|Rsvg)[)])
%global casilda_commit abb43362fc6ffcb24ffd5c0def2bc4a853ab9c33
%global casilda_ver 1.6.0
%global libmanette_commit f04d4ebaac8043dc54570769f441ef421ba7042a
%global libmanette_ver 0.2.13

Name:           waydroid-helper
Version:        0.3.5
Release:        1%{?dist}
Summary:        User-friendly way to configure Waydroid and install extensions
License:        GPL-3.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://github.com/waydroid-helper/waydroid-helper
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Source1:        https://github.com/waydroid-helper/casilda/archive/%{casilda_commit}/casilda-%{casilda_commit}.tar.gz
Source2:        https://github.com/waydroid-helper/libmanette/archive/%{libmanette_commit}/libmanette-%{libmanette_commit}.tar.gz
Packager:       madonuko <mado@fyralabs.com>

# https://github.com/waydroid-helper/waydroid-helper/blob/main/waydroid-helper.spec

Recommends:     bindfs
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  libadwaita-devel
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(wlroots-0.20)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(libevdev)
BuildRequires:  pkgconfig(hidapi-hidraw)
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  systemd
BuildRequires:  desktop-file-utils

Requires:       gtk4
Requires:       libadwaita
Requires:       vte291-gtk4
Requires:       libshumate
Requires:       librsvg2
Requires:       libgudev
Requires:       waydroid
Requires:       fakeroot
Requires:       android-tools
Requires:       python3-gobject
Requires:       python3dist(aiofiles)
Requires:       python3dist(httpx)
Requires:       python3dist(pycairo)
Requires:       python3dist(pygobject) >= 3.50
Requires:       python3dist(pywayland)
Requires:       python3dist(pyyaml)
Requires:       python3dist(dbus-python)

Provides:       bundled(casilda) = %{casilda_ver}
Provides:       bundled(libmanette) = %{libmanette_ver}

%description
Waydroid Helper is a graphical user interface application
written in Python using PyGObject. It provides a user-friendly
way to configure Waydroid and install extensions,
including Magisk and ARM translation.

%prep
%autosetup
mkdir -p subprojects/casilda subprojects/libmanette
tar -xf %{S:1} -C subprojects/casilda --strip-components=1
tar -xf %{S:2} -C subprojects/libmanette --strip-components=1

%conf
%meson \
    -Dembedded_window=enabled \
    -Dgamepad=enabled

%build
%meson_build

%install
%meson_install
sh packaging/obs/install-private-casilda.sh %{buildroot} %{_libdir}
install -Dm644 subprojects/casilda*/COPYING Casilda-COPYING
install -Dm644 subprojects/libmanette*/COPYING libmanette-COPYING

%terra_appstream
%find_lang %name

%post
%systemd_post waydroid-mount.service
%systemd_user_post waydroid-monitor.service

%preun
%systemd_preun waydroid-mount.service
%systemd_user_preun waydroid-monitor.service

%postun
%systemd_postun_with_restart waydroid-mount.service
%systemd_user_postun_with_restart waydroid-monitor.service

%files -f %name.lang
%license COPYING Casilda-COPYING libmanette-COPYING
%doc README.md
%_bindir/waydroid-helper
%_bindir/waydroid-cli
%_datadir/waydroid-helper/
%_datadir/applications/%appid.desktop
%_scalableiconsdir/%appid.svg
%_iconsdir/hicolor/symbolic/apps/%appid-symbolic.svg
%_datadir/metainfo/%appid.metainfo.xml
%_datadir/glib-2.0/schemas/%appid.gschema.xml
%_datadir/polkit-1/actions/%appid.policy
%_datadir/dbus-1/system.d/id.waydro.Mount.conf
%_datadir/dbus-1/system-services/id.waydro.Mount.service
%_unitdir/waydroid-mount.service
%_userunitdir/waydroid-monitor.service
%_libdir/waydroid-helper/

%changelog
* Wed Dec 23 2026 Owen Zimmerman <owen@fyralabs.com> - 0.3.5-1
- Build embedded_window and gamepad
- Use %%conf
- Proper %%description wrapping

* Thu Mar 05 2026 madonuko <mado@fyralabs.com> - 0.2.9-1
- Initial package
