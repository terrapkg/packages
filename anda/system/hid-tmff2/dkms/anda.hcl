project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "dkms-hid-tmff2.spec"
	}
	labels {
		mock = 1
		nightly = 4
		group = "hid-tmff2"
	}
}
