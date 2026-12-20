rpm.global("commit", gh_commit("noctalia-dev/xdg-desktop-portal-umbriel"));
if rpm.changed() {
    let ver = gh("noctalia-dev/xdg-desktop-portal-umbriel");
    ver.crop(1);
    rpm.global("ver", ver);
    rpm.global("commitdate", date());
    rpm.release();
}
