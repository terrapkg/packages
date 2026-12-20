%global appid app.chilpa.Chilpa

Name:           chilpa
Version:        0.1.5
Release:        1%{?dist}
Summary:        A native Hi-Fi music player unifying local libraries and self-hosted services
SourceLicense:  MIT
License:        Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND OFL-1.1 AND Unicode-3.0 AND Unlicense AND Zlib
URL:            https://chilpa.app
Source0:        https://github.com/vicrodh/chilpa/archive/refs/tags/v%{version}.tar.gz
#Disabling bundled Opus in order to use the system's
Patch0:         use-system-opus.patch
Packager:       XOKIX <80292506+XOKIX@users.noreply.github.com>

ExclusiveArch:  x86_64 aarch64

BuildRequires: anda-srpm-macros
BuildRequires: cargo-rpm-macros
BuildRequires: cargo >= 1.96
BuildRequires: rust >= 1.96
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: make
BuildRequires: pkgconf-pkg-config
BuildRequires: lld
BuildRequires:  qt6-qtbase-devel >= 6.11
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel >= 6.11
BuildRequires:  qt6-qtshadertools
BuildRequires:  vulkan-headers
BuildRequires:  libglvnd-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  wayland-devel
BuildRequires:  alsa-lib-devel
BuildRequires:  pipewire-jack-audio-connection-kit-devel
BuildRequires:  pipewire-devel >= 1.0
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  dbus-devel >= 1.6
BuildRequires:  openssl-devel
BuildRequires:  sqlite-devel >= 3.34.1
BuildRequires:  turbojpeg-devel >= 3.0
BuildRequires:  opus-devel
BuildRequires:  desktop-file-utils

Requires:  qt6-qtdeclarative
Requires:  qt6-qtsvg
Requires:  hicolor-icon-theme

Recommends: bubblewrap
Recommends: pipewire-utils
Recommends: pulseaudio-utils
Recommends: alsa-utils
Recommends: xdg-desktop-portal
Recommends: qt6-qtimageformats

%description
Chilpa plays music from local and remote sources, including streaming platforms.

%prep
%autosetup -p1
rm -f crates/*/assets/shaders/*.qsb crates/chilpa-plugin/tests/fixtures/fixture.wasm
sed -i 's|$(git rev-parse --show-toplevel)|$PWD|' tools/shaders/build
%cargo_prep_online

%build
bash tools/shaders/build
export TURBOJPEG_SOURCE=explicit
export TURBOJPEG_DYNAMIC=1
export TURBOJPEG_LIB_DIR=%{_libdir}
export TURBOJPEG_INCLUDE_DIR=%{_includedir}
%cargo_build -- -p chilpa-qt

%install
install -Dpm755 target/rpm/chilpa-qt %{buildroot}%{_bindir}/chilpa-qt
install -Dpm644 packaging/linux/%{appid}.svg %{buildroot}%{_scalableiconsdir}/%{appid}.svg
install -Dpm644 assets/logo.png %{buildroot}%{_hicolordir}/512x512/apps/%{appid}.png
install -Dpm644 packaging/linux/%{appid}.metainfo.xml %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
%desktop_file_install packaging/linux/%{appid}.desktop
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop


%files
%license LICENSE LICENSE.dependencies licenses/ crates/chilpa-qt-sources/third-party/LICENSE-circle-flags.md
%doc README.md
%{_bindir}/chilpa-qt
%{_appsdir}/%{appid}.desktop
%{_scalableiconsdir}/%{appid}.svg
%{_hicolordir}/512x512/apps/%{appid}.png
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Sun Dec 20 2026 XOKIX <80292506+XOKIX@users.noreply.github.com> - 0.1.5-1
- Add the package to Terra
