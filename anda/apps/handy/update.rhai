let v = gh("cjpais/Handy");
rpm.version(v);

if rpm.changed() {
    let lock = gh_rawfile("cjpais/Handy", v, "src-tauri/Cargo.lock");
    let transcribe = find(`name = "transcribe-cpp-sys"\nversion = "([\d.]+)"`, lock, 1);
    let cmake = gh_rawfile("handy-computer/transcribe.cpp", `v${transcribe}`, "ggml/CMakeLists.txt");
    let re = `GGML_VERSION_MAJOR (\d+)\)\nset\(GGML_VERSION_MINOR (\d+)\)\nset\(GGML_VERSION_PATCH (\d+)`;
    rpm.global("ggml_ver", `${find(re, cmake, 1)}.${find(re, cmake, 2)}.${find(re, cmake, 3)}`);
}
