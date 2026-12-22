Name:			depthcharge-tools
Version:		0.8.0
Release:		2%{?dist}
Summary:		Tools to manage the Chrome OS bootloader
License:		GPL-2.0-or-later
URL:			https://github.com/alpernebbi/depthcharge-tools
Source0:		%{url}/archive/refs/tags/v%{version}.tar.gz
BuildRequires:	python3-setuptools
BuildRequires:	pyproject-rpm-macros
BuildRequires:	python3dist(pip)
BuildRequires:	systemd-rpm-macros
BuildRequires:	python3-devel
BuildRequires:	python3-docutils
BuildRequires:	python3-importlib-resources

Requires:		vboot-utils
Requires:		dtc
Requires:		gzip
Requires:		lz4
Requires:		python3-setuptools
Requires:		uboot-tools
Requires:		vboot-utils
Requires:		xz
Requires:		python3-importlib-resources
Requires:       python3-setuptools
Requires:		python3-packaging
Requires:		python3-importlib-metadata

BuildArch:		noarch

%description
depthcharge-tools is a collection of tools that ease and automate interacting
with depthcharge, the Chrome OS bootloader.

%pkg_completion -Bz mkdepthcharge depthchargectl

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files depthcharge_tools
mkdir -p %buildroot/usr/lib/kernel/install.d %buildroot{%_unitdir,%bash_completions_dir,%zsh_completions_dir,%_mandir/man1}
install -Dm644 systemd/*.install %buildroot/usr/lib/kernel/install.d/
install -Dm644 systemd/*.service %buildroot%_unitdir/
install -Dm644 completions/_mkdepthcharge.bash %buildroot%bash_completions_dir/mkdepthcharge
install -Dm644 completions/_depthchargectl.bash %buildroot%bash_completions_dir/depthchargectl
install -Dm644 completions/_mkdepthcharge.zsh %buildroot%zsh_completions_dir/_mkdepthcharge
install -Dm644 completions/_depthchargectl.zsh %buildroot%zsh_completions_dir/_depthchargectl
rst2man mkdepthcharge.rst | gzip > mkdepthcharge.1.gz
rst2man depthchargectl.rst | gzip > depthchargectl.1.gz
install -Dm644 *.1.gz %buildroot%_mandir/man1/

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE
%{_bindir}/{mkdepthcharge,depthchargectl}
%{_mandir}/man1/{mkdepthcharge,depthchargectl}.1.gz
%{_prefix}/lib/kernel/install.d/90-depthcharge-tools.install
%{_unitdir}/depthchargectl-bless.service
%ghost %{python3_sitelib}/systemd/90-depthcharge-tools.install
%ghost %{python3_sitelib}/systemd/depthchargectl-bless.service
%ghost %{python3_sitelib}/completions/_depthchargectl.*
%ghost %{python3_sitelib}/completions/_mkdepthcharge.*

%changelog
* Mon Dec 21 2026 Owen Zimmerman <owen@fyralabs.com>
- Switch to alpernebbi source

* Sun May 10 2026 Owen Zimmerman <owen@fyralabs.com>
- Remove patch
