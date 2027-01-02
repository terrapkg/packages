%global crate usage-cli

Name:           usage-cli
Version:        8.0.0
Release:        2%{?dist}
Summary:        CLI for working with usage-based CLIs
SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND BSD-3-Clause AND ISC AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT)
URL:            https://crates.io/crates/usage-cli
Source:         %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/jdx/usage/refs/tags/v%version/LICENSE
Packager:       madonuko <mado@fyralabs.com>
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
Obsoletes:      rust-usage-cli-devel < %{evr}
Obsoletes:      rust-usage-cli+default-devel < %{evr}

%description
%{summary}.

%install -a
cp %{S:1} LICENSE

%files
%license LICENSE LICENSE.dependencies
%{_bindir}/usage

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 8.0.0-2
- Switch to terra_cargo BuildSystem
