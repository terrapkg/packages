%global debug_package %{nil}
%global appid org.zotero.Zotero
%global bundledir %{_libdir}/zotero

%ifarch x86_64
%global zotero_arch x64
%elifarch aarch64
%global zotero_arch arm64
%endif

%global submodule_app_modules_zotero_libreoffice_integration      227551c1644c6cb1156226d4db5d1b293fdb271d
%global submodule_app_modules_zotero_word_for_mac_integration     aca763f6f429b1027a79195fa69ac75d423f2210
%global submodule_app_modules_zotero_word_for_windows_integration d35757038a4bbb323a706ab6dc6b69c1c94c3dc7
%global submodule_chrome_content_zotero_locale_csl                bc0a222b4ca526126faf892c35b2b7b1215c10eb
%global submodule_chrome_content_zotero_xpcom_translate           d08300c2c01a4d6ef325f05cbefc6c138a99f811
%global submodule_chrome_content_zotero_xpcom_utilities           1dd38e27edf81e9d9c4161c957b7efb7f5681ac3
%global submodule_document_worker                                 8fb70af4000873561c82b2f4eb88be190efb9979
%global submodule_note_editor                                     2a79d17545ac078999622670c5e0a2ac63a0bc4a
%global submodule_reader                                          c3d467bfcb9e3a8cacfbbe04c5c7fd1369030a36
%global submodule_resource_SingleFile                             0bca0227851348ef9bbaec780e88deb32b1cc03d
%global submodule_resource_schema_global                          70c3aa98627413d6a30dca955886eafbde085ce9
%global submodule_styles                                          dff7452b247935809c93c993f92ad135ffb1dd91
%global submodule_translators                                     b8ffbf0fae5f4017ecf6250b95072e25ca7f6d5d

Name:           zotero
Version:        10.0.10
Release:        1%{?dist}
Summary:        Collect, organize, cite, and share your research sources
URL:            https://www.zotero.org/
Source0:        https://github.com/zotero/zotero/archive/refs/tags/%{version}.tar.gz
Source1:        %{appid}.metainfo.xml
Source2:        https://github.com/zotero/zotero-libreoffice-integration/archive/%{submodule_app_modules_zotero_libreoffice_integration}.tar.gz
Source3:        https://github.com/zotero/zotero-word-for-mac-integration/archive/%{submodule_app_modules_zotero_word_for_mac_integration}.tar.gz
Source4:        https://github.com/zotero/zotero-word-for-windows-integration/archive/%{submodule_app_modules_zotero_word_for_windows_integration}.tar.gz
Source5:        https://github.com/citation-style-language/locales/archive/%{submodule_chrome_content_zotero_locale_csl}.tar.gz
Source6:        https://github.com/zotero/translate/archive/%{submodule_chrome_content_zotero_xpcom_translate}.tar.gz
Source7:        https://github.com/zotero/utilities/archive/%{submodule_chrome_content_zotero_xpcom_utilities}.tar.gz
Source8:        https://github.com/zotero/document-worker/archive/%{submodule_document_worker}.tar.gz
Source9:        https://github.com/zotero/note-editor/archive/%{submodule_note_editor}.tar.gz
Source10:        https://github.com/zotero/reader/archive/%{submodule_reader}.tar.gz
Source11:       https://github.com/gildas-lormeau/SingleFile/archive/%{submodule_resource_SingleFile}.tar.gz
Source12:       https://github.com/zotero/zotero-schema/archive/%{submodule_resource_schema_global}.tar.gz
Source13:       https://github.com/zotero/bundled-styles/archive/%{submodule_styles}.tar.gz
Source14:       https://github.com/zotero/translators/archive/%{submodule_translators}.tar.gz
License:        AGPL-3.0-or-later
ExclusiveArch:  x86_64 aarch64

Source1:        %{appid}.metainfo.xml

BuildRequires:  nodejs >= 18
BuildRequires:  git-lfs
BuildRequires:  nodejs-npm
BuildRequires:  nodejs-packaging
BuildRequires:  desktop-file-utils
BuildRequires:  appstream
BuildRequires:  terra-appstream-helper
BuildRequires:  appstream
BuildRequires:  openssl
BuildRequires:  python3
BuildRequires:  perl
BuildRequires:  rsync
BuildRequires:  unzip
BuildRequires:  zip
BuildRequires:  xz
BuildRequires:  pkgconfig(openssl)

Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       xdg-utils

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Zotero is a free, easy-to-use tool to help you collect, organize, cite, and
share research sources.

%prep
%autosetup -C
%submodule_setup app/modules/zotero-libreoffice-integration
%submodule_setup app/modules/zotero-word-for-mac-integration
%submodule_setup app/modules/zotero-word-for-windows-integration
%submodule_setup chrome/content/zotero/locale/csl
%submodule_setup chrome/content/zotero/xpcom/translate
%submodule_setup chrome/content/zotero/xpcom/utilities
%submodule_setup document-worker
%submodule_setup note-editor
%submodule_setup reader
%submodule_setup resource/SingleFile
%submodule_setup resource/schema/global
%submodule_setup styles
%submodule_setup translators

%__npm install --no-audit --no-fund

%build
%__npm run clean-build
app/scripts/dir_build -f -p l -a %{zotero_arch}

%install
install -dm755 %{buildroot}%{bundledir}
cp -a app/staging/Zotero_linux-*/* %{buildroot}%{bundledir}/

install -dm755 %{buildroot}%{_bindir}
ln -sr %{buildroot}%{bundledir}/zotero %{buildroot}%{_bindir}/zotero

%desktop_file_install -k Exec,Icon -v zotero,zotero -u %U \
    %{buildroot}%{bundledir}/zotero.desktop
rm %{buildroot}%{bundledir}/zotero.desktop

for size in 32 64 128; do
    install -Dpm644 %{buildroot}%{bundledir}/icons/icon${size}.png \
        %{buildroot}%{_hicolordir}/${size}x${size}/apps/zotero.png
done

%terra_appstream -o %{SOURCE1}

%check
%desktop_file_validate -f %{buildroot}%{_appsdir}/zotero.desktop

%files
%doc README.md CONTRIBUTING.md
%license COPYING
%{_bindir}/zotero
%{bundledir}/
%{_appsdir}/zotero.desktop
%{_hicolordir}/32x32/apps/zotero.png
%{_hicolordir}/64x64/apps/zotero.png
%{_hicolordir}/128x128/apps/zotero.png
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com>
- Switch to submodule sources

* Thu Sep 17 2026 Cypress Reed <cypress@fyralabs.com>
- initial commit
