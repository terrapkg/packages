%global pypi_name striprtf
%global _desc Stripping rtf to plain old text.

Name:			python-%{pypi_name}
Version:		0.0.35
Release:		1%{?dist}
Summary:		Stripping rtf to plain old text
License:		BSD-3-Clause
URL:			http://striprtf.dev/
Source0:		%{pypi_source}
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-pip
BuildRequires:  python3-hatchling

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%{_desc}

%package -n     python3-%{pypi_name}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{pypi_name}}

%description -n python3-%{pypi_name}
%{_desc}

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/striprtf

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 0.0.35-1
- Initial commit
