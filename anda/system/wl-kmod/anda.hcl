project pkg {
    arches = ["x86_64"]
    rpm {
        spec = "wl-kmod.spec"
    }
    labels {
        mock = 1
        oglyad_ignore = "no-autoupdate"
    }
}
