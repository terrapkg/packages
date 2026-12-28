import "andax/spec.rhai" as spec;

let version = spec::get_global(rpm, "ver");

let dir = sub(`/[^/]+$`, "", __script_path);
sh(`ZIG_VERSION=${version} zig-fetch fetch`, #{ "cwd": dir });
