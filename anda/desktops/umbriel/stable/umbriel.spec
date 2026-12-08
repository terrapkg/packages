%global debug_package   %{nil}

Name:   	umbriel
Version:	1.0.0
Release:	1%{?dist}
Summary:	A Wayland compositor built on wlroots

License:	MIT
URL:		https://github.com/noctalia-dev/umbriel
Source0:    https://github.com/noctalia-dev/umbriel/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  anda-srpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(wlroots-0.20) >= 0.20.1
BuildRequires:  pkgconfig(wayland-server) >= 1.24
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.47
BuildRequires:  pkgconfig(xkbcommon) >= 1.10.0
BuildRequires:  pkgconfig(libinput) >= 1.29
BuildRequires:  pkgconfig(libeis-1.0) >= 1.3
BuildRequires:  pkgconfig(pixman-1) >= 0.43.0
BuildRequires:  pkgconfig(libdrm) >= 2.4.129
BuildRequires:  pkgconfig(libdisplay-info) >= 0.3.0
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libsystemd) >= 243
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(jemalloc)
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gbm)

BuildSystem:           meson
BuildOption:           -Dtests=disabled -Dharness=disabled
BuildOption:           --buildtype=release
BuildOption(install):  --skip-subprojects

Requires:       xorg-x11-server-Xwayland
Requires:       systemd >= 254
Requires:       xdg-desktop-portal-umbriel

Conflicts:      umbriel-nightly

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
A Wayland compositor designed for daily use, with scrolling and dwindle layouts, per-output workspaces, window rules, blur, shadows, and fluid animations.

%install -a
install -d %{buildroot}%{bash_completions_dir} %{buildroot}%{zsh_completions_dir} %{buildroot}%{fish_completions_dir}
%{_vpath_builddir}/umbriel completions bash > %{buildroot}%{bash_completions_dir}/umbriel
%{_vpath_builddir}/umbriel completions zsh > %{buildroot}%{zsh_completions_dir}/_umbriel
%{_vpath_builddir}/umbriel completions fish > %{buildroot}%{fish_completions_dir}/umbriel.fish

%post
%systemd_user_post umbriel.service

%preun
%systemd_user_preun umbriel.service

%postun
%systemd_user_postun umbriel.service

%files
%doc README.md
%license LICENSE
%{_bindir}/{,start-}umbriel
%{_datadir}/umbriel/
%{_datadir}/wayland-sessions/umbriel.desktop
%{_userunitdir}/umbriel{.service,-session.target,-shutdown.target}
%{_prefix}/lib/dinit.d/

%pkg_completion -Bfz umbriel

%changelog
* Tue Dec 08 2026 Cypress Reed <cypress@fyralabs.com>
- initial package based on umbriel-nightly
