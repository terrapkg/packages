let tag = gh("nim-lang/nimble");
rpm.version(tag);

if rpm.changed() {
  let submodules = gh_submodules("nim-lang/nimble", tag);
  rpm.submodules(submodules);
  for submodule in submodules {
    if submodule.path == "vendor/bearssl" {
      rpm.global("submodule_vendor_bearssl_bearssl_csources", gh_submodules("status-im/nim-bearssl", submodule.commit)[0].commit);
      break;
    }
  }
}
