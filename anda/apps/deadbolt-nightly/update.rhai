rpm.global("commit", gh_commit("anomalyco/deadbolt"));
if rpm.changed() {
    // rpm.global("version", gh("anomalyco/deadbolt"));
    rpm.global("commit_date", date());
    rpm.release();
}
