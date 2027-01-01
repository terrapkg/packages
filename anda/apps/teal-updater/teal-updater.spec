%global appid io.github.rfrench3.teal-updater

Name:           teal-updater
Version:        1.5.3
Release:        1%{?dist}
Summary:        Update your system

License:        GPL-2.0-or-later AND BSD-3-Clause AND CC0-1.0
URL:            https://github.com/rfrench3/teal-updater
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

Packager:       Robert French <frenchrobertm@outlook.com>

BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  systemd-rpm-macros
BuildRequires:  gettext

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(SDL3)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Widgets)

BuildRequires:  cmake(KF6Kirigami)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6ColorScheme)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6KirigamiAddons)

Requires:       kf6-kirigami%{?_isa}
Requires:       kf6-kirigami-addons%{?_isa}
Requires:       kf6-qqc2-desktop-style%{?_isa}
Requires:       qqc2-breeze-style%{?_isa}
Requires:       qt6-qtimageformats%{?_isa}
Requires:       qt6-controllable%{?_isa}
Requires:       hicolor-icon-theme
Requires:       systemd%{?_isa} >= 258

Provides:       teal-updater = %{evr}
Obsoletes:      bazzite-updater <= 1.5.3

%description
This is a convenient, easy-to-use interface for updating a Linux system.
By default it is configured for Bazzite, and distributors are expected
to modify those configurations within their image build.
- Simple and powerful
- Full support for all input types (keyboard, mouse, controller, touchscreen)
- Highly configurable

%prep
%autosetup

%conf
%cmake

%build
%cmake_build

%install
%cmake_install

%find_lang teal-updater

%check
desktop-file-validate %{buildroot}%{_kf6_datadir}/applications/%{appid}.desktop

%files -f teal-updater.lang
%license LICENSES/{BSD-3-Clause.txt,CC0-1.0.txt,GPL-2.0-or-later.txt}
%doc README.md
%{_bindir}/teal-updater
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.*.xml
%{_scalableiconsdir}/%{appid}.svg
%{_datadir}/%{name}/

%changelog
* Sat Jul 04 2026 Robert French - 0.8.0
- Added config file support

* Thu Feb 05 2026 Robert French
- Initial rpm build of Bazzite Updater
