%global submodule_app_modules_zotero_libreoffice_integration 2e78b1010ad49b4dde70ec9f0094b34a7b6f8965
%global submodule_chrome_content_zotero_locale_csl           1d8cae8dcf374f0afc637d4b2085ccba99efde97
%global submodule_chrome_content_zotero_xpcom_translate      c7d9c18facb341d10505295e8c0fb662871dbe77
%global submodule_chrome_content_zotero_xpcom_utilities      0cb70fd48b6849cf23ddab866b5c2bd315bc274a
%global submodule_document_worker                            a8bab24c82a41435f125a17a4865951b74518117
%global submodule_note_editor                                a17b7c5fdb78309fc5ffa2408f148cbe7cfdff8e
%global submodule_reader                                     bd8fdb86dc88fbce38fc4496195f0b67a6643470
%global submodule_resource_SingleFile                        0bca0227851348ef9bbaec780e88deb32b1cc03d
%global submodule_resource_schema_global                     d090a8bb9967e135e8c2951002abd13a14275ca8
%global submodule_styles                                     33d297e0d75c790f64b9e9efa3de9b2bb62119d8
%global submodule_translators                                3c096d46a0716fd7ec2a243d9eee275f9cae7d08

%global debug_package %{nil}
%global appid org.zotero.Zotero
%global spdx_url https://raw.githubusercontent.com/spdx/license-list-data/v3.29.0/text
%global bundledir %{_libdir}/zotero

%ifarch x86_64
%global zotero_arch x64
%elifarch aarch64
%global zotero_arch arm64
%endif

Name:           zotero
Version:        11.0.0
Release:        1%{?dist}
Summary:        Collect, organize, cite, and share your research sources
URL:            https://www.zotero.org/
# translators are mostly AGPL, but 29 are GPL and Intellixir.js is Apache-2.0.
# styles and CSL locales are CC-BY-SA-3.0. the prebuilt reader bundles pdf.js
# (Apache-2.0 plus BSD, MIT, OFL and CC0 bits for its fonts, cmaps and wasm), epub.js (BSD-2-Clause)
# and pako (MIT AND Zlib). MPL-2.0 is the Firefox runtime the build downloads
License:        AGPL-3.0-or-later AND GPL-3.0-or-later AND GPL-2.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT AND Zlib AND OFL-1.1 AND CC0-1.0 AND CC-BY-SA-3.0 AND MPL-2.0
ExclusiveArch:  x86_64 aarch64

Source0:        https://github.com/zotero/zotero/archive/%{version}/zotero-%{version}.tar.gz
Source1:        %{appid}.metainfo.xml
Source2:        policies.json

Source3:   https://github.com/zotero/zotero-libreoffice-integration/archive/%{submodule_app_modules_zotero_libreoffice_integration}.tar.gz
Source4:   https://github.com/citation-style-language/locales/archive/%{submodule_chrome_content_zotero_locale_csl}.tar.gz
Source5:   https://github.com/zotero/translate/archive/%{submodule_chrome_content_zotero_xpcom_translate}.tar.gz
Source6:   https://github.com/zotero/utilities/archive/%{submodule_chrome_content_zotero_xpcom_utilities}.tar.gz
Source7:   https://github.com/zotero/document-worker/archive/%{submodule_document_worker}.tar.gz
Source8:   https://github.com/zotero/note-editor/archive/%{submodule_note_editor}.tar.gz
Source9:   https://github.com/zotero/reader/archive/%{submodule_reader}.tar.gz
Source10:  https://github.com/gildas-lormeau/SingleFile/archive/%{submodule_resource_SingleFile}.tar.gz
Source11:  https://github.com/zotero/zotero-schema/archive/%{submodule_resource_schema_global}.tar.gz
Source12:  https://github.com/zotero/bundled-styles/archive/%{submodule_styles}.tar.gz
Source13:  https://github.com/zotero/translators/archive/%{submodule_translators}.tar.gz

Source14:  %{spdx_url}/GPL-3.0-or-later.txt
Source15:  %{spdx_url}/GPL-2.0-or-later.txt
Source16:  %{spdx_url}/CC-BY-SA-3.0.txt
Source17:  https://raw.githubusercontent.com/futurepress/epub.js/v0.3.93/license#/epub.js-LICENSE

BuildRequires:  nodejs >= 18
BuildRequires:  nodejs-npm
BuildRequires:  nodejs-packaging
BuildRequires:  desktop-file-utils
BuildRequires:  appstream
BuildRequires:  terra-appstream-rpm-macros
BuildRequires:  terra-desktop-file-rpm-macros
BuildRequires:  terra-npm-rpm-macros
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
%autosetup -n zotero-%{version}
%submodule_setup app/modules/zotero-libreoffice-integration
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

