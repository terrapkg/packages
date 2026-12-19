project "pkg" {
    rpm {
        spec = "nvidia-persistenced-580xx.spec"
    }
    labels = {
        group = "nvidia-580"
        subrepo = "nvidia"
        weekly = 4
    }
}
