# Terra Package Sources
<a href="https://repology.org/repository/terra_rawhide"><img align="left" src="https://repology.org/badge/repository-big/terra_rawhide.svg?header=Terra+Rawhide" alt="Repository status"></a>
Terra is a rolling-release Fedora repository for all the software you need.
With Terra, you can install the latest packages knowing that quality and security are assured.

See the introduction at [our website](https://terrapkg.com).
This monorepo contains the package manifests for all packages in Terra.

<a href="https://scorecard.dev/viewer/?uri=github.com/terrapkg/packages"><img align="left" src="https://api.scorecard.dev/projects/github.com/terrapkg/packages/badge" alt="OpenSSF Scorecard"></a>
<br clear="left">

## Installation

The latest detailed instructions are available in our docs: https://docs.terrapkg.com/usage/installing

### Fedora

```bash
sudo dnf install --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' terra-release
```

This command is for Fedora only. Rocky Linux 9 / EL9 is not supported; only EL10 is supported.

If you are using immutable/atomic editions of Fedora, run the following commands instead:

```bash
curl -fsSL https://github.com/terrapkg/subatomic-repos/raw/main/terra.repo | pkexec tee /etc/yum.repos.d/terra.repo
sudo rpm-ostree install terra-release
```
#### Subrepos

On Fedora, you can optionally install the Terra subrepos. Extra care and caution may be needed as some of these packages may conflict with other repositories such as RPM Fusion.

- Install `terra-release-extras` to enable the Extras subrepo. This repo contains packages which conflict with Fedora packages in some way, such as being a patched version of the same package.
- Install `terra-release-mesa` to install the Mesa subrepo which contains a patched and codec complete Mesa.
- Install `terra-release-nvidia` to install the NVIDIA subrepo which contains NVIDIA drivers.
- Install `terra-release-multimedia` for multimedia packages in Terra. **This repository is currently considered unstable and a work in progress.**

### Enterprise Linux (EL)

Only EL10 is supported. Not all packages available in Terra are available in Terra EL at this time.

Terra EL requires the EPEL repos, which may be installed with:

```bash
sudo dnf install 'https://dl.fedoraproject.org/pub/epel/epel-release-latest-$releasever.noarch.rpm'
```

And Terra EL itself can be installed with:

```bash
sudo dnf install --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terrael$releasever' terra-release
```

## Contributions

First of all, thanks for being interested in contributing to Terra! If you have any questions about contributing, please [join our chats](https://wiki.ultramarine-linux.org/en/community/community/).

- [Contribution Guide](https://docs.terrapkg.com/contributing/getting-started)
- [FAQ](https://docs.terrapkg.com/reference/faq)
- [Guidelines](https://docs.terrapkg.com/contributing/guidelines)

## Documentation

Our documentation can be found on our [docs site](https://docs.terrapkg.com).

## Searching Packages

[pkgs.org](https://fedora.pkgs.org/rawhide/terra/) and [Repology](https://repology.org/) provide a list of the packages available in Terra.
You can also `dnf search` for all packages, or search in graphical app stores for packages with [AppStream MetaData](https://www.freedesktop.org/software/appstream/docs/chap-AppStream-About.html) once you have Terra installed.

## Questions?

Feel free to reach out by joining our chats above, or opening a GitHub issue.

## Sponsoring

Maintaining Terra requires a ton of infrastructure, package maintainer, submission review, and software engineering work. If you would like to financially sponsor Terra, please go to [the Fyra Labs sponsor page](https://fyralabs.com/sponsor/) for an overview of how to do this, and thank you so much for helping us out!
