%global		appid com.github.skylot.jadx
%global		debug_package %{nil}
Name:		jadx
Version:	1.5.7
Release:	1%?dist
Summary:	Dex to Java decompiler
URL:		https://github.com/skylot/jadx
Source0:	https://github.com/skylot/jadx/archive/refs/tags/v%{version}.tar.gz
# Is hardcoding the link to the AppStream metainfo really a good idea..?
Source1:	%appid.metainfo.xml
License:	Apache-2.0
BuildRequires:	java-25-openjdk-devel
BuildRequires:	terra-appstream-helper
Buildrequires:	desktop-file-utils
Requires:	java-25-openjdk
ExclusiveArch:	x86_64 aarch64
Packager:	Arrow <heyaitsarrow@icloud.com>

%description
Command line and GUI tools for producing Java source code from Android Dex and Apk files
* decompile Dalvik bytecode to java classes from APK, dex, aar, aab and zip files
* decode AndroidManifest.xml and other resources from resources.arsc
* deobfuscator included
* view decompiled code with highlighted syntax
* jump to declaration
* find usage
* full text search
* smali debugger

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
echo "Patching up launcher files..." # Okay...listen, please. Symlinks just don't bundle in, and I don't wanna deal with post (un)install scripts and cause further issues
sed -i 's|CLASSPATH=\$\APP_HOME/lib/jadx-v1.5.7-all.jar|CLASSPATH=%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar|g'
sed -i 's|CLASSPATH=\$\APP_HOME/lib/jadx-v1.5.7-all.jar|CLASSPATH=%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar|g'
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
echo "Copying files..."
install -Dpm755 build/jadx/bin/jadx %{buildroot}%{_bindir}/jadx
install -Dpm755 build/jadx/bin/jadx-gui %{buildroot}%{_bindir}/jadx-gui
install -Dpm644 build/jadx/lib/jadx-%{version}-all.jar %{buildroot}%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/jadx.svg
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-16px.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-32px.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-48px.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/jadx.png
#mkdir -p %{buildroot}%{_bindir}
#ln -s %{_datadir}/java/%{name}/bin/jadx %{buildroot}%{_bindir}/jadx
#ln -s %{_datadir}/java/%{name}/bin/jadx-gui %{buildroot}%{_bindir}/jadx-gui
echo "Done! :D"
mv contrib/%{name}-gui.desktop contrib/com.github.skylot.jadx.desktop
# ...does renaming even matter here..??
%desktop_file_install contrib/com.github.skylot.jadx.desktop
%terra_appstream -o %{SOURCE1}
echo "Heyyyyyyyyyyyyyyyy buddyyyy"
ls -al /builddir/build/BUILD/jadx-1.5.7-build/BUILDROOT/usr/share/java/jadx/lib/

%files
%license build/jadx/LICENSE
%doc build/jadx/README.md
%{_bindir}/jadx
%{_bindir}/jadx-gui
%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar
%{_appsdir}/com.github.skylot.jadx.desktop
%{_datadir}/icons/hicolor/scalable/apps/jadx.svg
%{_datadir}/icons/hicolor/16x16/apps/jadx.png
%{_datadir}/icons/hicolor/32x32/apps/jadx.png
%{_datadir}/icons/hicolor/48x48/apps/jadx.png
%{_metainfodir}/%appid.metainfo.xml

%changelog
* Tue Dec 8 2026 Arrow <heyaitsarrow@icloud.com>
- Initial Package :D
