%global commit 02f98af5a9894a4dbcbcce05407f61f790e4957f
%global commit_date 20261221
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:			fuck-data-brokers
Version:		0~%{commit_date}git.%{shortcommit}
Release:		1%{?dist}
Summary:		Script that sends opt-out and deletion requests to data brokers on your behalf
# The contents of src/fuck_data_brokers/data is a public record
# published by the State of California and is not covered by MIT.
License:		MIT AND LicenseRef-Fedora-Public-Domain
URL:			https://databrokers.dev/
Source0:		https://github.com/gary23w/f-ck_data_brokers/archive/%{commit}/f-ck_data_brokers-%{commit}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-hatch-fancy-pypi-readme

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files fuck_data_brokers

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/fuck-data-brokers

%changelog
* Wed Dec 16 2026 Owen Zimmerman <owen@fyralabs.com> - 0~20261215git.9c06775-1
- Initial commit
