Name:           terra-rpm-macros
Version:        0.4.19
Release:        1%{?dist}
Summary:        Terra-specific RPM macros
License:        GPL-3.0-or-later
URL:            https://github.com/terrapkg/terra-rpm-macros
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Requires:       git-core
# CANNOT use %%{evr} because that macro is provided by this package.
Requires:       terra-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      fyra-srpm-macros < 0.1.1-1
Provides:       fyra-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      anda-srpm-macros < 0.4.19-2
Provides:       anda-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Suggests:       lld
BuildArch:      noarch

Packager:       Terra Packaging Team <terra@fyralabs.com>

%description
%{summary}.

%package -n     terra-srpm-macros
Summary:        Terra-specific SRPM macros
# The circular dependency is needed because the rpm-macros package contains the license, but should never fail as these are built from the same spec.
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-srpm-macros
Terra-specific SRPM macros.

%package -n     terra-appstream-rpm-macros
Summary:        Terra-specific RPM macros for creating or modifying appstream files
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-appstream-helper

%description -n terra-appstream-rpm-macros
Terra-specific RPM macros for creating or modifying appstream matainfo.

%package -n     terra-assembly-rpm-macros
Summary:        Terra-specific RPM macros for building Assembly packages
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       terra-asm-rpm-macros
Requires:       (fasm or nasm or yasm)
# Default to yasm as it is in Fedora and is meant to be compatible with projects intended to be built with any assembler.
Recommends:     yasm

%description -n terra-assembly-rpm-macros
Terra-specific RPM macros for building Assembly packages.

%package -n     terra-cabal-rpm-macros
Summary:        Terra-specific RPM macros for building packages with Cabal
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cabal-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       ghc-rpm-macros
Requires:       cabal-install
Requires:       tavro
Supplements:    (%{name} and ghc-rpm-macros)

%description -n terra-cabal-rpm-macros
Terra-specific RPM macros for building packages with Cabal.

%package -n     terra-cabal-srpm-macros
Summary:        Terra-specific SRPM macros for building packages with Cabal
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       ghc-srpm-macros

%description -n terra-cabal-srpm-macros
Terra-specific SRPM macros for building packages with Cabal.

%package -n     terra-caching-rpm-macros
Summary:        Terra-specific RPM macros for using sccache in builds
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cargo-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-sccache

%description -n terra-caching-rpm-macros
Terra-specific RPM macros for using sccache in builds.

%package -n     terra-cargo-rpm-macros
Summary:        Terra-specific RPM macros for building packages with Cargo
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cargo-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       cargo-rpm-macros
Requires:       cargo4rpm
# Depend on any Clang version
Requires:       clang(major)
Requires:       grep
Requires:       lld
Requires:       sed
Requires:       toml-cli
# Default to Fedora's current default Clang
Recommends:     clang
# Suggest but don't hard require Rustup.
Suggests:       rustup
Supplements:    (%{name} and cargo-rpm-macros)

%description -n terra-cargo-rpm-macros
Terra-specific RPM macros for building packages with Cargo.

%package -n     terra-cargo-srpm-macros
Summary:        Terra-specific SRPM macros for building packages with Cargo
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       rust-srpm-macros

%description -n terra-cargo-srpm-macros
Terra-specific SRPM macros for building packages with Cargo.

%package -n     terra-desktop-file-rpm-macros
Summary:        Terra-specific RPM macros for working with desktop files
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       desktop-file-utils
Supplements:    (%{name} and desktop-file-utils)

%description -n terra-desktop-file-rpm-macros
Terra-specific RPM macros for working with desktop files.

%package -n     terra-go-task-rpm-macros
Summary:        Terra-specific RPM macros for projects which use go-task
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       go-task

%description -n terra-go-task-rpm-macros
Terra-specific RPM macros for projects which use go-task.

%package -n     terra-holyc-rpm-macros
Summary:        Terra-specific RPM macros for projects written in HolyC
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       holyc

%description -n terra-holyc-rpm-macros
Terra-specific RPM macros for projects written in HolyC.

%package -n     terra-kf6-rpm-macros
Summary:        Terra-specific RPM macros for KF6 projects
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       kf6-rpm-macros
Supplements:    (%{name} and kf6-rpm-macros)

%description -n terra-kf6-rpm-macros
Terra-specific RPM macros for KF6 projects.

%package -n     terra-nim-rpm-macros
Summary:        Terra-specific RPM macros for building projects written in Nim
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-nim-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       (nim or nim-nightly)
Requires:       nimble
# Default to stable Nim
Recommends:     nim

%description -n terra-nim-rpm-macros
Terra-specific RPM macros for building projects written in Nim.

%package -n     terra-nim-srpm-macros
Summary:        Terra-specific SRPM macros for building projects written in Nim
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-nim-srpm-macros
Terra-specific SRPM macros for building projects written in Nim.

