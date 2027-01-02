%global crate typeracer

Name:           typeracer
Version:        2.2.0
Release:        2%{?dist}
Summary:        Terminal typing game

SourceLicense:  GPL-3.0-or-later
License:        %{sourcelicense}
URL:            https://crates.io/crates/typeracer
Source0:        %{terra_crates_source}
Source1:        https://gitlab.com/ttyperacer/terminal-typeracer/-/raw/master/LICENSE
BuildSystem:    terra_cargo
BuildRequires:  perl-interpreter
BuildRequires:  cargo-rpm-macros
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libgit2)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  perl(File::Compare)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(IPC::Cmd)
BuildRequires:  perl(Time::Piece)
BuildRequires:  perl(lib)
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Terminal typing game. Race to see the fastest time you can get!

%prep -a
%cargo_license_summary_online

%install -a
cp %{S:1} LICENSE

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/typeracer

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 2.2.0-2
- Switch to terra_cargo BuildSystem
