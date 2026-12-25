project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "nct6687d-kmod.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "nct6687d"
	}
}
