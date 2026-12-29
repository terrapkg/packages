%global appid com.flatpost.flatpostapp

Name:          flatpost
Version:       1.2.0
Release:       2%?dist
License:       BSD-2-Clause
Summary:       Desktop environment agnostic Flathub software center.

URL:            https://github.com/gloriouseggroll/flatpost
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  make
BuildRequires:  desktop-file-utils
BuildRequires:  terra-desktop-files-rpm-macros

Provides:	nobara-updater

# App Deps
Requires: python
Requires: python3
Requires: python3-gobject
Requires: python3-requests
Requires: python3-pillow
Requires: python3-svgwrite
Requires: python3-fonttools
Requires: python3-numpy

Requires: flatpak
Requires: glib2
Requires: gtk3
Requires: gtk4
Requires: xdg-utils

%description
Desktop environment agnostic Flathub software center. Allows for browsing,
installation, removal, updating, and permission management of flatpak packages and repositories.

%prep
%autosetup -p1
sed -i 's/^Version .*/Version %{version}/' src/flatpost.py

%build

%install
install -Dm644 src/fp_turbo.py -t %{buildroot}%{python3_sitelib}/flatpost
install -Dm755 src/flatpost.py %{buildroot}%{_bindir}/flatpost
install -Dm644 data%{_appsdir}/%{appid}.desktop -t %{buildroot}%{_appsdir}
install -Dm644 data%{_datadir}/mime/packages/%{name}.xml -t %{buildroot}%{_datadir}/mime/packages
install -Dm644 data%{_datadir}/%{name}/collections_data.json -t %{buildroot}%{_datadir}/%{name}
install -Dm644 data%{_hicolordir}/64x64/apps/%{appid}.svg -t %{buildroot}%{_scalableiconsdir}

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%license data%{_defaultlicensedir}/%{name}/LICENSE
%{python3_sitelib}/%{name}/
%{_bindir}/%{name}
%{_appsdir}/%{appid}.desktop
%{_datadir}/%{name}/collections_data.json
%{_scalableiconsdir}/%{appid}.svg
%{_datadir}/mime/packages/%{name}.xml
