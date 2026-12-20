let v = gh("oxc-project/oxc");

if v.starts_with("oxlint_") {
  v.crop(8);
  rpm.version(v);
}
