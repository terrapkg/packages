project pkg {
	rpm {
		spec = "dkms-nvidia-580xx.spec"
	}
	labels {
		group = "nvidia-580"
		subrepo = "nvidia"
		updbranch = 1
		mock = 1
	}
}
