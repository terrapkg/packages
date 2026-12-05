rpm.global("commit", gh_commit("srinivasr/NiriMod"));
if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
