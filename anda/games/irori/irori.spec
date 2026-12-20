# Full DWARF (debuginfo=2) with LTO across GPUI exceeds typical builder RAM.
%global rustflags_debuginfo 1

Name:           irori
Version:        1.6.7
Release:        1%{?dist}
Summary:        Every game you own, around one fire
License:        GPL-3.0-or-later
URL:            https://irori.app
Source0:        https://github.com/irori-app/irori/archive/refs/tags/v%{version}/irori-%{version}.tar.gz
Packager:       Edward Borges <eduardo8242@gmail.com>

ExclusiveArch:  x86_64 aarch64

BuildRequires:  anda-srpm-macros
BuildRequires:  cargo-rpm-macros >= 24
BuildRequires:  cargo >= 1.95
BuildRequires:  rust >= 1.95
BuildRequires:  gcc
BuildRequires:  lld
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(webkit2gtk-4.1)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  desktop-file-utils
BuildRequires:  appstream

# Runtime dlopen and icon-theme dependencies not captured by ELF DT_NEEDED.
Requires:       hicolor-icon-theme
Requires:       libwayland-client.so.0()(64bit)
Requires:       vulkan-loader

# Keep WebKitGTK optional: Irori falls back to the system browser without irori-sign-in.
Recommends:     irori-sign-in = %{version}-%{release}
Recommends:     aria2
Suggests:       irori-session = %{version}-%{release}
Suggests:       wine
Suggests:       umu-launcher
Suggests:       gamemode
Suggests:       mangohud

%description
Irori is a native game launcher written in Rust with GPUI. It gathers Epic Games,
GOG, Amazon Games, ZOOM Platform, itch.io, installed Steam games, emulated games,
and manually added titles into one library.

%package sign-in
Summary:        Irori's store sign-in window
Requires:       irori = %{version}-%{release}

%description sign-in
Optional WebKitGTK helper window that lets Irori show store sign-in pages
directly instead of opening them in the system browser.

%package session
Summary:        Standalone Wayland gaming session for Irori Big Picture
Requires:       irori = %{version}-%{release}
Requires:       (kwin-wayland or sway or gamescope)

%description session
Optional Wayland display-manager session that launches Irori directly in Big
Picture mode without starting a full desktop environment.

%prep
%autosetup -n irori-%{version}
%cargo_prep_online

%build
# Upstream release profile uses fat LTO, which exceeds 20 GB RAM with opt-level=3 and debuginfo.
export CARGO_PROFILE_RPM_LTO=thin
%cargo_build -- -p irori -p irori-sign-in -p irori-session
# Crates like brotli and ash unpack .rs files with +x, which breaks brp-mangle-shebangs.
find %{_cargo_home}/registry/src -type f -name '*.rs' -exec chmod a-x {} +

%install
install -Dm755 target/rpm/irori %{buildroot}%{_bindir}/irori
install -Dm755 target/rpm/irori-sign-in %{buildroot}%{_bindir}/irori-sign-in
install -Dm755 target/rpm/irori-session %{buildroot}%{_bindir}/irori-session
install -Dm644 packaging/irori.desktop %{buildroot}%{_appsdir}/irori.desktop
install -Dm644 packaging/session/irori-session.desktop \
  %{buildroot}%{_datadir}/wayland-sessions/irori-session.desktop
install -Dm644 packaging/irori.svg %{buildroot}%{_scalableiconsdir}/irori.svg
install -Dm644 packaging/irori-symbolic.svg \
  %{buildroot}%{_hicolordir}/symbolic/apps/irori-symbolic.svg
install -Dm644 packaging/linux/app.irori.Irori.metainfo.xml \
  %{buildroot}%{_metainfodir}/app.irori.Irori.metainfo.xml
%cargo_license_summary_online
%cargo_license_preamble_online
%{cargo_license_online} > LICENSE.dependencies

%check
desktop-file-validate %{buildroot}%{_appsdir}/irori.desktop
# Wayland session files use DesktopNames=, which desktop-file-validate rejects.
test -f %{buildroot}%{_datadir}/wayland-sessions/irori-session.desktop
appstreamcli validate --no-net %{buildroot}%{_metainfodir}/app.irori.Irori.metainfo.xml

%files
%license LICENSE
%license LICENSE.dependencies
%doc README.md THIRD-PARTY-NOTICES.md
%{_bindir}/irori
%{_appsdir}/irori.desktop
%{_scalableiconsdir}/irori.svg
%{_hicolordir}/symbolic/apps/irori-symbolic.svg
%{_metainfodir}/app.irori.Irori.metainfo.xml

%files sign-in
%license LICENSE
%{_bindir}/irori-sign-in

%files session
%license LICENSE
%{_bindir}/irori-session
%{_datadir}/wayland-sessions/irori-session.desktop

%changelog
* Sat Dec 19 2026 Edward Borges <eduardo8242@gmail.com> - 1.6.7-1
- Initial Terra package
