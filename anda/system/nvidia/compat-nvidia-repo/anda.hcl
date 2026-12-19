project pkg {
    arches = ["x86_64"]
        rpm {
		spec = "compat-nvidia-repo.spec"
	}
	labels {
	   group = "nvidia"
	   subrepo = "nvidia"
	   weekly = 3
    }
}
