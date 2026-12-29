project pkg {
    arches = ["x86_64"]
    rpm {
        spec = "codium-marketplace.spec"
    }
    labels {
        oglyad_ignore = "no-autoupdate"
    }
}
