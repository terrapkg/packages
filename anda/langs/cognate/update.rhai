rpm.global("commit", gh_commit("cognate-lang/cognate"));
if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
