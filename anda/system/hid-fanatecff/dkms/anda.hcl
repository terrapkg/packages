project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "dkms-hid-fanatecff.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "hid-fanatecff"
	}
}
