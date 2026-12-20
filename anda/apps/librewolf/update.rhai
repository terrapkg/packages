let parts = forgejo_tag("librewolf.dev", "librewolf/source").split("-");
rpm.version(parts[0]);
rpm.global("lw_release", parts[1]);
