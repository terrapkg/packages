project "pkg" {
    rpm {
        spec = "nvidia-580xx-kmod.spec"
    }
    labels {
        group = "nvidia-580"
        mock = 1
        subrepo = "nvidia"
        updbranch = 1
    }
}
