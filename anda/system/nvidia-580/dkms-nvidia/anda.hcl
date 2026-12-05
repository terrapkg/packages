project pkg {
	rpm {
		spec = "dkms-nvidia-580xx.spec"
	}
	labels {
		group = "nvidia-580"
		subrepo = "nvidia"
		weekly = 4
		mock = 1
	}
}
