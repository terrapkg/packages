Name:           huff-neo
Version:        1.7.3
Release:        1%{?dist}
Summary:        huff-neo marks a new dawn for the once-abandoned huff-rs, breathing fresh life into its legacy
SourceLicense:  MIT OR Apache-2.0
License:        (%{sourcelicense}) AND 0BSD AND Apache-2.0 AND BlueOak-1.0.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND Unicode-3.0 AND Unlicense AND Zlib
URL:            https://huff-neo.rs/
Source:         https://github.com/cakevm/huff-neo/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  cargo4rpm
BuildRequires:  cmake
BuildRequires:  pkgconfig(libgit2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(sqlite3)
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C
%cargo_prep_online

%install -a
%{__cargo} tree                                                          \
    -Z avoid-dev-deps                                                    \
    --workspace                                                          \
    --edges no-build,no-dev,no-proc-macro                                \
    --target all                                                         \
    %{__cargo_parse_opts %{-n} %{-a} %{-f:-f%{-f*}}}                     \
    --prefix none                                                        \
    --format "{l}: {p}"                                                  \
    | sed -e "s: ($(pwd)[^)]*)::g" -e ":b; s/^\([^:]*\)*\//\1 OR /; tb;" \
    | sed -e '/.*(\*).*/d' -e '/^: pet/ s/./MIT&/'                       \
    | sort -u                                                            \
> LICENSE.dependencies

%files
%doc README.md
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies
%{_bindir}/hnc

%changelog
* Sun Dec 13 2026 Owen Zimmerman <owen@fyralabs.com> - 1.7.3-1
- Initial commit
