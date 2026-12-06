rpm.global("commit", gh_commit("noctalia-dev/luciole"));
if rpm.changed() {
    let ver = gh("noctalia-dev/luciole");
    ver.crop(1);
    rpm.global("ver", ver);
    rpm.release();
    rpm.global("commitdate", date());
}
