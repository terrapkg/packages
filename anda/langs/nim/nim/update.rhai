let tag = gh_tag("nim-lang/Nim");
rpm.version(tag);

if rpm.changed() {
  let kochfile = gh_rawfile("nim-lang/Nim", tag, "koch.nim");
  let nimble = find(`NimbleStableCommit.*# ([\d.]+)`, kochfile, 1);
  rpm.global("nimble_version", nimble);
}
