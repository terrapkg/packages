%if %{defined rhel} && 0%{?rhel} <= 10
%bcond vendored_rust 1
%endif

# Pending RFC vote
%dnl %if "%{toolchain}" == "gcc"
%dnl %global toolchain clang
%dnl %endif

%{?terra_rustflags:%global build_rustflags %{terra_rustflags}}
%{!?with_vendored_rust:%global __cargo /usr/bin/env CARGO_HOME=%{_cargo_home} RUSTC_BOOTSTRAP=1 RUSTFLAGS='%{build_rustflags}' /usr/bin/cargo}

%{!?cargo_fetch:%global cargo_fetch %{shrink: \
  /usr/bin/env \
  CARGO_HOME=%{_cargo_home} \
  CARGO_NET_OFFLINE=false \
  %{?with_vendored_rust:PATH="%{_cargo_home}/bin:$PATH" \
  RUSTUP_HOME=%{_rustup_home} \
  %{_cargo_home}/bin/cargo} \
  %{!?with_vendored_rust:/usr/bin/cargo} \
  fetch \
  --locked \
}}

%{!?cargo_prep_online:%define cargo_prep_online(u) %{quote:\
%{!?rhel:%{-u:%global __cargo_common_opts %{__cargo_common_opts} --locked}%{!?-u:%global __cargo_common_opts %{__cargo_common_opts} --frozen}}\
(\
set -eu \
%{__mkdir} -p target/rpm\
%{__ln_s} rpm target/release\
%{!?with_vendored_rust:%{expand:
%{__rm} -rf {.cargo/,%{_cargo_home}/}
%{__mkdir} -p %{_cargo_home}}}\
cat > %{_cargo_home}/config.toml << EOF \
[profile.rpm]\
inherits = "release"\
opt-level = %{rustflags_opt_level}\
codegen-units = %{rustflags_codegen_units}\
debug = %{rustflags_debuginfo}\
strip = "none"\
\
[build]\
rustc = "%{__rustc}"\
rustdoc = "%{__rustdoc}"\
\
[env]\
CFLAGS = "%{build_cflags}"\
CXXFLAGS = "%{build_cxxflags}"\
LDFLAGS = "%{build_ldflags}"\
\
[install]\
root = "%{buildroot}%{_prefix}"\
\
[term]\
verbose = true\
\
[source]\
\
[source.local-registry]\
directory = "%{cargo_registry}"\
\
EOF\
%{__rm} -f Cargo.toml.orig \
) \
%cargo_fetch}}

%{!?vendor_rust:%define vendor_rust(c:f:t:) %{quote:\
%{!?-f*:%{!?-t*:%{error:-f or -t MUST be passed to this macro!}}} \
%{-f:%{-t:%{error:Cannot use both -f and -t!}}} \
%{-t:%{-f:%{error:Cannot use both -f and -t!}}} \
if cat %{_cargo_home}/config.toml | grep '%{build_rustflags}' &>dev/null; then \
echo -e '\\e[31mERROR:\\e[0m %%vendor_rust must be used BEFORE %%cargo_prep or %%cargo_prep_onine!' >&2 \
exit 1 \
fi \
%{__rm} -rf {.cargo/,%{_cargo_home}/} \
%{shrink:
  /usr/bin/env
  CARGO_HOME=%{_cargo_home}
  RUSTUP_HOME=%{_rustup_home}
  RUSTUP_INIT_SKIP_PATH_CHECK=yes
  RUSTUP_TERM_PROGRESS_WHEN=never
  /usr/bin/rustup-init
  %{-f*:--default-toolchain $(toml get toolchain.channel --toml-path %{-f*})}
  %{-t*:--default-toolchain %{-t*}}
  %{-c*:--component %{-c*}}
  -y
  --no-modify-path
} \
%{lua:
  if rpm.isdefined("-t*") and macros["-t*"]:find("nightly") then 
    rpm.define("__use_rust_nightly 1")
  else
    rpm.define("__use_rust_nightly 0")
  end} \
%bcond vendored_rust 1 \
%bcond rust_nightly %{__use_rust_nightly} \
%global __cargo %{shrink:
  /usr/bin/env
  CARGO_HOME=%{_cargo_home}
  RUSTUP_HOME=%{_rustup_home}
  PATH="%{_cargo_home}/bin:$PATH"
  %{!?with_rust_nightly:RUSTC_BOOTSTRAP=1}
  RUSTFLAGS='%{terra_rustflags}'
  %{_cargo_home}/bin/cargo
} \
%global __rustc %{_cargo_home}/bin/rustc \
%global __rustdoc %{_cargo_home}/bin/rustdoc}}

%{!?install_cargo_bins:%global install_cargo_bins %{shrink:\
    find target/rpm\
    -maxdepth 1 -type f -executable ! -name '*.so' ! -name 'xtask'\
    -exec %{__install} -Dpvm755 -t %{buildroot}%{_bindir} {} +\
}}

%{!?install_cargo_devel_libs:%global install_cargo_devel_libs %{shrink:\
    find target/rpm\
    -maxdepth 1 -type f -executable -name '*.so'\
    -exec %{__install} -Dpvm755 -t %{buildroot}%{_libdir} {} +\
}}

%{!?install_cargo_static_libs:%global install_cargo_static_libs %{shrink:\
    find target/rpm\
    -maxdepth 1 -type f -name '*.a'\
    -exec %{__install} -Dpvm644 -t %{buildroot}%{_libdir} {} +\
}}

%{!?terra_cargo_install%global terra_cargo_install %{quote:\
%[%{cargo_install_bin} ? "%install_cargo_bins" : ""] \
%[%{cargo_install_lib} ? "%install_cargo_devel_libs" : ""] \
%[%{cargo_install_static} ? "%install_cargo_static_libs" : ""] \
}}

Name:          cargo4rpm
Version:       0.1.1
Release:       1%{?dist}
Summary:       A cargo2rpm-like tool that works with Cargo instead of against it
SourceLicense: EUPL-1.2
License:       (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR MIT) AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND EUPL-1.2 AND ISC AND MIT AND (MIT OR Apache-2.0) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND MPL-2.0-or-later AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:           https://codeberg.org/GildedRoach/cargo4rpm
Source0:       https://codeberg.org/GildedRoach/cargo4rpm/archive/v%{version}.tar.gz
BuildRequires: cargo-rpm-macros
%if %["%{toolchain}" == "clang"]
BuildRequires: clang
%else
BuildRequires: gcc
%endif
%if %{defined rhel} && 0%{?rhel} <= 10
BuildRequires: rustup
%endif
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(libgit2)
BuildRequires: pkgconfig(openssl)
Packager:      Gilver E. <roachy@fyralabs.com>

%description
%{name} is a cargo2rpm-like tool that works with Cargo instead of against it.

%prep
%autosetup -n %{name}

%if %{with vendored_rust}
%vendor_rust -t stable
%endif

%cargo_prep_online

%build
%cargo_build

%install
%terra_cargo_install

%{cargo_license_online} > LICENSE.dependencies

%files
%doc README.md
%license LICENSE
%license LICENSE.dependencies
%{_bindir}/%{name}

%changelog
* Sun Nov 1 2026 Gilver E. <roachy@fyralabs.com> - 0.1.0-1
- Initial package
