%global commit 88b7b2fe29807e07405e8960e393096bc231d514
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commit_date 20261213
%global ver 2.3.2^
%global base_name goofcord
%global git_name GoofCord
%global appid io.github.milkshiift.GoofCord

Name:          %{base_name}-nightly
Version:       %{ver}%{commit_date}.git.%{shortcommit}
Release:       1%{?dist}
License:       OSL-3.0
Summary:       A privacy-minded Legcord fork.
Group:         Applications/Internet
URL:           https://github.com/Milkshiift/%{git_name}
Source0:       %{url}/archive/%{commit}/%{git_name}-%{commit}.tar.gz
BuildRequires: bun-bin
BuildRequires: terra-bun-rpm-macros
BuildRequires: terra-desktop-files-rpm-macros
BuildRequires: terra-electron-rpm-macros
Packager:      Gilver E. <roachy@fyralabs.com>

%electronmeta -D

%description
A highly configurable and privacy minded Discord client.

%prep
%autosetup -n %{git_name}-%{commit}
%ifarch %{arm64} armv7l armv7hl armv7hnl
sed -i '/\"x64\",/d' electron-builder.ts
%endif

sed -i 's|<name>GoofCord</name>|<name>GoofCord Nightly</name>|g;s|<id>%{appid}</id>|<id>%{appid}-Nightly</id>|g' assetsDev/io.github.milkshiift.GoofCord.metainfo.xml

%bun_prep

%build
%bun_build

%install
%electron_install -d %{base_name} -s %{base_name} -b %{base_name} -i %{base_name} -D -O -U %U -E UseOzonePlatform,WaylandWindowDecorations -I -i %{base_name}
install -Dm644 assetsDev/%{appid}.metainfo.xml %{buildroot}%{_metainfodir}/%{appid}-Nightly.metainfo.xml

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%doc README.md
%license LICENSE
%{_bindir}/%{base_name}
%{_appsdir}/%{appid}.desktop
%{_libdir}/%{base_name}/
%{_metainfodir}/%{appid}-Nightly.metainfo.xml
%{_hicolordir}/16x16/apps/%{base_name}.png
%{_hicolordir}/24x24/apps/%{base_name}.png
%{_hicolordir}/32x32/apps/%{base_name}.png
%{_hicolordir}/48x48/apps/%{base_name}.png
%{_hicolordir}/64x64/apps/%{base_name}.png
%{_hicolordir}/128x128/apps/%{base_name}.png
%{_hicolordir}/256x256/apps/%{base_name}.png
%{_hicolordir}/512x512/apps/%{base_name}.png

%changelog
* Sat Jun 28 2025 Gilver E. <rockgrub@disroot.org> - 1.10.1^20250615.git.3f5eda1
- Initial package