%package -n     terra-zig-rpm-macros
Summary:        Terra-specific RPM macros for building projects written in Zig
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
# Cursed but allows these macros to be paired with any other version of Zig and Zig macros.
Requires:       /usr/bin/zig
Requires:       rpm_macro(zig_build)
# Default to Fedora's default Zig and default Zig macros.
Recommends:     zig
Recommends:     zig-rpm-macros
Supplements:    (%{name} and zig-rpm-macros)
Supplements:    (%{name} and zig0.15-rpm-macros)
Supplements:    (%{name} and zig0.16-rpm-macros)

%description -n terra-zig-rpm-macros
Terra-specific RPM macros for building projects written in Zig.

# JavaScript macros grouped together below here because they are heavily related.

%package -n     terra-npm-rpm-macros
Summary:        Terra-specific RPM macros for using NPM
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       /usr/bin/node
Requires:       /usr/bin/npm
# Default to Fedora's default Node.js.
Recommends:     nodejs
Recommends:     nodejs-npm

%description -n terra-npm-rpm-macros
Terra-specific RPM macros for using NPM.
Also used for building webapps with NPM.
All other Terra JavaScript packages will require these macros.

%package -n     terra-bun-rpm-macros
Summary:        Terra-specific RPM macros for using Bun
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
# Must be updated if Bun is built from source.
Requires:       bun-bin

%description -n terra-bun-rpm-macros
Terra-specific macros for using Bun.
Also used for building webapps with Bun.

%package -n     terra-deno-rpm-macros
Summary:        Terra-specific RPM macros for using Deno
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       deno

%description -n terra-deno-rpm-macros
Terra-specific macros for using Deno.
Also used for building webapps with Deno.

%package -n     terra-pnpm-rpm-macros
Summary:        Terra-specific RPM macros for using PNPM
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       /usr/bin/pnpm

%description -n terra-pnpm-rpm-macros
Terra-specific macros for using PNPM.
Also used for building webapps with PNPM.

%package -n     terra-yarn-rpm-macros
Summary:        Terra-specific RPM macros for using Yarn
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       (yarnpkg or yarnpkg-berry)
# Default to yarnpkg.
Recommends:     yarnpkg

%description -n terra-yarn-rpm-macros
Terra-specific macros for using Yarn.
Also used for building webapps with Yarn.

%package -n     terra-electron-rpm-macros
Summary:        Terra-specific RPM macros for packaging Electron applications
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-electron-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-desktop-file-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-webapp-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-electron-rpm-macros
Terra-specific RPM macros for packaging Electron applications.

%package -n     terra-electron-srpm-macros
Summary:        Terra-specific SRPM macros for packaging Electron applications
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-electron-srpm-macros
Terra-specific SRPM macros for packaging Electron applications.

%package -n     terra-wails-rpm-macros
Summary:        Terra-specific RPM macros for packaging projects with Wails
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-wails-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-webapp-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
# Requires:     (wails or wails3)
# Default to stable Wails.
# Recommends:   wails

%description -n terra-wails-rpm-macros
Terra-specific RPM macros for packaging projects with Wails.

%package -n     terra-wails-srpm-macros
Summary:        Terra-specific SRPM macros for packaging projects with Wails
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-wails-srpm-macros
Terra-specific SRPM macros for packaging projects with Wails.

%package -n     terra-webapp-rpm-macros
Summary:        Terra-specific common RPM macros for building webapps
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-webapp-rpm-macros
Terra-specific common RPM macros for building webapps.

%package -n     terra-tauri-rpm-macros
Summary:        Terra-specific RPM macros for building applications with Tauri
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cargo-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-webapp-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-tauri-rpm-macros
Terra-specific RPM macros for building applications with Tauri.

%package -n     terra-tauri-srpm-macros
Summary:        Terra-specific SRPM macros for building applications with Tauri
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cargo-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-tauri-srpm-macros
Terra-specific SRPM macros for building applications with Tauri.

%package -n     terra-nodejs-rpm-macros
Summary:        Terra-specific RPM macros for packaging JavaScript modules
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-npm-rpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       nodejs-packaging
Requires:       /usr/bin/node
Requires:       /usr/bin/npm
# Default to Fedora's default Node.js.
Recommends:     nodejs
Recommends:     nodejs-npm
# Suggest but don't hard require NVM.
Suggests:       nvm
Supplements:    (%{name} and nodejs-packaging)
Provides:       terra-nodejs-packaging

%description -n terra-nodejs-rpm-macros
Terra-specific RPM macros for packaging JavaScript modules.

# End JavaScript macros packages.

%package -n     terra-srpm-macros-all
Summary:        A metapackage that pulls in all Terra SRPM macros
Requires:       terra-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-cargo-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-nim-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-electron-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-wails-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-tauri-srpm-macros = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n terra-srpm-macros-all
A metapackage that pulls in all Terra SRPM macros for build environments.

