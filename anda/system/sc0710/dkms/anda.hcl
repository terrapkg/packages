project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "dkms-sc0710.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "sc0710"
	}
}
