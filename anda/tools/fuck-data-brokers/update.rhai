rpm.global("commit", gh_commit("gary23w/f-ck_data_brokers"));
if rpm.changed() {
  rpm.release();
  rpm.global("commit_date", date());
}
