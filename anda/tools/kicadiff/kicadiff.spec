%define debug_package %{nil}
%global __strip /bin/true

Name:           kicadiff
Version:        0.2.0
Release:        1%{?dist}
Summary:        Visual diff tool for KiCad PCB and schematic files
# kicadiff, pngjs, bun: MIT; resvg-js: MPL-2.0; which: ISC; isexe: BlueOak-1.0.0
SourceLicense:  MIT
License:        MIT AND MPL-2.0 AND ISC AND BlueOak-1.0.0
URL:            https://github.com/sksat/kicadiff
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Packager:       Cypress Reed <cypress@fyralabs.com>

BuildRequires:  bun-bin
Requires:       kicad
Requires:       git-core

ExclusiveArch:  x86_64 aarch64

%description
kicadiff shows what changed between two states of a KiCad PCB, schematic,
symbol or footprint, as an HTML viewer, a Markdown report or a structural text
diff. It can also report newly introduced DRC and ERC violations.

%prep
%autosetup

%build
%__bun install --frozen-lockfile --production --ignore-scripts
%__bun scripts/embed-viewer.mjs
%__bun build --compile src/index.ts --outfile dist/%{name}

%install
install -Dpm755 dist/%{name} -t %{buildroot}%{_bindir}

%check
%{buildroot}%{_bindir}/%{name} --help | grep -q 'Visual diff for KiCad files'

%files
%license LICENSE
%doc README.md CHANGELOG.md
%lang(ja) %doc README.ja.md
%{_bindir}/%{name}

%changelog
* Fri Jan 01 2027 Cypress Reed <cypress@fyralabs.com>
- Initial package
