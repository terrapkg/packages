let tag = gh("waydroid-helper/waydroid-helper");
rpm.version(tag);

if rpm.changed() {
  let casilda_wrap = gh_rawfile("waydroid-helper/waydroid-helper", tag, "subprojects/casilda.wrap");
  rpm.global("casilda_commit", find(`revision = ([a-zA-Z0-9]+)`, casilda_wrap, 1));
  let libmanette_wrap = gh_rawfile("waydroid-helper/waydroid-helper", tag, "subprojects/libmanette.wrap");
  rpm.global("libmanette_commit", find(`revision = ([a-zA-Z0-9]+)`, libmanette_wrap, 1));
}
