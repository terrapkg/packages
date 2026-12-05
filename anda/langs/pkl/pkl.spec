%define debug_package %{nil}

Name:           pkl
Version:        0.33.1
Release:        1%{?dist}
Summary:        A configuration as code language with rich validation and tooling

License:        Apache-2.0
URL:            https://pkl-lang.org/
Source:         https://github.com/apple/pkl/archive/refs/tags/%{version}.tar.gz

BuildRequires:  java-25-openjdk-devel
BuildRequires:  gradle
BuildRequires:  gcc
BuildRequires:  pkgconfig(zlib)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C

%build
%ifarch x86_64
./gradlew --info --stacktrace --no-daemon -DreleaseBuild=true pkl-cli:linuxExecutableAmd64
%elifarch aarch64
./gradlew --info --stacktrace --no-daemon -DreleaseBuild=true pkl-cli:linuxExecutableAarch64
%endif

%install
%ifarch x86_64
install -Dm755 pkl-cli/build/executable/pkl-linux-amd64     %{buildroot}%{_bindir}/pkl
%elifarch aarch64
install -Dm755 pkl-cli/build/executable/pkl-linux-aarch64   %{buildroot}%{_bindir}/pkl
%endif

%files
%doc README.adoc SECURITY.md
%license LICENSE.txt
%{_bindir}/pkl

%changelog
* Fri Dec 04 2026 Owen Zimmerman <owen@fyralabs.com> - 0.33.1-1
- Initial commit
