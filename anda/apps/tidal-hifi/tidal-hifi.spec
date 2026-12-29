%global debug_package %{nil}

Name:           tidal-hifi
Version:        9.1.0
Release:        1%{?dist}
Summary:        The web version of Tidal running in electron with hifi support thanks to widevine
%electronmeta
License:        MIT AND %electron_license
URL:            https://github.com/Mastermindzh/tidal-hifi
Source0:        %url/archive/refs/tags/%version.tar.gz
Packager:       madonuko <mado@fyralabs.com>

BuildRequires:  nodejs-packaging
BuildRequires:  terra-desktop-files-rpm-macros
BuildRequires:  terra-electron-rpm-macros

%description
The web version of TIDAL running in electron with Hi-Fi (High & Max) support thanks to widevine.

%prep
%autosetup

%build
%npm_build -r compile -BC ./build/electron-builder.base.yml

%install
%electron_install -I build/icons
%desktop_file_install -u %U packaging/aur/%{name}.desktop
# The desktop-file macros cannot parse a multiword Exec value containing flags.
sed -i 's|%%U$|--disable-dev-shm-usage %%U|' %{buildroot}%{_appsdir}/%{name}.desktop


# Do not ship an absolute symlink from /usr/bin.
rm -f %{buildroot}%{_bindir}/%{name}
ln -s ../%{_lib}/%{name}/%{name} %{buildroot}%{_bindir}/%{name}

%check
%desktop_file_validate -f %{buildroot}%{_appsdir}/%{name}.desktop

%files
%doc README.md
%license LICENSE
%{_appsdir}/%{name}.desktop
%{_bindir}/%{name}
%{_hicolordir}/*x*/apps/%{name}.png
%{_libdir}/%{name}

%changelog
* Sun Aug 30 2026 ammix <maxim@ammix.dev>
- Add icons

* Sun Aug 30 2026 ammix <maxim@ammix.dev>
- Add desktop file

* Mon Aug 17 2026 madonuko <mado@fyralabs.com>
- Initial package
