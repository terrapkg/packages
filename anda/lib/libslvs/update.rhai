rpm.global("commit", gh_commit("JacobStoren/SolveSpaceLib"));
if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
