let tag = get("https://api.github.com/repos/openai/codex/releases/latest").json().tag_name;
let v = tag;
v.crop(6);
rpm.version(v);

if rpm.changed() {
    let lock = get(`https://raw.githubusercontent.com/openai/codex/${tag}/codex-rs/Cargo.lock`);
    let versions = find_all(`(?m)^name = "v8"\nversion = "([\d.]+)"`, lock);
    if versions.len != 1 {
        throw "Expected exactly one V8 version in codex-rs/Cargo.lock";
    }
    rpm.global("v8_version", versions[0][1]);
}
