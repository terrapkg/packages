// andax sorts coda-26.04.6.4-2 as semver 4.6.4-2, so pick the newest tag by hand
fn is_newer(a, b) {
    for i in 0..a.len {
        if i >= b.len || a[i] > b[i] { return true; }
        if a[i] < b[i] { return false; }
    }
    false
}

let coda = `^coda-([\d.]+)-(\d+)$`;
let newest = [];
let newest_tag = "";
for tag in git_tags("https://gerrit.collaboraoffice.com/online") {
    if coda.find_all(tag).len != 1 { continue; }
    let key = coda.find(tag, 1).split(".").map(|n| parse_int(n));
    key.push(parse_int(coda.find(tag, 2)));
    if is_newer(key, newest) {
        newest = key;
        newest_tag = tag;
    }
}

rpm.global("ver", coda.find(newest_tag, 1));
rpm.global("tagrel", coda.find(newest_tag, 2));
if rpm.changed() {
    rpm.release();
}
