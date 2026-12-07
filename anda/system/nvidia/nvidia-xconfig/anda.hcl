project "pkg" {
    rpm {
        spec = "nvidia-xconfig.spec"
    }
    labels = {
        group = "nvidia"
        subrepo = "nvidia"
        weekly = 3
    }
}
