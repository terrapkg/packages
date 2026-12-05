project "pkg" {
        arches = ["x86_64"]
    rpm {
        spec = "nvidia-kmod-common.spec"
    }
    labels = {
        group = "nvidia"
        subrepo = "nvidia"
        updbranch = 1
    }
}
