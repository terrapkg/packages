%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

Name:           codex
Version:        0.180.0
Release:        2%{?dist}
Summary:        Lightweight coding agent that runs in your terminal

SourceLicense:  Apache-2.0
License:        (ISC AND (Apache-2.0 OR ISC)) AND (Apache-2.0 OR BSD-3-Clause) AND Apache-2.0 AND (Apache-2.0 OR ISC OR MIT) AND Unicode-3.0 AND (Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0) AND ISC AND (Unlicense OR MIT) AND (MIT OR Zlib OR Apache-2.0) AND BSL-1.0 AND (Zlib OR Apache-2.0 OR MIT) AND (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 OR BSL-1.0) AND (MIT OR Apache-2.0 OR Zlib) AND MPL-2.0 AND (0BSD OR MIT OR Apache-2.0) AND CDLA-Permissive-2.0 AND BSD-2-Clause AND Zlib AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (Apache-2.0 OR GPL-2.0-only) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND CC0-1.0 AND (Apache-2.0 OR BSL-1.0 OR MIT) AND BSD-3-Clause AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0)

URL:            https://github.com/openai/codex
Source0:        %{url}/archive/refs/tags/rust-v%{version}.tar.gz

Packager:       Jaiden Riordan <jade@fyralabs.com>

BuildRequires:  anda-srpm-macros cargo-rpm-macros gcc gcc-c++ pkgconfig(openssl) pkgconfig(dbus-1)
BuildRequires:  /usr/bin/curl
BuildRequires:  python3 >= 3.11
Requires:       bubblewrap
Recommends:     ripgrep git

%description
%{summary}.

%prep
%autosetup -n codex-rust-v%{version}
# Use the V8 archive and bindings pinned by this Codex release.
%global v8_target ptrcomp_sandbox_release_%{_target_cpu}-unknown-linux-gnu
v8_version=$(python3 .github/scripts/rusty_v8_bazel.py resolved-v8-crate-version)
checksums="third_party/v8/rusty_v8_$(echo "$v8_version" | tr . _).sha256"
for file in librusty_v8_%{v8_target}.a.gz src_binding_%{v8_target}.rs; do
    curl -fsSL --retry 3 -o "$file" "https://github.com/openai/codex/releases/download/rusty-v8-v$v8_version/$file"
    grep -F "  $file" "$checksums" | sha256sum --check -
done
cd codex-rs
sed -i 's/^version = "0\.0\.0"$/version = "%{version}"/' Cargo.lock
# this disables the daemon and agents functionality, see upstream #51961
cat >> config/defaults.toml <<'EOF'

[features]
daemon_auto_start = false
EOF
%cargo_prep_online

%build
export RUSTY_V8_ARCHIVE="$PWD/librusty_v8_%{v8_target}.a.gz"
export RUSTY_V8_SRC_BINDING_PATH="$PWD/src_binding_%{v8_target}.rs"
cd codex-rs
export CODEX_SKIP_BWRAP_BUILD=1
# we had to do this for zed too
# tl;dr it doesn't catch non-direct licences, so we do this
%{__cargo} tree                                                          \
    -Z avoid-dev-deps                                                    \
    --package codex-cli                                                  \
    --edges no-build,no-dev,no-proc-macro                                \
    --target all                                                         \
    --prefix none                                                        \
    --format "{l}: {p}"                                                  \
    | sed -e "s: ($(pwd)[^)]*)::g" -e ":b; s/^\([^:]*\)*\//\1 OR /; tb;" \
    | sed -e '/.*(\*).*/d'                                               \
    | sort -u                                                            \
> ../LICENSE.dependencies
%cargo_build -- --package codex-cli --package codex-code-mode-host

for sh in bash zsh fish; do
    target/rpm/codex completion $sh > ../codex.$sh
done

%install
install -Dm755 codex-rs/target/rpm/codex %{buildroot}%{_bindir}/codex
install -Dm755 codex-rs/target/rpm/codex-code-mode-host %{buildroot}%{_bindir}/codex-code-mode-host
install -Dm644 codex.bash %{buildroot}%{bash_completions_dir}/codex
install -Dm644 codex.zsh  %{buildroot}%{zsh_completions_dir}/_codex
install -Dm644 codex.fish %{buildroot}%{fish_completions_dir}/codex.fish

%files
%license LICENSE NOTICE LICENSE.dependencies
%doc README.md
%{_bindir}/codex
%{_bindir}/codex-code-mode-host

%pkg_completion -Bzf

%changelog
* Tue Oct 13 2026 Jaiden Riordan <jade@fyralabs.com>
- Initial package
