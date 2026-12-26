rpm.global("commit", gh_commit("AKS-LOGIC/aptx-adaptive-linux"));
if rpm.changed() {
    rpm.global("commit_date", date());
    rpm.release();
}
