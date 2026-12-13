%global appid menulibre.desktop

Name:           menulibre
Version:        menulibre.2.4.0
Release:        1%{?dist}
Summary:        FreeDesktop.org compliant menu editor
License:        GPL-3.0-only
URL:            https://bluesabre.org/projects/menulibre/
Source0:        https://github.com/bluesabre/menulibre/archive/refs/tags/menulibre-%{version}.tar.gz
BuildArch:      noarch

Requires:       gnome-menus
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       python3-gobject
Requires:       python3-psutil
Requires:       xdg-utils
Requires:       gobject-introspection

BuildRequires:  gobject-introspection
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  intltool
BuildRequires:  libappstream-glib

BuildRequires:  gnome-menus
BuildRequires:  gtk3
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  python3-distutils-extra
BuildRequires:  python3-gobject
BuildRequires:  python3-psutil
BuildRequires:  python3-cairo
BuildRequires:  python3-xlib

%py_provides python3-%{name}
%py_provides python3-%{name}_lib

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
MenuLibre is an advanced FreeDesktop.org compliant menu editor.

All fields specified in the FreeDesktop.org Desktop Entry and Menu
specifications are available to quickly update. Additionally, MenuLibre
provides an editor for the launcher actions used by applications such as Unity
and Plank.

Features:

- A beautiful interface powered by the latest version of GTK+.
- Create new launchers, or modify existing ones with complete control over
  common settings and access to advanced settings.
- Add, remove, and adjust desktop actions: powerful shortcuts available used by
  Unity, Xfce, and Pantheon.
- Easily rearrange menu items to suit your needs.


%prep
%autosetup -C

%build
rm uninstall.py

%pyproject_wheel

%install
%pyproject_install

# Remove hashbang line from non-executable library files
for lib in %{buildroot}%{python3_sitelib}/%{name}{,_lib}/*.py; do
	sed '1{\@^#!/usr/bin/python3@d}' $lib > $lib.new &&
	touch -r $lib $lib.new &&
	mv $lib.new $lib
done

desktop-file-install									\
--remove-key="OnlyShowIn"								\
--delete-original										\
--dir=%{buildroot}%{_appsdir}				            \
%{buildroot}/%{_appsdir}/%{name}.desktop

%pyproject_save_files %{name} %{name}_lib
%terra_appstream
%find_lang %{name}

%check
%py3_check_import menulibre menulibre_lib

%files -f %{name}.lang -f %{pyproject_files}
%doc AUTHORS NEWS README.md
%license COPYING
%{_bindir}/%{name}
%{_bindir}/%{name}-menu-validate
%{_appsdir}/%{name}.desktop
%{_hicolordir}/*/apps/%{name}.*
%{_datadir}/pixmaps/%{name}.png
%{_metainfodir}/%{name}.appdata.xml
%{_metainfodir}/%{appid}.metainfo.xml
%{_mandir}/man1/%{name}.1.*
%{_mandir}/man1/%{name}-menu-validate.1.*

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com> - 2.4.0-1
- Port to Terra from Fedora
