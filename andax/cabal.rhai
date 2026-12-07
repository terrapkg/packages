// andax only puts __script_path in the calling script's scope, and Rhai functions can't see scope variables,
// not even through global::, so update.rhai has to pass it in
fn freeze(spec, script_path) {
    let pkg_dir = sub(`/[^/]+$`, "", script_path);
    let workdir = sh("mktemp -d", #{ "stdout": "piped" }).ctx.stdout;
    workdir.trim();

    sh(`cp -a '${pkg_dir}/.' '${workdir}/'`, #{});
    spec.write(`${workdir}/freeze.spec`);

    let result = sh(`cabalfreeze '${workdir}/freeze.spec' && cp '${workdir}/cabal.project.freeze' '${pkg_dir}/cabal.project.freeze'`, #{});
    sh(`rm -rf '${workdir}'`, #{});

    if result.outcome != "success" || result.ctx.rc != 0 {
        throw `cabal freeze regeneration failed for ${pkg_dir}`;
    }
}

// cabal lets one repo show up in a stanza per subdir, which is fine as long as they all pin the same tag
fn source_repo_tag(project, location) {
    let stanzas = [];
    let fields = ();
    for line in project.split("\n") {
        let field = line;
        field.trim();
        if field == "" || field.starts_with("--") {
            continue;
        }
        let indented = line.starts_with(" ") || line.starts_with("\t");
        if !indented && fields != () {
            stanzas.push(fields);
            fields = ();
        }
        let lower = field;
        lower.make_lower();
        if !indented && lower == "source-repository-package" {
            fields = #{};
            continue;
        }
        let colon = field.index_of(":");
        if fields == () || colon < 0 {
            continue;
        }
        let key = field.sub_string(0, colon);
        let value = field.sub_string(colon + 1);
        key.trim();
        key.make_lower();
        value.trim();
        fields[key] = value;
    }
    if fields != () {
        stanzas.push(fields);
    }

    let matching = stanzas.filter(|s| s.location == location);
    if matching.is_empty() {
        throw `cabal.project has no source-repository-package for ${location}`;
    }
    let tags = [];
    for s in matching {
        if !tags.contains(s.tag) {
            tags.push(s.tag);
        }
    }
    if tags.len() != 1 || tags[0] == () {
        throw `cabal.project's source-repository-package stanzas for ${location} pin ${tags}, expected one tag`;
    }
    tags[0]
}
