rpm.global("commit", gh_commit("xorvoid/forsp"));
if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
