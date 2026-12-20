project pkg {
	rpm {
		spec = "dkms-nvidia.spec"
	}
	labels {
		group = "nvidia"
		subrepo = "nvidia"
		mock = 1
		weekly = 3
	}
}
