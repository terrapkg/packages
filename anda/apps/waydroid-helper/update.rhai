let tag = gh("waydroid-helper/waydroid-helper");
rpm.version(tag);

if rpm.changed() {
  let wrapfile = gh_rawfile("waydroid-helper/waydroid-helper", tag, "subprojects/casilda.wrap");
  rpm.global("casilda_commit", find(`revision = ([a-zA-Z0-9]+)`, wrapfile, 1));
}