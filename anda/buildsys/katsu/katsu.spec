%bcond_with check
%bcond_without lld

# prevent library files from being installed
%global cargo_install_lib 0

Name:           katsu
Version:        0.11.1
Release:        2%{?dist}
Summary:        Vicious image builder
Packager:       madonuko <mado@fyralabs.com>

SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND MIT AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT)
URL:            https://github.com/FyraLabs/katsu
Source0:		    %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:   terra_cargo
Requires:		xorriso dracut limine grub2 systemd-devel squashfs-tools parted gdisk
Requires:		dracut-live dracut-config-rescue grub2-tools-extra dracut-squash
BuildRequires:	cargo cargo-rpm-macros pkgconfig(libudev) clang-devel pkgconfig(openssl)

%description
Katsu is a tool for building bootable images from RPM based systems.
It is an alternative to Lennart Poettering's mkosi tool, designed to be robust,
fast, and easy to use while still providing many output formats.

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/katsu

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 0.11.1-2
- Switch to terra_cargo BuildSystem

* Mon Aug 19 2024 madonuko <mado@fyralabs.com> - 0.7.1-2
- Rewrite spec with rust2rpm
