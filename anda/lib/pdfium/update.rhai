let chrome = get("https://versionhistory.googleapis.com/v1/chrome/platforms/linux/channels/stable/versions/all/releases").json().releases[0].version;
let parts = chrome.split(".");
rpm.global("chrome_major", parts[0]);
rpm.global("branch", parts[2]);
if rpm.changed() {
    let branch = parts[2];
    let head = get(`https://pdfium.googlesource.com/pdfium/+/refs/heads/chromium/${branch}?format=JSON`);
    rpm.global("commit", find(`"commit": "([0-9a-f]{40})"`, head, 1));
    let deps = sh(`curl -sL 'https://pdfium.googlesource.com/pdfium/+/refs/heads/chromium/${branch}/DEPS?format=TEXT' | base64 -d`, #{"stdout": "piped"}).ctx.stdout;
    rpm.global("build_commit", find(`'build_revision': '([0-9a-f]{40})'`, deps, 1));
    rpm.global("abseil_commit", find(`'abseil_revision': '([0-9a-f]{40})'`, deps, 1));
    rpm.global("simdutf_commit", find(`'simdutf_revision': '([0-9a-f]{40})'`, deps, 1));
    rpm.release();
}