%package -n     terra-gui-packaging
Summary:        Macros and tools useful for packaging GUI applications
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       terra-appstream-helper
Requires:       terra-appstream-rpm-macros
Requires:       terra-desktop-file-rpm-macros

%description -n terra-gui-packaging
A metapackage that pulls in macros and tools useful for packaging most GUI applications.

%prep
%autosetup

%build

%install
for file in ./macros.* ./javascript-macros/macros.*; do
    install $file -Dpm644 -t %{buildroot}%{_rpmmacrodir}
done
install -Dpm755 *.sh -t %{buildroot}%{_libexecdir}/terra-srpm-macros

%files
%doc README.md
%license LICENSE
%{_rpmmacrodir}/macros.terra

%files -n terra-srpm-macros
%attr(0755, root, root) %{_libexecdir}/terra-srpm-macros/*.sh
%{_rpmmacrodir}/macros.terra-srpm

%files -n terra-assembly-rpm-macros
%{_rpmmacrodir}/macros.asm

%files -n terra-appstream-rpm-macros
%{_rpmmacrodir}/macros.terra-appstream

%files -n terra-cabal-rpm-macros
%{_rpmmacrodir}/macros.cabal
%{_rpmmacrodir}/macros.cabal-buildsys

%files -n terra-cabal-srpm-macros
%{_rpmmacrodir}/macros.aaa-cabal-srpm

%files -n terra-caching-rpm-macros
%{_rpmmacrodir}/macros.caching

%files -n terra-cargo-rpm-macros
%{_rpmmacrodir}/macros.cargo_extra
%{_rpmmacrodir}/macros.cargo_extra-buildsys

%files -n terra-cargo-srpm-macros
%{_rpmmacrodir}/macros.aaa-cargo_extra-srpm
%{_rpmmacrodir}/macros.cargo_extra-srpm

%files -n terra-desktop-file-rpm-macros
%{_rpmmacrodir}/macros.desktop-files

%files -n terra-go-task-rpm-macros
%{_rpmmacrodir}/macros.go-task

%files -n terra-holyc-rpm-macros
%{_rpmmacrodir}/macros.holyc

%files -n terra-kf6-rpm-macros
%{_rpmmacrodir}/macros.kf6_extra

%files -n terra-nim-rpm-macros
%{_rpmmacrodir}/macros.nim_extra
%{_rpmmacrodir}/macros.nimble-buildsys

%files -n terra-nim-srpm-macros
%{_rpmmacrodir}/macros.aaa-nimble-srpm

%files -n terra-zig-rpm-macros
%{_rpmmacrodir}/macros.zig_extra

# Start JS macros files.

%files -n terra-npm-rpm-macros
%{_rpmmacrodir}/macros.npm

%files -n terra-bun-rpm-macros
%{_rpmmacrodir}/macros.bun

%files -n terra-deno-rpm-macros
%{_rpmmacrodir}/macros.deno

%files -n terra-pnpm-rpm-macros
%{_rpmmacrodir}/macros.pnpm

%files -n terra-yarn-rpm-macros
%{_rpmmacrodir}/macros.yarn

%files -n terra-electron-rpm-macros
%{_rpmmacrodir}/macros.electron

%files -n terra-electron-srpm-macros
%{_rpmmacrodir}/macros.electron-srpm

%files -n terra-wails-rpm-macros
%{_rpmmacrodir}/macros.wails

%files -n terra-wails-srpm-macros
%{_rpmmacrodir}/macros.wails-srpm

%files -n terra-webapp-rpm-macros
%{_rpmmacrodir}/macros.webapps

%files -n terra-tauri-rpm-macros
%{_rpmmacrodir}/macros.tauri

%files -n terra-tauri-srpm-macros
%{_rpmmacrodir}/macros.aaa-tauri-srpm
%{_rpmmacrodir}/macros.tauri-srpm

%files -n terra-nodejs-rpm-macros
%{_rpmmacrodir}/macros.nodejs_extra

# End JS macros files.

%files -n terra-srpm-macros-all
# Empty for package creation.

%files -n terra-gui-packaging
# Empty for package creation.

%changelog
* Mon Dec 07 2026 Cypress Reed <cypress@fyralabs.com> - 0.4.17-1
- add macros.cabal

* Tue Oct 20 2026 Owen Zimmerman <owen@fyralabs.com> - 0.3.27-1
- Add macros.terra-buildsys file

* Wed Aug 14 2024 madonuko <mado@fyralabs.com> - 0.1.7-2
- Move sources outside of packages repo

* Wed Mar 13 2024 madonuko <mado@fyralabs.com> - 0.1.6-1
- Add nim_c, nim_tflags and nim_lflags

* Thu Aug 3 2023 madonuko <mado@fyralabs.com> - 0.1.4-1
- Add go_build_online and go_prep_online

* Mon Sep 26 2022 Cappy Ishihara <cappy@cappuchino.xyz> - 0.1.1-1
- Initial Build
