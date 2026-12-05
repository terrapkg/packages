project "pkg" {
        arches = ["x86_64"]
    rpm {
        spec = "nvidia-580xx-kmod-common.spec"
    }
    labels = {
        group = "nvidia-580"
        subrepo = "nvidia"
        updbranch = 1
    }
}
