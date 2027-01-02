%global commit 7bc64cb5db32fba0ab1e6f9879c430a73b80befa
%global commit_date 20261208
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global ver 2.0.0.0

%global appid org.leksah.Leksah
%global appstream_component desktop-application

%global cabal_targets leksah:exes

%global submodule_vendor_reflex_dom 6cc7db71ebf11c96230b191562156578f4265303
%global submodule_vendor_ffcabal ad54e7188587423e60d34b76334b526f5e36deed

Name:           leksah
Version:        %{ver}^%{commit_date}git.%{shortcommit}
Release:        2%{?dist}
Summary:        Haskell IDE written in Haskell
SourceLicense:  Apache-2.0
License:        %{sourcelicense} AND BSD-2-Clause AND BSD-3-Clause AND (BSD-3-Clause AND MIT AND ISC) AND ISC AND LGPL-2.1-only AND LicenseRef-LGPL AND LicenseRef-PublicDomain AND MIT
URL:            https://leksah.github.io
Source0:        https://github.com/leksah/leksah/archive/%{commit}/leksah-%{commit}.tar.gz
Source1:        %{appid}.metainfo.xml
Source2:        cabal.project.freeze
Source3:        https://github.com/ghcjs/reflex-dom/archive/%{submodule_vendor_reflex_dom}/reflex-dom-%{submodule_vendor_reflex_dom}.tar.gz
Source4:        https://github.com/leksah/ffcabal/archive/%{submodule_vendor_ffcabal}/ffcabal-%{submodule_vendor_ffcabal}.tar.gz
# newer GTK made the file dialog finish functions non-nullable
Patch0:         gtk-4.24-file-dialog.patch

BuildRequires:  desktop-file-utils
BuildRequires:  terra-appstream-rpm-macros
BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  terra-desktop-file-rpm-macros
BuildRequires:  %{cabal_buildrequires}
BuildRequires:  pkgconfig(atk)
BuildRequires:  pkgconfig(cairo-gobject)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gmodule-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(graphene-gobject-1.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(harfbuzz-gobject)
BuildRequires:  pkgconfig(javascriptcoregtk-6.0)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(webkitgtk-6.0)
BuildRequires:  pkgconfig(zlib)

BuildSystem:    terra_cabal

Requires:       hicolor-icon-theme
Requires:       tmux
Recommends:     cabal-install
Recommends:     ghc
Recommends:     git-core

Provides:       bundled(ghc-lsp-types-client) = 0.1.0.0
Provides:       bundled(js-codemirror) = 6
Provides:       bundled(js-monaco-editor)
Provides:       bundled(js-xterm)
Provides:       bundled(hasklig-fonts)

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
A fast, hackable development environment written in Haskell. The UI is a
reflex-dom program hosted in a native GTK4/WebKitGTK window, and it can also
serve itself to a browser. It has deep Haskell tooling (cabal workspaces,
haskell-language-server, GHCi debugging), multi-language LSP support,
tmux-backed terminals and built-in git panes.

%prep
%autosetup -C -p1
%submodule_setup vendor/reflex-dom
%submodule_setup vendor/ffcabal
for commit in %{submodule_vendor_reflex_dom} %{submodule_vendor_ffcabal}; do
  grep -q "tag: $commit" cabal.project || { echo "error: upstream's cabal.project doesn't use $commit anymore, update the vendored repos" >&2; exit 1; }
done
awk '/^source-repository-package/ { skip = 1; next } skip && /^[ \t]/ { next } { skip = 0; print }' cabal.project > cabal.project.vendored
cat >> cabal.project.vendored <<'EOF'

packages:
  vendor/reflex-dom/reflex-dom-core/
  vendor/ffcabal/
EOF
mv cabal.project.vendored cabal.project
%cabal_prep_online -f %{SOURCE2}
%cabal_license_preamble_online

%install -a
%cabal_license_online > LICENSE.dependencies
cd leksah

# the web assets aren't cabal data-files, leksah looks for them in <bindir>/../share/leksah
install -d %{buildroot}%{_datadir}/%{name}
cp -r cm6 monaco xterm fonts pics %{buildroot}%{_datadir}/%{name}/
rm -rf %{buildroot}%{_datadir}/%{name}/{cm6,monaco}/{src,package.json,.gitignore}

# the GTK app id is org.leksah.Leksah, the desktop file has to match it or Wayland shells can't find the icon
cp linux/applications/%{name}.desktop %{appid}.desktop
%desktop_file_install %{appid}.desktop
install -Dpm644 linux/applications/%{name}.xml %{buildroot}%{_datadir}/mime/packages/%{name}.xml
install -Dpm644 linux/icons/hicolor/48x48/apps/%{name}.png %{buildroot}%{_hicolordir}/48x48/apps/%{name}.png
%terra_appstream -o %{S:1}

%check -a
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%license LICENSE leksah/LICENSE LICENSE.dependencies
%doc Readme.md CHANGELOG.md
%{_bindir}/%{name}
%{_bindir}/%{name}-cmd
%{_bindir}/%{name}-warp
%{_datadir}/%{name}/
%{_appsdir}/%{appid}.desktop
%{_datadir}/mime/packages/%{name}.xml
%{_hicolordir}/48x48/apps/%{name}.png
%{_metainfodir}/%{appid}.metainfo.xml


%changelog
* Wed Nov 18 2026 Cypress Reed <cypress@fyralabs.com>
- initial package
