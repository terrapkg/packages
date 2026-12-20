let v = gh("WebAssembly/wasi-sdk");
v.crop(9);
rpm.version(v);
rpm.submodules(gh_submodules("WebAssembly/wasi-sdk", `wasi-sdk-${v}`), #{ ignore: ["src/config"] });
