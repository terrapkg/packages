%global pypi_name mammoth
%global _desc Convert Word documents (.docx files) to HTML.

Name:			python-%{pypi_name}
Version:		1.13.1
Release:		1%{?dist}
Summary:		Convert Word documents (.docx files) to HTML
License:		BSD-2-Clause
URL:			https://github.com/mwilliamson/python-mammoth
Source0:		%{url}/archive/refs/tags/%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-wheel
BuildRequires:  python3-setuptools
BuildRequires:  python3-pip

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%_desc

%package -n     python3-%{pypi_name}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{pypi_name}}

%description -n python3-%{pypi_name}
%_desc

%prep
%autosetup -C
mv README.md README

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README
%license LICENSE
%{_bindir}/mammoth

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 1.13.1-1
- Initial commit
