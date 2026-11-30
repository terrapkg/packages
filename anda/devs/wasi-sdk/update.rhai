let v = gh("WebAssembly/wasi-sdk");
v.crop(9);
rpm.version(v);
if rpm.changed() {
    let modules = get(`https://api.github.com/repos/WebAssembly/wasi-sdk/contents/src?ref=wasi-sdk-${v}`).json();
    for m in modules {
        if m.name == "llvm-project" {
            rpm.global("llvm_commit", m.sha);
        }
    }
}
