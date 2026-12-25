let ver = git_tag("https://github.com/mwh/dragon");
ver.crop(1); // "v" prefix
rpm.global("ver", ver);

let atom = get("https://github.com/mwh/dragon/commits/master.atom");
rpm.global("commit", find(`Grit::Commit/([0-9a-f]{40})`, atom, 1));

if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
