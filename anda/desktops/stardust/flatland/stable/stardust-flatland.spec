# Exclude input files from mangling
%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

Name:           stardust-xr-flatland
Version:        0.53.0
Release:        1%{?dist}
Epoch:          1
Summary:        Flatland for Stardust XR
URL:            https://github.com/StardustXR/flatland
Source0:        %url/archive/refs/tags/%version.tar.gz
SourceLicense:  MIT
License:        %{SourceLicense} AND (MIT OR Apache-2.0) AND Unicode-3.0 AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND BSD-3-Clause AND GPL-2.0-only AND ISC AND (MIT AND BSD-3-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib
BuildRequires:  cargo cmake
BuildRequires:  terra-cargo-rpm-macros

Provides:       flatland stardust-flatland
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%summary.

%prep
%autosetup -n flatland-%version
%cargo_prep_online

%build
export STARDUST_RES_PREFIXES=%_datadir
%cargo_build

%install
%terra_cargo_install
install -Dm644 data/org.stardustxr.Flatland.desktop -t %buildroot%_datadir/applications/
install -Dm644 data/org.stardustxr.Flatland.metainfo.xml -t %buildroot%_metainfodir/
install -Dm644 data/org.stardustxr.Flatland/* -t %buildroot%_datadir/org.stardustxr.Flatland/
%{cargo_license_online} > LICENSE.dependencies


%files
%_bindir/flatland
%_datadir/org.stardustxr.Flatland/
%_datadir/applications/org.stardustxr.Flatland.desktop
%_metainfodir/org.stardustxr.Flatland.metainfo.xml
%license LICENSE
%license LICENSE.dependencies
%doc README.md

%changelog
* Sat Jan 10 2026 Owen Zimmerman <owen@fyralabs.com>
- Switch to version based

* Sat Sep 7 2024 Owen Zimmerman <owen@fyralabs.com>
- Package StardustXR Flatland
