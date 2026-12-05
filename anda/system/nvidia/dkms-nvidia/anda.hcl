project pkg {
	rpm {
		spec = "dkms-nvidia.spec"
	}
	labels {
		group = "nvidia"
		subrepo = "nvidia"
    updbranch = 1
    mock = 1
	}
}
