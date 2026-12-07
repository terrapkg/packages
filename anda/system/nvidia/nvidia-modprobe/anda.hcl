project "pkg" {
    rpm {
        spec = "nvidia-modprobe.spec"
    }
    labels = {
        group = "nvidia"
        subrepo = "nvidia"
        weekly = 3
    }
}
