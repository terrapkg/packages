%bcond_without check
%global __brp_mangle_shebangs %{nil}

%global crate gitoxide

Name:           rust-gitoxide
Version:        0.62.0
Release:        2%{?dist}
Summary:        Command-line application for interacting with git repositories

SourceLicense:  MIT OR Apache-2.0
License:        ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND Apache-2.0 AND CC0-1.0 AND ISC AND MIT AND MPL-2.0 AND Zlib

URL:            https://crates.io/crates/gitoxide
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  cmake
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(sqlite3)
Obsoletes:      rust-gitoxide-devel < %{evr}
Obsoletes:      rust-gitoxide+default-devel < %{evr}
Obsoletes:      rust-gitoxide+cache-efficiency-debug-devel < %{evr}
Obsoletes:      rust-gitoxide+crosstermion-devel < %{evr}
Obsoletes:      rust-gitoxide+document-features-devel < %{evr}
Obsoletes:      rust-gitoxide+fast-devel < %{evr}
Obsoletes:      rust-gitoxide+fast-safe-devel < %{evr}
Obsoletes:      rust-gitoxide+futures-lite-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-async-client-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-blocking-client-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-tools-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-tools-archive-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-tools-clean-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-tools-corpus-devel < %{evr}
Obsoletes:      rust-gitoxide+gitoxide-core-tools-query-devel < %{evr}
Obsoletes:      rust-gitoxide+hashes-devel < %{evr}
Obsoletes:      rust-gitoxide+http-client-curl-devel < %{evr}
Obsoletes:      rust-gitoxide+http-client-curl-openssl-devel < %{evr}
Obsoletes:      rust-gitoxide+http-client-curl-rustls-devel < %{evr}
Obsoletes:      rust-gitoxide+http-client-reqwest-devel < %{evr}
Obsoletes:      rust-gitoxide+lean-devel < %{evr}
Obsoletes:      rust-gitoxide+lean-async-devel < %{evr}
Obsoletes:      rust-gitoxide+max-devel < %{evr}
Obsoletes:      rust-gitoxide+max-control-devel < %{evr}
Obsoletes:      rust-gitoxide+max-pure-devel < %{evr}
Obsoletes:      rust-gitoxide+pretty-cli-devel < %{evr}
Obsoletes:      rust-gitoxide+prodash-devel < %{evr}
Obsoletes:      rust-gitoxide+prodash-render-line-devel < %{evr}
Obsoletes:      rust-gitoxide+prodash-render-line-crossterm-devel < %{evr}
Obsoletes:      rust-gitoxide+sha1-devel < %{evr}
Obsoletes:      rust-gitoxide+sha256-devel < %{evr}
Obsoletes:      rust-gitoxide+small-devel < %{evr}
Obsoletes:      rust-gitoxide+tix-devel < %{evr}
Obsoletes:      rust-gitoxide+tracing-devel < %{evr}
Obsoletes:      rust-gitoxide+tracing-cpu-time-devel < %{evr}

%description
A command-line application for interacting with git repositories.

%files
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies
%doc README.md
%{_bindir}/ein
%{_bindir}/gix

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.62.0-1
- Switch to terra_cargo BuildSystem

* Mon Nov 23 2026 madonuko <mado@fyralabs.com> - 0.62.0-1
- bump
