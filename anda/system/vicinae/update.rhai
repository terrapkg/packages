import "andax/bump_extras.rhai" as bump;
import "andax/spec.rhai" as spec;

let manifest = gh_rawfile("vicinaehq/vicinae", "main", "manifest.yaml");
rpm.version(find(`tag: "v([\d.]+)"`, manifest, 1));

open_file("anda/multimedia/ffmpeg/VERSION_numen.txt", "w").write(bump::madoguchi("numen", labels.branch));

let dir = sub(`/[^/]+$`, "", __script_path);
if sh("[[ `git status " + dir + " --porcelain` ]] && exit 1 || exit 0", #{}).ctx.rc == 1 {
    let rel = spec::get_release(rpm).parse_int();
    rpm.release(rel + 1);
}
