rpm.version(gh_tag("ProtonVPN/python-proton-vpn-api-core"));

if rpm.changed() {
    rpm.submodules(gh_submodules("ProtonVPN/python-proton-vpn-api-core", tag));
}
