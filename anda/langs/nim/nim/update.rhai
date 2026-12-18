rpm.global("ver", gh_tag("nim-lang/Nim"));

if rpm.changed() {
  let nimble = gh("nim-lang/nimble");
  nimble.crop(1);
  rpm.global("nimble_version", nimble);
}
