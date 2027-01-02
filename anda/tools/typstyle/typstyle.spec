%bcond check 1

%global crate typstyle

Name:           typstyle
Version:        0.15.4
Release:        2%{?dist}
Summary:        CLI for Typstyle

SourceLicense:  Apache-2.0
License:        ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 OR MIT) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND Apache-2.0 AND MIT AND MPL-2.0 AND Unicode-3.0
URL:            https://crates.io/crates/typstyle
Source:         %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/typstyle-rs/typstyle/v%{version}/LICENSE
Packager:       Olivia <git@olivia.sh>, Owen Zimmerman <owen@fyralabs.com>
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros

%description
%{summary}.

%pkg_completion -Bzfn %{crate}

%prep -a
cp %{S:1} LICENSE

%build -a
mkdir -p completions
for shell in bash zsh fish; do
    target/rpm/%{crate} completions $shell > completions/%{crate}-completion.$shell
done

%install -a
install -Dm644 "completions/%{crate}-completion.bash" "%{buildroot}/%{bash_completions_dir}/%{crate}"
install -Dm644 "completions/%{crate}-completion.zsh" "%{buildroot}/%{zsh_completions_dir}/_%{crate}"
install -Dm644 "completions/%{crate}-completion.fish" "%{buildroot}/%{fish_completions_dir}/%{crate}.fish"

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/typstyle

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 0.15.4-2
- Switch to terra_cargo BuildSystem

* Sun Jul 19 2026 Olivia <git@olivia.sh> - 0.15.0-2
- Update packager
