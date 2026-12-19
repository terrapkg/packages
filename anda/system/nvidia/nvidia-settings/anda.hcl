project "pkg" {
    rpm {
        spec = "nvidia-settings.spec"
    }
    labels = {
        group = "nvidia"
        subrepo = "nvidia"
        weekly = 3
    }
}
