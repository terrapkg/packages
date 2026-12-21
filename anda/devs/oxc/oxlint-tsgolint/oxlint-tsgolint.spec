%global goipath github.com/oxc-project/tsgolint
%global gomodulesmode GO111MODULE=on
%global submodule_typescript 715a8bf8d11b6ffac48be74167ea8caefa09e7a7
%global __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^golang\\(.*\\)$

Name:          oxlint-tsgolint
Version:       7.1.2000
%gometa -L -f
Release:       1%{?dist}
Summary:       Type aware linting for Oxlint
License:       Apache-2.0 AND MIT
URL:           https://oxc.rs/docs/guide/usage/linter/type-aware
Source0:       https://github.com/oxc-project/tsgolint/archive/refs/tags/v%{version}.tar.gz
Source1:       https://github.com/microsoft/TypeScript/archive/%{submodule_typescript}.tar.gz
BuildRequires: git-core
Requires:      oxlint
Packager:      Gilver E. <roachy@fyralabs.com>

%description
High-performance type-aware linting for Oxlint.

%gopkg

%prep
%goprep -S git_am
%submodule_setup typescript
pushd typescript
  # Recreating the SCM setup
  %__scm_setup_git_am
  for patch in ../patches/*.patch; do
    %{__git} am --3way --no-gpg-sign $patch
  done
popd

%{__mkdir_p} internal/collections
find ./typescript/tsc/internal/collections -type f ! -name '*_test.go' -exec cp {} internal/collections/ \;

%build
%gobuild -o %{gobuilddir}/bin/tsgolint ./cmd/tsgolint

%install
%{__install} -Dpvm755 %{gobuilddir}/bin/* -t %{buildroot}%{_bindir}

%files
%license LICENSE
%license THIRD-PARTY-LICENSE
%doc README.md
%{_bindir}/tsgolint

%changelog
* Sun Dec 20 2026 Gilver E. <roachy@fyralabs.com> - 7.1.2000-1
- Initial package
