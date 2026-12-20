%global     debug_package %{nil}
%define __os_install_post %{nil}

%global long_name git-credential-manager

%global forgeurl https://github.com/git-ecosystem/git-credential-manager

%global __provides_exclude_from ^%{_libdir}/%{name}/.*$
%global __requires_exclude_from ^%{_libdir}/%{name}/.*$

Name:           gcm-core
Version:        3.0.2

Release:        2%{?dist}
Summary:        Secure, cross-platform Git credential storage

%forgemeta

License:        MIT
URL:            %{forgeurl}
Source0:        %{forgesource}

Provides:       %{long_name} = %{evr}
Provides:       %{long_name}-core = %{evr}

BuildRequires:  dotnet-sdk-10.0
BuildRequires:  dpkg-dev

Requires:       dotnet-runtime-10.0
Requires:       libicu
Requires:       libsecret
Recommends:     krb5-libs

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Secure, cross-platform Git credential storage with authentication to GitHub,
Azure Repos, and other popular Git hosting services.

%prep
%forgesetup

%build
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_NOLOGO=1
build/linux/publish.sh --configuration Release --output payload

%install
export DONT_STRIP=1
mkdir -p %{buildroot}%{_libdir}/%{name} %{buildroot}%{_bindir}
cp -a payload/. %{buildroot}%{_libdir}/%{name}/
%{__ln_s} %{_libdir}/%{name}/%{long_name} %{buildroot}%{_bindir}/%{long_name}

%files
%doc README.md CODEOWNERS CODE_OF_CONDUCT.md CONTRIBUTING.md SECURITY.md docs/
%license LICENSE
%{_bindir}/%{long_name}
%{_libdir}/%{name}/

%changelog
* Thu Dec 03 2026 Owen Zimmerman <owen@fyralabs.com> - 3.0.2-1
- Update for 3.x.x build, include libs

* Sat Oct 22 2022 Cappy Ishihara <cappy@cappuchino.xyz> - 2.0.785-1
- Initial package.
