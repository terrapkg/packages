project "pkg" {
    rpm {
        spec = "nvidia-persistenced.spec"
    }
    labels = {
        group = "nvidia"
        subrepo = "nvidia"
        weekly = 3
    }
}
