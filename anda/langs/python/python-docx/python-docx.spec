%global pypi_name python-docx
%global pkg_name docx
%global _desc Create and modify Word documents with Python.

Name:			python-%{pkg_name}
Version:		1.2.0
Release:		1%{?dist}
Summary:		Create and modify Word documents with Python
License:		MIT
URL:			https://github.com/python-openxml/python-docx
Source0:		%{pypi_source python_docx}
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-pip

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%_desc

%package -n     python3-%{pkg_name}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{pkg_name}}

%description -n python3-%{pkg_name}
%_desc

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files docx

%files -n python3-%{pkg_name} -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 1.2.0-1
- Initial commit