# updates are off via policies.json, so skip Zotero's prebuilt updater and the LFS file it comes from
sed -i '/check_lfs_file "$CALLDIR\/linux\/updater.tar.xz"/,/chmod 755 "$APPDIR\/updater"/d' app/build.sh
! grep -q 'linux/updater.tar.xz' app/build.sh

# the build asks git for commit hashes, but there's no checkout here.
# the module hashes have to be the real ones bc they pick which prebuilt zip gets downloaded
sed -i 's|^hash=$(git -C "$ROOT_DIR" rev-parse --short HEAD)$|hash=terra|' app/scripts/dir_build
grep -q '^hash=terra$' app/scripts/dir_build
sed -i "s|await exec('git rev-parse HEAD', { cwd: modulePath })|({ stdout: '%{submodule_reader}' })|" js-build/reader.js
sed -i "s|await exec('git rev-parse HEAD', { cwd: modulePath })|({ stdout: '%{submodule_note_editor}' })|" js-build/note-editor.js
sed -i "s|await exec('git rev-parse HEAD', { cwd: modulePath })|({ stdout: '%{submodule_document_worker}' })|" js-build/document-worker.js
! grep -rn 'rev-parse' js-build/

# Zotero's own update window doesn't know about policies.json, so it just fails with an empty error.
# hide the menu item, and point the sync and startup error prompts at the package manager instead
sed -i 's|<menuitem id="checkForUpdates"|& hidden="true"|' chrome/content/zotero/zoteroPane.xhtml
grep -q 'id="checkForUpdates" hidden="true"' chrome/content/zotero/zoteroPane.xhtml
sed -i '/^\tthis.openCheckForUpdatesWindow = function ({ modal } = {}) {$/a\
\t\tif (!Services.policies.isAllowed("appUpdate")) {\
\t\t\tServices.prompt.alert(null, Zotero.getString("general.checkForUpdates"),\
\t\t\t\t"Zotero updates are installed through your system package manager.");\
\t\t\treturn;\
\t\t}' chrome/content/zotero/xpcom/zotero.js
grep -q 'isAllowed("appUpdate")' chrome/content/zotero/xpcom/zotero.js

%__npm install --no-audit --no-fund

%build
%__npm run clean-build
app/scripts/dir_build -f -p l -a %{zotero_arch}

%install
install -dm755 %{buildroot}%{bundledir}
cp -a app/staging/Zotero_linux-*/* %{buildroot}%{bundledir}/

sed -i '/^export MOZ_ENABLE_WAYLAND=1$/a export MOZ_APP_REMOTINGNAME=%{appid}' \
    %{buildroot}%{bundledir}/zotero
grep -q MOZ_APP_REMOTINGNAME %{buildroot}%{bundledir}/zotero

install -dm755 %{buildroot}%{_bindir}
ln -sr %{buildroot}%{bundledir}/zotero %{buildroot}%{_bindir}/zotero

install -Dpm644 %{SOURCE2} %{buildroot}%{bundledir}/distribution/policies.json

# the runtime and reader license texts only exist inside the omni.ja archives
mkdir -p licenses omni-licenses
unzip -p %{buildroot}%{bundledir}/omni.ja chrome/toolkit/content/global/license.html > licenses/firefox.html
grep -q 'Mozilla Public License' licenses/firefox.html
unzip -q %{buildroot}%{bundledir}/app/omni.ja 'resource/reader/pdf/LICENSE' 'resource/reader/pdf/web/*/LICENSE*' -d omni-licenses
mv omni-licenses/resource/reader/pdf licenses/pdf.js
install -pm644 %{SOURCE14} licenses/GPL-3.0.txt
install -pm644 %{SOURCE15} licenses/GPL-2.0.txt
install -pm644 %{SOURCE16} licenses/CC-BY-SA-3.0.txt
install -pm644 %{SOURCE17} licenses/epub.js-LICENSE

mv %{buildroot}%{bundledir}/zotero.desktop %{appid}.desktop
%desktop_file_install -k Exec,Icon,StartupWMClass -v zotero,zotero,%{appid} -u %U \
    %{appid}.desktop

for size in 32 64 128; do
    install -Dpm644 %{buildroot}%{bundledir}/icons/icon${size}.png \
        %{buildroot}%{_hicolordir}/${size}x${size}/apps/zotero.png
done

%terra_appstream -o %{SOURCE1}

%check
%desktop_file_validate -f %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%doc README.md CONTRIBUTING.md
%license COPYING licenses/*
%{_bindir}/zotero
%{bundledir}/
%{_appsdir}/%{appid}.desktop
%{_hicolordir}/32x32/apps/zotero.png
%{_hicolordir}/64x64/apps/zotero.png
%{_hicolordir}/128x128/apps/zotero.png
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Mon Dec 21 2026 Cypress Reed <cypress@fyralabs.com>
- switch to tarballs for submodules
- fix desktop file showing incorrect icon
- disable autoupdater

* Thu Sep 17 2026 Cypress Reed <cypress@fyralabs.com>
- initial commit
