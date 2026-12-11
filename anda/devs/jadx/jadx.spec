%global		appid com.github.skylot.jadx
%global		debug_package %{nil}
Name:		JADX
Version:	1.5.7
Release:	1%?dist
Summary:	Dex to Java decompiler
URL:		https://github.com/skylot/jadx
Source0:	https://github.com/skylot/jadx/archive/refs/tags/v%{version}.tar.gz
Source1:	%appid.metainfo.xml
License:	Apache-2.0
BuildRequires:	java-25-openjdk-devel
BuildRequires:	terra-appstream-helper
Buildrequires:	desktop-file-utils
BuildRequires:	jq
Requires:	java-25-openjdk
ExclusiveArch:	x86_64 aarch64
Packager:	ArrØw <heyaitsarrow@icloud.com>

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
#echo "Building app..."
JADX_VERSION=%{version} ./gradlew dist
#echo "Patching up launcher files..." # Okay...listen, please. Symlinks just don't bundle in, and I don't wanna deal with post (un)install scripts and cause further issues
sed -i 's|CLASSPATH=\$APP_HOME/lib/|CLASSPATH=%{_datadir}/java/%{name}/lib/|g' build/jadx/bin/jadx
sed -i 's|CLASSPATH=\$APP_HOME/lib/|CLASSPATH=%{_datadir}/java/%{name}/lib/|g' build/jadx/bin/jadx-gui
#echo "Done! :D"

%install
# echo "Copying files..."
install -Dpm755 build/jadx/bin/jadx %{buildroot}%{_bindir}/jadx
install -Dpm755 build/jadx/bin/jadx-gui %{buildroot}%{_bindir}/jadx-gui
install -Dpm644 build/jadx/lib/jadx-%{version}-all.jar %{buildroot}%{_datadir}/java/%{name}/lib/jadx-%{version}-all.jar
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/jadx.svg
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-16px.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-32px.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/jadx.png
install -Dpm644 jadx-gui/src/main/resources/logos/jadx-logo-48px.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/jadx.png
mv contrib/%{name}-gui.desktop contrib/com.github.skylot.jadx.desktop
# ...does renaming even matter here..??
%desktop_file_install contrib/com.github.skylot.jadx.desktop
cp -r %{SOURCE1} contrib/%appid.metainfo.xml # Le AppStream Patching :D
# echo "Generating a valid releases section within the AppStream..."
export minindex=$(curl -fsSL "https://api.github.com/repos/skylot/jadx/releases?per_page=999" -H "Accept: application/vnd.github+json" | jq '[.[].tag_name] | index("%{version}")')
export absoluteindex=$(($(curl -s "https://api.github.com/repos/skylot/jadx/releases?per_page=999" -H "Accept: application/vnd.github+json" | jq -r '.[].tag_name' | wc -l)-1))
export maxindex=0
export xmlreplace=""
if [[ $(($absoluteindex - $minindex)) < 10 ]]; then
    maxindex=${absoluteindex}
else
    maxindex=$((${minindex}+10))
fi
for ((replace = $minindex; replace <= $maxindex; replace++)); do # AppStream <releases> filler
    export ver="$(curl -sSL "https://api.github.com/repos/skylot/jadx/releases?per_page=999" -H "Accept: application/vnd.github+json" | jq -r ".[$replace].tag_name" | head -c-1)"
    export date="$(curl -sSL "https://api.github.com/repos/skylot/jadx/releases?per_page=999" -H "Accept: application/vnd.github+json" | jq -r ".[$replace].published_at" | head -c10)"
    xmlreplace="${xmlreplace}<release version=\"${ver}\" date=\"${date}\"><url type=\"details\">https://github.com/skylot/jadx/releases/tag/${ver}</url></release>"
done
# echo $xmlreplace
jq -Rr --arg from '<!-- REPLACE MEEE, AUTO GEEENNN -->' --arg to "$xmlreplace" 'split($from) | join($to)' contrib/%appid.metainfo.xml # Why is sed regex only now I have to install jq :(
%terra_appstream -o contrib/%appid.metainfo.xml
# echo "Done! :D"

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%appid.desktop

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
* Tue Dec 12 2026 heyaitsarrow <heyaitsarrow@icloud.com>
- Initial Package :P
