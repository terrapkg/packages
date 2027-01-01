%global crate matugen
%undefine __brp_mangle_shebangs

Name:           matugen
Version:        4.2.0
Release:        2%{?dist}
Summary:        Material you color generation tool with templates

SourceLicense:  GPL-2.0-or-later
License:        %{sourcelicense} AND Zlib AND MPL-2.0 AND Unlicense AND (Unlicense OR MIT) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0 OR NCSA) AND MIT AND (MIT OR Apache-2.0 OR CC0-1.0) AND (MIT OR Apache-2.0) AND Unicode-DFS-2016 AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (CC0-1.0 OR Apache-2.0) AND BSD-3-Clause AND BSD-2-Clause AND (Zlib OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) (Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/matugen
Source:         %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/InioX/matugen/refs/tags/v%version/README.md
Source2:        https://raw.githubusercontent.com/InioX/matugen/refs/tags/v%version/CHANGELOG.md
Source3:        https://raw.githubusercontent.com/InioX/matugen/refs/tags/v%version/LICENSE

BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros

Packager:       sadlerm <sad_lerm@hotmail.com>, Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep -a
install -Dpm0644 -t . %{S:1} %{S:2} %{S:3}

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md README.md
%{_bindir}/matugen

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 4.2.0-2
- Switch to terra_cargo BuildSystem

* Wed Jan 22 2025 sadlerm <sad_lerm@hotmail.com> - 2.4.1-1
- Initial package
