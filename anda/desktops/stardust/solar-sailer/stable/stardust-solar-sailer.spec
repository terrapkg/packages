# Exclude input files from mangling
%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

Name:           stardust-xr-solar-sailer
Version:        0.52.0
Release:        2%{?dist}
Summary:        Glide through space! This play space mover allows you to fly by dragging the space with momentum!
URL:            https://github.com/StardustXR/solar-sailer
Source0:        %url/archive/refs/tags/%version.tar.gz
SourceLicense:  MIT
License:        %{SourceLicense} AND (MIT OR Apache-2.0) AND Unicode-3.0 AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND BSD-3-Clause AND (MIT AND BSD-3-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT)
BuildRequires:  cargo anda-srpm-macros cargo-rpm-macros python3-devel

Provides:       solar-sailer stardust-solar-sailer
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%summary

%prep
%autosetup -n solar-sailer-%version
%cargo_prep_online

%build
export STARDUST_RES_PREFIXES=%_datadir
%cargo_build

%install
export STARDUST_RES_PREFIXES=%_datadir
%cargo_install
install -Dm644 data/org.stardustxr.SolarSailer.desktop -t %buildroot%_datadir/applications/
install -Dm644 data/org.stardustxr.SolarSailer.metainfo.xml -t %buildroot%_metainfodir/
install -Dm644 data/org.stardustxr.SolarSailer/* -t %buildroot%_datadir/org.stardustxr.SolarSailer/
%{cargo_license_online} > LICENSE.dependencies

%files
%doc README.md
%license LICENSE
%license LICENSE.dependencies
%_bindir/solar-sailer
%_datadir/org.stardustxr.SolarSailer/
%_datadir/applications/org.stardustxr.SolarSailer.desktop
%_metainfodir/org.stardustxr.SolarSailer.metainfo.xml

%changelog
* Sat Jan 03 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
