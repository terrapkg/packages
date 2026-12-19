%define debug_package %{nil}

%global pypi_name curl_cffi
%global _desc Python binding for curl-impersonate fork via cffi.

Name:			python-%{pypi_name}
Version:		0.17.1
Release:		2%{?dist}
Summary:		Python binding for curl-impersonate fork via cffi
License:		MIT
URL:			https://github.com/lexiforest/curl_cffi
Source0:                %{pypi_source}

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-pip
BuildRequires:  python3-cffi
BuildRequires:  curl-impersonate-chrome-devel
BuildRequires:  gcc

Packager:	    Olivia <git@olivia.sh>

%description
%_desc

%package -n     python3-%{pypi_name}
Summary:        %{summary}
Provides:       %{pypi_name}
%{?python_provide:%python_provide python3-%{pypi_name}}

%description -n python3-%{pypi_name}
%_desc

%prep
%autosetup -n %{pypi_name}-%{version}
%pyproject_patch_dependency certifi:drop_constraints

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/curl-cffi

%changelog
* Sat Oct 10 2026 Owen Zimmerman <owen@fyralabs.com> - 0.16.3-2
- Build arch-specific files, update spec

* Sun Jul 19 2026 Olivia <git@olivia.sh> - 0.15.0-3
- Update packager

* Sun Nov 02 2025 Olivia <git@olivia.sh>
- Initial commit
