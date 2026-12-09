Name:		jadx
Version:	1.5.7
Release:	1%?dist
Summary:	A Dex to Java decompiler
URL:		https://github.com/skylot/jadx
Source0:	https://github.com/skylot/jadx/archive/refs/tags/v%{version}.tar.gz
License:	Apache-2.0
BuildRequires:	java-25-openjdk-devel
BuildRequires:	terra-appstream-helper
Requires:	java-25-openjdk
ExclusiveArch:	x86_64 aarch64
Packager:	Arrow <heyaitsarrow@icloud.com>

%description
Command-line and GUI tools for producing Java source code from Android Dex and APK files

%prep
%autosetup -n jadx-%{version}

%build
echo "Building app..."
JADX_VERSION=%{version} ./gradlew dist
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd #Yes I spammed the fuck outta this command. I want to see it clearly lmfao
echo "Done! :D"

%install
pwd
pwd
pwd
pwd
pwd
pwd
pwd
pwd
echo "For: $(pwd)"
ls -al
ls
ls # For good measure...
echo "Copying over files..."
install -Dpm755 build/jadx/bin/jadx -t %{buildroot}%{_datadir}/java/%{name}/bin
install -Dpm755 build/jadx/bin/jadx-gui -t %{buildroot}%{_datadir}/java/%{name}/bin
install -Dpm644 build/jadx/lib/jadx-%{version}-all.jar %{buildroot}%{_datadir}/java/%{name}/lib
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/jadx.svg
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-16px.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-32px.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-48px.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/jadx.png
mkdir -p %{buildroot}%{_bindir}
ln -s %{_datadir}/java/%{name}/bin/jadx %{buildroot}%{_bindir}/jadx
ln -s %{_datadir}/java/%{name}/bin/jadx-gui %{buildroot}%{_bindir}/jadx-gui
echo "Done! :D"
%desktop_file_install contrib/%{name}-gui.desktop

%files
%license build/jadx/LICENSE
%doc build/jadx/README.md
%{_bindir}/jadx
%{_bindir}/jadx-gui
%{_datadir}/java/%{name}/bin/jadx
%{_datadir}/java/%{name}/bin/jadx-gui
%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar
%{_appsdir}/jadx-gui.desktop
%{_datadir}/icons/hicolor/scalable/apps/jadx.svg
%{_datadir}/icons/hicolor/16x16/apps/jadx.png
%{_datadir}/icons/hicolor/32x32/apps/jadx.png
%{_datadir}/icons/hicolor/48x48/apps/jadx.png

%changelog
* Tue Dec 8 2026 Arrow <heyaitsarrow@icloud.com>
- Initial Package :D
