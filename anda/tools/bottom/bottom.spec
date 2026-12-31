%global crate bottom

Name:           bottom
Version:        0.16.1
Release:        2%{?dist}
Summary:        Customizable cross-platform graphical process/system monitor for the terminal
SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND ISC AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/bottom
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
Obsoletes:      rust-bottom-devel < %{evr}
Obsoletes:      rust-bottom+default-devel < %{evr}
Obsoletes:      rust-bottom+battery-devel < %{evr}
Obsoletes:      rust-bottom+deploy-devel < %{evr}
Obsoletes:      rust-bottom+fern-devel < %{evr}
Obsoletes:      rust-bottom+generate_schema-devel < %{evr}
Obsoletes:      rust-bottom+gpu-devel < %{evr}
Obsoletes:      rust-bottom+log-devel < %{evr}
Obsoletes:      rust-bottom+logging-devel < %{evr}
Obsoletes:      rust-bottom+nvidia-devel < %{evr}
Obsoletes:      rust-bottom+schemars-devel < %{evr}
Obsoletes:      rust-bottom+strum-devel < %{evr}
Obsoletes:      rust-bottom+time-devel < %{evr}
Obsoletes:      rust-bottom+zfs-devel < %{evr}

Packager:       Ben Woods <git@ben.woods.am>, Owen Zimmerman <owen@fyralabs.com>

%description
A customizable cross-platform graphical process/system monitor for the
terminal. Supports Linux, macOS, and Windows.

%pkg_completion -Bfz -n %crate btm

%build
export BTM_GENERATE=true
%cargo_build -f generate_schema
%{cargo_license_online -f generate_schema} > LICENSE.dependencies

%install -a
# https://github.com/ClementTsang/bottom/blob/main/docs/content/contribution/packaging-and-distribution.md#manpage-and-completion-generation
install -Dpm 0644 target/tmp/bottom/completion/btm.bash %{buildroot}%{_datadir}/bash-completion/completions/btm
install -Dpm 0644 target/tmp/bottom/completion/btm.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/btm.fish
install -Dpm 0644 target/tmp/bottom/completion/_btm %{buildroot}%{zsh_functions_dir}/_btm
install -Dpm 0644 target/tmp/bottom/manpage/btm.1 %{buildroot}%{_mandir}/man1/btm.1

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/btm
%{_mandir}/man1/btm.1*

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.16.1-2
- Switch to terra_cargo BuildSystem
