Name:           kaleidoscope-launcher
Version:        2.1
Release:        1%{?dist}
Summary:        Control-center popup for KDE Plasma 6 with search, themes, quick controls and a system monitor
License:        MIT
URL:            https://github.com/SuicideFromVenus/Kaleidoscope-Launcher
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  qt6-rpm-macros
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
# Optional at build time, but without it the search bar only finds the popup's own panels
BuildRequires:  kf6-krunner-devel

Requires:       plasma-workspace
Requires:       kf6-kirigami
Requires:       kf6-kcmutils
Requires:       libksysguard
Requires:       qt6-qtdeclarative

# Each quick control greys itself out if its tool is missing, so these are soft
Recommends:     cava
Recommends:     NetworkManager
Recommends:     util-linux
Recommends:     wireplumber
Recommends:     pulseaudio-utils
Recommends:     kf6-kconfig
Recommends:     systemd
Suggests:       power-profiles-daemon

Packager:       SuicideFromVenus <j99618618@gmail.com>

%description
Kaleidoscope is a Plasma 6 control-center popup widget. It has a KRunner-backed
search bar, color scheme and wallpaper pickers, quick controls (Wi-Fi,
Bluetooth, night light, power profile, volume, brightness), a live system
monitor, an MPRIS media player, a per-app audio mixer, an optional cava audio
visualizer and weather effects.

This package ships the plasmoid and its helper QML plugin (org.kaleidoscope.audio).

%prep
%autosetup -n Kaleidoscope-Launcher-%{version}

%conf
%global _vpath_srcdir plugin
%cmake -DCMAKE_BUILD_TYPE=Release

%build
%cmake_build

%install
# The plugin's CMakeLists has no install() rules, so install by hand
install -d %{buildroot}%{_qt6_qmldir}/org/kaleidoscope/audio
install -m0755 %{__cmake_builddir}/org/kaleidoscope/audio/libkaleidoscopeaudio.so \
    %{buildroot}%{_qt6_qmldir}/org/kaleidoscope/audio/
install -m0644 %{__cmake_builddir}/org/kaleidoscope/audio/qmldir \
    %{buildroot}%{_qt6_qmldir}/org/kaleidoscope/audio/
install -m0644 %{__cmake_builddir}/org/kaleidoscope/audio/kaleidoscopeaudio.qmltypes \
    %{buildroot}%{_qt6_qmldir}/org/kaleidoscope/audio/

install -d %{buildroot}%{_datadir}/plasma/plasmoids/org.kaleidoscope.plasmoid
cp -a package/. %{buildroot}%{_datadir}/plasma/plasmoids/org.kaleidoscope.plasmoid/

%files
%license LICENSE
%doc README.md
%{_qt6_qmldir}/org/kaleidoscope/
%{_datadir}/plasma/plasmoids/org.kaleidoscope.plasmoid/

%changelog
* Sun Dec 06 2026 SuicideFromVenus <j99618618@gmail.com> - 1-1
- Initial package
