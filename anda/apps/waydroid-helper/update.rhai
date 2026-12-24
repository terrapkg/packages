rpm.version(gh("waydroid-helper/waydroid-helper"));

if rpm.changed () {
    rpm.global("casilda_ver", gh("waydroid-helper/casilda"));
    rpm.global("libmanette_ver", gh("waydroid-helper/libmanette"));
    // rpm.global(`casilda_commit`, commit);
    // rpm.global(`libmanette_commit`, commit);
}
