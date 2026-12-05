project "pkg" {
    rpm {
        spec = "nvidia-kmod.spec"
    }
    labels {
        group = "nvidia"
        mock = 1
        subrepo = "nvidia"
        updbranch = 1
    }
}
