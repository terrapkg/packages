%global appid de.berny23.virtual_surround_manager

Name:           virtual-surround-manager
Version:        1.4.0
Release:        1%{?dist}
Summary:        3D sound for headphones
License:        MIT
URL:            https://github.com/Berny23/virtual-surround-manager
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Packager:       SuicideFromVenus <j99618618@gmail.com>

BuildRequires:  cmake >= 3.28
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  kf6-ki18n-devel
BuildRequires:  kf6-kcoreaddons-devel
BuildRequires:  kf6-kiconthemes-devel
BuildRequires:  kf6-kconfig-devel
BuildRequires:  kf6-kirigami-devel
BuildRequires:  kf6-qqc2-desktop-style
BuildRequires:  kf6-rpm-macros
BuildRequires:  terra-desktop-files-rpm-macros
BuildRequires:  terra-kf6-rpm-macros

# QML modules are loaded at runtime and are not detected automatically
Requires:       kf6-kirigami
Requires:       kf6-kirigami-addons
Requires:       kf6-qqc2-desktop-style
Requires:       qt6-qtsvg
Requires:       pipewire
Requires:       hicolor-icon-theme

%description
Virtual Surround Manager creates a virtual 7.1/5.1 surround sound device on top
of PipeWire and routes your audio through HRIR convolution or tuned output
profiles, giving headphones 3D sound. It has a Kirigami interface and an
optional system tray icon.

%prep
%autosetup -n %{name}-%{version}

%conf
%cmake_kf6 -G Ninja

%build
%cmake_build

%install
%cmake_install
%find_lang %{name}

%check
%desktop_file_validate %{buildroot}%{_kf6_appsdir}/%{appid}.desktop

%files -f %{name}.lang
%license LICENSE
%doc README.md
%{_kf6_bindir}/%{name}
%{_kf6_datadir}/%{name}/
%{_kf6_appsdir}/%{appid}.desktop
%{_scalableiconsdir}/%{appid}.svg
%{_kf6_metainfodir}/%{appid}.metainfo.xml

%changelog
* Wed Dec 09 2026 SuicideFromVenus <j99618618@gmail.com> - 1.3.1-1
- Initial package
