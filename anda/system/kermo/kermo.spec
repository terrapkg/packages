Name:           kermo
Version:        0.3.0
Release:        1%{?dist}
Summary:        Modular host agent for Ultramarine Server and cloud hosts
SourceLicense:  AGPL-3.0-or-later
License:        (ISC AND (Apache-2.0 OR ISC)) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND AGPL-3.0-or-later AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND ISC AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://github.com/Ultramarine-Linux/kermo
Source0:        https://github.com/Ultramarine-Linux/kermo/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  anda-srpm-macros
BuildRequires:  rust-packaging
BuildRequires:  gcc
BuildRequires:  pkgconfig(openssl)
BuildRequires:  systemd-rpm-macros

Requires:       podman
Requires:       systemd

Obsoletes:      tetra < 0.3.0
Provides:       tetra = %{version}-%{release}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Kermo is a modular host agent that exposes host-management operations
through a typed command envelope.

%prep
%autosetup -n kermo-%{version}
%cargo_prep_online

%build

%install
%cargo_install

%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

# Remove the cargo registry and metadata files that get installed when building online
rm -rf %{buildroot}%{_datadir}/cargo/registry
rm -f %{buildroot}%{_prefix}/.crates.toml %{buildroot}%{_prefix}/.crates2.json

# State directories
mkdir -p %{buildroot}%{_sharedstatedir}/kermo
mkdir -p %{buildroot}%{_sharedstatedir}/kermo/identity

# Config directory & example transport
install -Dm644 examples/transport.json %{buildroot}%{_sysconfdir}/kermo/transport.json.example

install -Dm644 systemd/kermo.service %{buildroot}%{_unitdir}/kermo.service
install -Dm644 systemd/kermo.socket %{buildroot}%{_unitdir}/kermo.socket
install -Dm644 systemd/kermo-setup-code.service %{buildroot}%{_unitdir}/kermo-setup-code.service
install -Dm644 systemd/kermo.sysusers.conf %{buildroot}%{_sysusersdir}/kermo.conf
install -Dm644 systemd/kermo.tmpfiles.conf %{buildroot}%{_tmpfilesdir}/kermo.conf
install -Dm644 pam/kermo-shell %{buildroot}%{_sysconfdir}/pam.d/kermo-shell
install -Dm644 pam/ultramarine-dashboard %{buildroot}%{_sysconfdir}/pam.d/ultramarine-dashboard

%check
# The release binary must not contain the development TCP listener.
if %{buildroot}%{_bindir}/kermo agent-ws-serve --help >/dev/null 2>&1; then
    echo "kermo was built with the dev-listener feature" >&2
    exit 1
fi

%post
%systemd_post kermo.socket kermo.service kermo-setup-code.service

%preun
%systemd_preun kermo.socket kermo.service kermo-setup-code.service

%postun
%systemd_postun kermo.socket kermo-setup-code.service
%systemd_postun_with_restart kermo.service

%files
%license LICENSE LICENSE.dependencies
%doc README.md SECURITY.md docs/*
%{_bindir}/kermo
%{_unitdir}/kermo.service
%{_unitdir}/kermo.socket
%{_unitdir}/kermo-setup-code.service
%{_sysusersdir}/kermo.conf
%{_tmpfilesdir}/kermo.conf
%config(noreplace) %{_sysconfdir}/pam.d/kermo-shell
%config(noreplace) %{_sysconfdir}/pam.d/ultramarine-dashboard
%config(noreplace) %{_sysconfdir}/kermo/transport.json.example
%dir %attr(0700, root, root) %{_sharedstatedir}/kermo
%dir %attr(0750, root, root) %{_sharedstatedir}/kermo/identity

%changelog
* Sat Dec 12 2026 Cypress Reed <cypress@fyralabs.com>
- Rename from tetra to kermo
- Package kermo-setup-code.service, the tmpfiles config and the PAM services
- Stop installing the templates dir, it's gone upstream

* Sat Oct 17 2026 Cypress Reed <cypress@fyralabs.com>
- Package tetra.socket and the tetra sysusers group; tetra.service is now socket-activated

* Sun Aug 09 2026 Cypress Reed <cypress@fyralabs.com>
- Change license to AGPL

* Sun Jul 26 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package release
