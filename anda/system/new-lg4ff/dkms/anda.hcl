project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "dkms-new-lg4ff.spec"
	}
	labels {
		nightly = 4
		mock = 1
		group = "new-lg4ff"
	}
}
