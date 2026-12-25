Name:           tetra
Version:        0.3.1
Release:        1%{?dist}
Summary:        Modular host agent for Ultramarine Server and cloud hosts
SourceLicense:  AGPL-3.0-or-later
License:        %sourcelicense AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND (ISC AND (Apache-2.0 OR ISC)) AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND AGPL-3.0-or-later AND Apache-2.0 AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND Unicode-3.0
URL:            https://github.com/Ultramarine-Linux/tetra
Source0:        https://github.com/Ultramarine-Linux/tetra/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  anda-srpm-macros
BuildRequires:  rust-packaging
BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo4rpm
BuildRequires:  cmake
BuildRequires:  clang-devel
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(pam)
BuildRequires:  ca-certificates
BuildRequires:  systemd-rpm-macros

Requires:       podman
Requires:       systemd

BuildSystem:    terra_cargo

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Tetra is a modular host agent that exposes host-management operations
through a typed command envelope.

%install -a
# Remove the cargo registry and metadata files that get installed when building online
rm -rf %{buildroot}%{_datadir}/cargo/registry
rm -f %{buildroot}%{_prefix}/.crates.toml %{buildroot}%{_prefix}/.crates2.json

install -Dm644 systemd/tetra.service %{buildroot}%{_unitdir}/tetra.service
install -Dm644 systemd/tetra.socket %{buildroot}%{_unitdir}/tetra.socket
install -Dm644 systemd/tetra-setup-code.service %{buildroot}%{_unitdir}/tetra-setup-code.service
install -Dm644 systemd/tetra.sysusers.conf %{buildroot}%{_sysusersdir}/tetra.conf
install -Dm644 systemd/tetra.tmpfiles.conf %{buildroot}%{_tmpfilesdir}/tetra.conf

install -Dm644 pam/ultramarine-dashboard %{buildroot}%{_sysconfdir}/pam.d/ultramarine-dashboard
install -Dm644 pam/tetra-shell %{buildroot}%{_sysconfdir}/pam.d/tetra-shell

install -dm755 %{buildroot}%{_sysconfdir}/tetra
install -dm700 %{buildroot}%{_sharedstatedir}/tetra

%check -a
# The release binary must not contain the development TCP listener.
if %{buildroot}%{_bindir}/tetra agent-ws-serve --help >/dev/null 2>&1; then
    echo "tetra was built with the dev-listener feature" >&2
    exit 1
fi

%post
%systemd_post tetra.socket tetra.service tetra-setup-code.service

%preun
%systemd_preun tetra.socket tetra.service tetra-setup-code.service

%postun
%systemd_postun tetra.socket tetra-setup-code.service
%systemd_postun_with_restart tetra.service

%files
%license LICENSE LICENSE.dependencies
%doc README.md SECURITY.md docs/* examples/tetra.json examples/transport.json
%{_bindir}/tetra
%{_unitdir}/tetra.service
%{_unitdir}/tetra.socket
%{_unitdir}/tetra-setup-code.service
%{_sysusersdir}/tetra.conf
%{_tmpfilesdir}/tetra.conf
%config(noreplace) %{_sysconfdir}/pam.d/ultramarine-dashboard
%config(noreplace) %{_sysconfdir}/pam.d/tetra-shell
%dir %{_sysconfdir}/tetra
%dir %attr(0700, root, root) %{_sharedstatedir}/tetra

%changelog
* Mon Dec 14 2026 Cypress Reed <cypress@fyralabs.com>
- switch to buildsystem terra_cargo

* Sat Oct 17 2026 Cypress Reed <cypress@fyralabs.com>
- Package tetra.socket and the tetra sysusers group; tetra.service is now socket-activated

* Sun Aug 09 2026 Cypress Reed <cypress@fyralabs.com>
- Change license to AGPL

* Sun Jul 26 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package release
